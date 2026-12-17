"""
One combined chance per game, learned from which alerts fired for it.

Each alert type has its own hit rate (chart entries are followed by an explosion about half the time, "crossed 2K"
about 1 in 14). A game often sets off several at once - a surge AND climbing abroad AND a Trend Score of 40 - and the
old rule just assumed the signals were independent: 1 - (1 - p1)(1 - p2)... That over-counts signals that usually
fire together and under-counts ones that only matter in combination.

This module learns it instead. One example per game per day on which any alert fired for it:
  - which alert types fired for that game that day or in the two days before
  - how many players it had, and its Trend Score
  - outcome: did it reach EXPLODE_CCU (25K) players within LABEL_DAYS (21) days?
It is tested the same honest way as every other model (trained only on outcomes known before each test block, scored
by resampling whole games), and must beat the old rule ON THE SAME predictions in nearly all resamples before the
alert queue uses it. Its output is then calibrated so the number shown is a real chance.
"""
import math
from datetime import datetime, timedelta

import config as C
import learn as L
import warehouse as W

# Starting guesses for each alert type (from the bot's first 18 days); the old rule combines these.
KIND_PRIOR = {"predict": 0.35, "chart": 0.35, "trend": 0.30, "heat": 0.25, "studio": 0.20, "cp": 0.20, "theme": 0.20,
              "breakout": 0.18, "bridge": 0.15, "future": 0.15, "longterm": 0.12, "surge": 0.10, "abroad": 0.09,
              "copy": 0.08, "new": 0.055, "update": 0.05, "early": 0.04}

KINDS = ["chart", "heat", "breakout", "surge", "abroad", "copy", "new", "early", "studio", "longterm", "update", "predict"]
NAMES = [f"k_{k}" for k in KINDS] + ["n_kinds", "log_players", "ts"]
WINDOW = 3            # an alert counts for a game on its day and the two days after
TS_FLOOR = 20         # the queue only remembers Trend Scores of 20+, so training sees them the same way


def _d(s):
    return datetime.strptime(s, "%Y-%m-%d")


def _s(dt):
    return dt.strftime("%Y-%m-%d")


def ensure(db):
    db.execute("CREATE INDEX IF NOT EXISTS alerts_uid_day ON alerts(uid, day)")


def _feats(kinds, players, ts):
    x = {f"k_{k}": 1.0 if k in kinds else 0.0 for k in KINDS}
    x["n_kinds"] = float(sum(1 for k in KINDS if k in kinds))
    x["log_players"] = math.log10(max(players or 0, 1) + 1)
    x["ts"] = (ts / 100.0) if ts is not None and ts >= TS_FLOOR else 0.0
    for i, a in enumerate(KINDS):         # two alert types together: lets the model learn combinations that matter
        for b in KINDS[i + 1:]:           # more (or less) than the two separately
            x[f"pair_{a}_{b}"] = x[f"k_{a}"] * x[f"k_{b}"]
    return x


def old_rule(kinds, ts=None):
    """The rule the queue used before: independent signals, nudged by the Trend Score."""
    miss = 1.0
    for k in kinds:
        miss *= 1 - KIND_PRIOR.get(k, 0.05)
    p = min(0.9, 1 - miss)
    return p if not ts or ts < TS_FLOOR else (p + ts / 100.0) / 2


def examples(db, today):
    """[{x, y, day, uid, kinds_today, ts}] oldest first, for game-days whose 21 days are over."""
    ensure(db)
    last = _s(_d(today) - timedelta(days=C.LABEL_DAYS + 1))
    by_game = {}
    for r in db.execute("SELECT uid, day, kind, players FROM alerts WHERE day<=? AND uid IS NOT NULL ORDER BY day", (last,)):
        if r["kind"] in KINDS:
            by_game.setdefault(r["uid"], []).append((r["day"], r["kind"], r["players"] or 0))
    ts = {}
    try:
        for r in db.execute("SELECT uid, day, score FROM trend_feats WHERE day<=?", (last,)):
            if r["score"] is not None:
                ts[(r["uid"], r["day"])] = 100.0 * r["score"]
    except Exception:
        pass                              # no Trend Score table yet
    out = []
    for uid, rows in by_game.items():
        days = sorted({d for d, _, _ in rows})
        for day in days:
            today_rows = [(k, p) for d, k, p in rows if d == day]
            players = max(p for _, p in today_rows)
            if players >= C.EXPLODE_CCU:
                continue                  # already exploded: nothing left to predict
            lo = _s(_d(day) - timedelta(days=WINDOW - 1))
            kinds = {k for d, k, _ in rows if lo <= d <= day}
            score = ts.get((uid, day))
            if score is None:
                score = ts.get((uid, _s(_d(day) - timedelta(days=1))))
            hit, _ = L._outcome(db, uid, day, players)
            out.append({"x": _feats(kinds, players, score), "y": 1 if hit else 0, "day": day, "uid": uid,
                        "kinds_today": sorted({k for k, _ in today_rows}), "ts": score})
    out.sort(key=lambda e: e["day"])
    return out


def train(db, today):
    """Fit, test honestly against the old rule, calibrate. Stores meta combo_model / combo_status."""
    ex = examples(db, today)
    n, pos = len(ex), sum(e["y"] for e in ex)
    st = {"day": today, "examples": n, "positives": pos, "games": len({e["uid"] for e in ex}), "trained": False,
          "trusted": False}
    if n < C.COMBO_MIN_EXAMPLES or pos < C.COMBO_MIN_POSITIVES or pos == n:
        st["why"] = f"needs {C.COMBO_MIN_EXAMPLES}+ finished game-days with {C.COMBO_MIN_POSITIVES}+ explosions (has {n} / {pos})"
        W.meta_set(db, "combo_status", st)
        W.meta_set(db, "combo_model", None)
        return st
    names = [k for k in NAMES if len({e["x"][k] for e in ex}) > 1]
    # pairs seen together often enough to learn from (rarer pairs would only add noise)
    names += [k for k in ex[0]["x"] if k.startswith("pair_") and sum(e["x"][k] for e in ex) >= C.COMBO_MIN_PAIR]
    model = L.fit(ex, names=names, iters=400, l2=0.02)
    keep = {}
    # No boosted-trees challenger: the pair features give the simple model the combinations trees would look for,
    # at a fraction of the time (trees took minutes here for no gain).
    model = L.attach_champion(model, ex, names, st, horizon=C.LABEL_DAYS, keep=keep, allow_trees=False,
                              iters=400, l2=0.02)
    oof = keep.get("oof") or []
    # The old rule, scored on exactly the same test predictions (same folds, same order).
    base = []
    for tr, te in L.purged_folds(ex, C.LABEL_DAYS):
        base += [(old_rule(e["kinds_today"], e["ts"]), e["y"], L._group_of(e)) for e in te]
    if len(base) == len(oof) and oof:
        st["old_rule"] = L.honest_metrics(base)
        pb, diff = L.p_better(base, oof)
        st["p_better"] = round(pb, 3) if pb is not None else None
        st["diff"] = round(diff, 4) if diff is not None else None
        h = st.get("honest") or {}
        st["trusted"] = bool(h.get("auc") is not None and h["auc"] >= C.MODEL_TRUST_AUC and pb is not None
                             and pb >= C.GBM_MIN_CONFIDENCE and diff >= C.GBM_MARGIN)
    else:
        st["why"] = "couldn't line the old rule up with the test predictions"
    if oof:
        model["cal"], st["cal"] = L.choose_calibration([(p, y) for p, y, _ in oof])
    st["trained"] = True
    st["weights"] = dict(zip(model["names"], [round(w, 3) for w in model["w"]]))
    # how often each pair of alert types, firing together, was followed by an explosion (for the report)
    pairs = {}
    for e in ex:
        ks = [k for k in KINDS if e["x"][f"k_{k}"]]
        for i, a in enumerate(ks):
            for b in ks[i + 1:]:
                r = pairs.setdefault(f"{a}+{b}", [0, 0])
                r[0] += e["y"]
                r[1] += 1
    st["pairs"] = {k: v for k, v in sorted(pairs.items(), key=lambda kv: -kv[1][1])[:40]}
    W.meta_set(db, "combo_model", model)
    W.meta_set(db, "combo_status", st)
    return st


def recent_kinds(db, uid, today):
    lo = _s(_d(today) - timedelta(days=WINDOW - 1))
    return {r["kind"] for r in db.execute("SELECT DISTINCT kind FROM alerts WHERE uid=? AND day>=? AND day<=?",
                                          (uid, lo, today))}


def chance(db, model, uid, kinds, players, ts, today):
    """Calibrated chance this game reaches 25K within 21 days, from the alerts that fired for it."""
    ks = set(kinds) | recent_kinds(db, uid, today)
    x = _feats(ks, players, ts)
    return L.apply_cal(model.get("cal"), L.predict(model, {k: x[k] for k in model["names"]}))


def load(db):
    """(model, status) if the model passed its test, else (None, status)."""
    st = W.meta_get(db, "combo_status", {}) or {}
    model = W.meta_get(db, "combo_model")
    return (model if model and st.get("trusted") else None), st


LABELS = {"chart": "chart entry", "heat": "heat", "breakout": "breakout", "surge": "surge", "abroad": "abroad",
          "copy": "copy wave", "new": "crossed 2K", "early": "early warning", "studio": "proven studio",
          "longterm": "long-term", "update": "update", "predict": "prediction"}


def report_lines(db, today):
    st = W.meta_get(db, "combo_status", {}) or {}
    lines = [f"🧮 **Combined alert chance** — one chance per game of reaching {C.EXPLODE_CCU:,}+ players within "
             f"{C.LABEL_DAYS} days, learned from which alerts fired for it together"]
    if not st.get("trained"):
        lines.append(f"• Not trained yet — {st.get('why', 'collecting outcomes')}")
        return lines
    lines.append(f"• Learned from {st['examples']:,} finished game-days ({st['games']:,} games, {st['positives']} explosions)")
    lines.append("• " + L.honest_line(st, "explosions"))
    old = st.get("old_rule") or {}
    if old.get("auc") is not None and st.get("p_better") is not None:
        lines.append(f"• Old rule (each alert type's rate, assumed independent) on the same predictions: "
                     f"**{old['auc']:.2f}**; the learned chance is better in {st['p_better'] * 100:.0f}% of resamples")
    lines.append("• **In use**: it ranks the alert queue and each card shows its chance" if st.get("trusted") else
                 "• **Not used**: the queue keeps the old rule until the learned chance beats it in 90%+ of resamples "
                 "by 0.01+ and scores 0.60+")
    cl = L.calibration_line(st.get("cal"), "exploded")
    if cl:
        lines.append("• " + cl)
    good = [(k, v) for k, v in (st.get("pairs") or {}).items() if v[1] >= 30]
    if good:
        good.sort(key=lambda kv: -kv[1][0] / kv[1][1])
        lines.append("• Pairs of alerts seen together (30+ times): " + " · ".join(
            f"{' + '.join(LABELS.get(p, p) for p in k.split('+'))} **{v[0] / v[1] * 100:.0f}%** ({v[1]})"
            for k, v in good[:6]))
    return lines
