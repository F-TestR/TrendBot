"""
Ask the bot: answers plain-English questions from the bot's own database, posted to Discord.

No AI service (so no tokens): the question is matched to one of these kinds, by keywords:
  game      "how is Wash the Car doing?"  "tell me about be a pirate"        -> one game in detail
  compare   "Wash the Car vs Clean Everything"  "compare X and Y"          -> two games side by side
  theme     "is chocolate trending?"  "cleaning games"  "theme pirate"     -> a title word / theme
  themes    "is there an influx of sea/boat/pirate games?"                 -> several related words as one theme
  mechanic  "how are tycoon games doing?"  "horror"                        -> a mechanic or genre
  top       "what's rising?"  "top games"  "what should I watch?"          -> today's board
  longterm  "long term games"  "what lasts?"                               -> long-term list and genres
  algorithm "what is roblox rewarding?"  "algorithm"                       -> the algorithm mirror
  coming    "what's coming up?"                                            -> forward calendar
  help      anything else, with suggestions

Game names are matched loosely (typos, missing emoji and brackets are fine).
"""
import difflib
import json
import math
import re
from datetime import datetime, timedelta
from statistics import median

import config as C

STOP = {"how", "is", "are", "the", "a", "an", "doing", "about", "tell", "me", "what", "whats", "what's", "game", "games",
        "of", "on", "in", "for", "and", "to", "do", "does", "it", "its", "it's", "right", "now", "today", "this", "week",
        "show", "give", "info", "stats", "please", "roblox", "any", "there", "be", "will", "going", "doing?", "trend",
        "trending", "theme", "with", "my", "our", "can", "you", "i", "should", "look", "at", "like", "much", "many"}

# Theme words widened with close relatives, so "pirate games" also finds ship and sea titles.
RELATED = {"pirate": ["pirate", "plunder", "buccaneer", "treasure", "captain"], "boat": ["boat", "ship", "raft", "sail", "yacht", "canoe"],
           "sea": ["sea", "ocean", "shark", "underwater", "naval"], "fish": ["fish", "fishing", "fisch"],
           "horror": ["horror", "scary", "monster", "creepy"], "car": ["car", "drive", "driving", "racing"],
           "clean": ["clean", "cleaning", "wash"], "cook": ["cook", "cooking", "chef", "kitchen"]}
FILLER = {"influx", "surrounding", "around", "related", "lots", "lot", "more", "seeing", "see", "seen", "popular", "rising",
          "new", "kind", "kinds", "type", "types", "genre", "people", "making", "made", "anyone", "trends", "themes",
          "or", "also", "these", "those", "some", "got", "get", "being", "been", "has", "have", "was", "were", "would",
          "taking", "off", "blowing", "catching", "becoming", "picking", "getting", "big", "thing", "hype", "viral", "yet"}
THEME_ASK = (r"\b(influx|surrounding|wave|flood|lots of|trending|trend|theme|themes|popular|rising|any|taking off|"
             r"blowing up|catching on|becoming|picking up|getting big|a thing|hype|viral)\b|/")

KINDS = [
    ("models", r"\b(accura\w*|scorecard|how good is (the|this|my) bot|how well is (the|this|my) bot|models?|learning|learned|confidence)\b"),
    ("money", r"\b(money|revenue|earn|earns|earning|earnings|profit|profitable|income|robux|monetis|monetiz)"),
    ("algorithm", r"\b(algorithm|rewarding|reward|promot|recommend)"),
    ("longterm", r"\b(long[ -]?term|lasting|lasts|sticky|stickiest|habit)"),
    ("coming", r"\b(coming up|upcoming|calendar|release|releases|next month|halloween|christmas)\b"),
    ("top", r"\b(rising|top|best|hot|hottest|watch list|to watch|breakouts?|what'?s new|new games|biggest)\b"),
]


def _d(s):
    return datetime.strptime(s, "%Y-%m-%d")


def _s(dt):
    return dt.strftime("%Y-%m-%d")


def norm(name):
    t = re.sub(r"\[.*?\]|\(.*?\)", " ", (name or "").lower())
    t = re.sub(r"[^a-z0-9 ]+", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def _pct(x):
    return f"{x * 100:.0f}%"


# ------------------------------------------------------------- matching ---

def find_games(state, db, text, n=3):
    """Loose name match over every game the bot knows. Returns [(score, uid, name)]."""
    q = norm(text)
    qw = [w for w in q.split() if w not in STOP]
    if not qw:
        return []
    qs = " ".join(qw)
    names = {u: r.get("name") or u for u, r in state["games"].items()}
    for r in db.execute("SELECT uid, name FROM games WHERE name IS NOT NULL"):
        names.setdefault(r["uid"], r["name"])
    players = {u: r.get("last", 0) for u, r in state["games"].items()}
    out = []
    for uid, name in names.items():
        nn = norm(name)
        if not nn:
            continue
        nw = set(nn.split())
        overlap = sum(1 for w in qw if w in nw) / len(qw)
        if overlap == 0 and not any(difflib.get_close_matches(w, list(nw), 1, 0.85) for w in qw):
            continue
        ratio = difflib.SequenceMatcher(None, qs, nn).ratio()
        sc = 0.6 * overlap + 0.4 * ratio + 0.05 * math.log10(players.get(uid, 0) + 10)
        if qs == nn:
            sc += 1
        out.append((sc, uid, name))
    out.sort(reverse=True)
    return out[:n]


URL_RBX = re.compile(r"roblox\.com/(?:[a-z]{2}(?:-[a-z]{2})?/)?games/(\d+)(?:/([^\s/?#]+))?", re.I)
URL_RW = re.compile(r"rowatcher\.com/games/(\d+)", re.I)


def from_url(q, state, db):
    """A pasted Roblox / RoWatcher game link -> ('game', [(score, uid, name)]) or ('live', info) or None."""
    m = URL_RW.search(q)
    if m and m.group(1) in state["games"]:
        return "game", [(2.0, m.group(1), state["games"][m.group(1)].get("name") or m.group(1))]
    m = URL_RBX.search(q)
    if not m:
        return None
    place = m.group(1)
    try:
        from sources import src_state
        for gid, x in src_state(state)["rbx"].items():
            if str(x.get("place")) == place and gid in state["games"]:
                return "game", [(2.0, gid, state["games"][gid].get("name") or gid)]
    except Exception:
        pass
    r = db.execute("SELECT uid, name FROM games WHERE place=?", (place,)).fetchone()
    if r:
        return "game", [(2.0, r["uid"], r["name"])]
    return "live", place


def live_card(place):
    """A game the bot doesn't track yet: read it straight from Roblox."""
    import urllib.request
    def get(u):
        req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"})
        with urllib.request.urlopen(req, timeout=15) as r:
            return json.loads(r.read().decode())
    try:
        uni = get(f"https://apis.roblox.com/universes/v1/places/{place}/universe").get("universeId")
        g = (get(f"https://games.roblox.com/v1/games?universeIds={uni}").get("data") or [None])[0]
    except Exception as e:
        return {"title": "🔎 Game link", "color": 0x95A5A6,
                "description": f"The bot doesn't track this game yet and couldn't read it from Roblox ({e.__class__.__name__})."}
    if not g:
        return {"title": "🔎 Game link", "description": "Roblox didn't return a game for that link.", "color": 0x95A5A6}
    age = None
    try:
        age = (datetime.utcnow() - datetime.strptime(g["created"][:10], "%Y-%m-%d")).days
    except Exception:
        pass
    lines = [f"**{g.get('playing', 0):,}** playing now · {g.get('visits', 0):,} visits · {g.get('favoritedCount', 0):,} favourites",
             " · ".join(x for x in [f"{age} days old" if age is not None else None, g.get("genre_l1") or g.get("genre"),
                                     (g.get("creator") or {}).get("name") and f"by {g['creator']['name']}"] if x),
             "",
             "Not in the bot's tracking yet (it follows games with ~100+ players). It'll start building history "
             "automatically once the game shows up in Roblox's charts or RoWatcher's top list."]
    return {"title": f"🔎 {g.get('name', 'Game')[:80]}", "url": f"https://www.roblox.com/games/{place}",
            "description": "\n".join(lines), "color": 0x5865F2}


def classify(q, state, db):
    ql = q.lower().strip()
    if not ql or ql in ("help", "?"):
        return "help", None
    if "roblox.com/" in ql or "rowatcher.com/" in ql:
        hit = from_url(q, state, db)
        if hit:
            return hit
        ql = re.sub(r"https?://\S+", " ", ql).strip()
    for sep in (" vs ", " versus ", " or "):
        if sep in ql:
            a, b = ql.split(sep, 1)
            a = re.sub(r"^(compare|which is better|is)\s+", "", a)
            return "compare", (a, b.rstrip("?"))
    m = re.match(r"compare (.+?) (?:and|with|to) (.+)", ql)
    if m:
        return "compare", (m.group(1), m.group(2).rstrip("?"))
    words = [w for w in norm(ql.replace("/", " ")).split() if w not in STOP]
    tw = [w for w in words if w not in FILLER and len(w) > 2]
    if re.search(THEME_ASK, ql) and 1 <= len(tw) <= 6 and not re.search(KINDS[0][1], ql):
        best = find_games(state, db, ql, 1)
        if not best or best[0][0] < 0.9:
            # "sea/boats/pirates" = alternatives; "code rot" = one phrase
            return "themes", (tw if re.search(r"[/,]|\bor\b", ql) or len(tw) == 1 else [" ".join(tw)])
    for kind, rx in KINDS:
        if re.search(rx, ql):
            return kind, None
    for mech, kws in C.MECHANICS.items():
        if any(w in kws or w.rstrip("s") in kws for w in words) and len(words) <= 2 and \
                re.search(r"\b(games?|genre|mechanic|type)\b", ql):
            return "mechanic", mech
    genres = {r["genre"] for r in db.execute("SELECT DISTINCT genre FROM games WHERE genre IS NOT NULL")}
    for g in genres:
        if norm(g) and norm(g) in norm(ql) and re.search(r"\b(games?|genre)\b", ql):
            return "genre", g
    if re.search(r"\b(trending|theme|trend|games)\b", ql) and len(words) <= 2:
        return "theme", " ".join(words)
    hits = find_games(state, db, ql)
    if hits and hits[0][0] >= 0.55:
        return "game", hits
    if len(words) <= 2 and words:
        return "theme", " ".join(words)
    return ("game", hits) if hits else ("help", None)


# -------------------------------------------------------------- answers ---

def game_card(db, state, uid, ctx, compact=False):
    S, fmt, today = ctx["S"], ctx["fmt"], ctx["today"]
    r = state["games"].get(uid) or {}
    g = db.execute("SELECT * FROM games WHERE uid=?", (uid,)).fetchone()
    name = r.get("name") or (g["name"] if g else uid)
    url = ctx["link"](uid, state).strip("<>")
    days = db.execute("SELECT day, peak, sum_ccu, n FROM daily WHERE uid=? AND day>=? ORDER BY day",
                      (uid, _s(_d(today) - timedelta(days=15)))).fetchall()
    avg = [(d["day"], (d["sum_ccu"] / d["n"]) if d["n"] and d["n"] >= 3 else (d["peak"] or 0) * 0.75) for d in days]
    lines = []
    now = r.get("last") or (avg[-1][1] if avg else 0)
    head = [f"**{fmt(now)}** playing"]
    age = ctx["age_days"](r, today) if r else None
    if age is not None:
        head.append(f"{age} days old")
    if g and g["genre"]:
        head.append(g["genre"])
    mech = ctx["I"].mechanics_of(name)
    if mech:
        head.append(mech[0])
    lines.append(" · ".join(head))
    if len(avg) >= 8:
        a = dict(avg)
        y = avg[-1][0]
        wk = a.get(_s(_d(y) - timedelta(days=7)))
        if wk:
            lines.append(f"📊 {_d(y).strftime('%a')} {fmt(avg[-1][1])} avg vs {fmt(wk)} a week before (**{(avg[-1][1] / wk - 1) * 100:+.0f}%**)")
        spark = "▁▂▃▄▅▆▇█"
        vals = [v for _, v in avg[-14:]]
        lo, hi = min(vals), max(vals)
        lines.append("Last 14 days: `" + "".join(spark[min(7, int((v - lo) / ((hi - lo) or 1) * 7.99))] for v in vals) + "`")
    h = (state.get("hold") or {}).get(uid) or {}
    lt = ((state.get("longterm") or {}).get(uid) or {}).get("status")
    st = ((state.get("stick") or {}).get(uid) or {}).get("score")
    q = []
    if h.get("rel"):
        q.append(f"weekday hold **{h['rel']:.2f}×** typical")
    elif h.get("flag") == "growing":
        q.append("weekday hold: still growing")
    if st is not None:
        q.append(f"stickiness **{st:.0f}**/100")
    if lt:
        q.append("🏛️ long-term" if lt == "long-term" else "promising")
    if q:
        lines.append("🔁 " + " · ".join(q))
    b = (state.get("badges") or {}).get(uid) or {}
    if b.get("dau"):
        bits = [f"{fmt(b['dau'])} players/day"]
        if b.get("playtime"):
            bits.append(f"~{b['playtime']:.0f} min each")
        if b.get("returning") is not None and C.BADGE_RETURNING:
            bits.append(f"{_pct(b['returning'])} returning")
        if b.get("streak7"):
            bits.append(f"{b['streak7'][1] * 100:.1f}% reach a {b['streak7'][0]}-day streak")
        lines.append("⏱ " + " · ".join(bits))
    try:
        import benchmarks as BM
        rv = db.execute("SELECT AVG(rev_usd) a, COUNT(*) n FROM daily WHERE uid=? AND day>=? AND day<? AND rev_usd IS NOT NULL",
                        (uid, _s(_d(today) - timedelta(days=7)), today)).fetchone()
        if rv and rv["n"] and rv["n"] >= 3 and rv["a"]:
            monthly = rv["a"] * 30.4
            bits = [f"💰 ~**{ctx['MO'].usd(monthly)}/month** (estimate)"]
            rc = BM.reality_check(monthly, b.get("dau")) if b.get("dau") else None
            if rc and not rc["suspect"]:
                bits.append(f"{ctx['MO'].usd(monthly / b['dau'] * 1000)} per 1K daily players — {BM.tier(rc['pct'])} of Roblox games")
            lines.append(" · ".join(bits))
        sess = ((state.get("stick") or {}).get(uid) or {}).get("session")
        if sess:
            lines.append(f"🕹️ Sessions ~{sess:.0f} min — {BM.tier(BM.percentile('session_min', sess))} (Roblox: 13.5 typical, 25.8 top-10%)")
    except Exception:
        pass
    try:
        f = ctx["FC"]
        series = f.load_series(db, _s(_d(today) - timedelta(days=30)), _s(_d(today) - timedelta(days=1)))
        v = series.get(uid)
        wf = (state.get("fc_meta") or {}).get("wf") or [1] * 7
        if v:
            fc = f.forecast_game(v, wf)
            pt = f.peak_text(fc, fmt, now) if fc else None
            cp = f.changepoint(v, wf)
            if pt:
                lines.append(f"📈 Forecast: {pt}" + (" · 🧭 breakout just started" if cp and cp["fire"] and f.TRUST["cp"] else ""))
        surv = {(x["kind"], x["label"]): x for x in state.get("fc_surv") or []}
        for kind, label in (("mech", mech[0] if mech else None), ("genre", g["genre"] if g else None), ("all", "all games")):
            x = surv.get((kind, label))
            if x and x.get("median") is not None:
                lines.append(f"⏳ {label} hits usually keep half their peak players ~{x['median']} days")
                break
    except Exception:
        pass
    try:
        ps = ctx["P"].score(db, today, [uid]).get(uid)
        if ps:
            bits = [f"🧠 Promotion chance next 7 days: **{_pct(ps['p'])}**"]
            if ps.get("weak"):
                bits.append(f"weak spot: {ctx['P'].LABEL[ps['weak'][0]].split(' (')[0]}")
            lines.append(" · ".join(bits))
    except Exception:
        pass
    try:
        import roblox_direct as RD
        ab = RD.abroad(state, uid, today)
        if ab:
            lines.append("🌍 Charting abroad first: " + ", ".join(f"{c.upper()} #{r}" for c, r in ab[:5]))
        import events as EV
        ev = EV.event_of(state, name)
        if ev:
            lines.append(f"⚠️ Taking part in a Roblox event (\"{ev}\") — part of its numbers are the event")
        cp = (state.get("icon_copies") or {}).get(uid)
        if cp:
            lines.append(f"🖼️ Its icon is nearly identical to {state['games'].get(cp[0], {}).get('name', cp[0])}'s")
    except Exception:
        pass
    ts = (state.get("ts") or {}).get(uid)
    if ts is not None:
        lines.insert(1, f"🚀 **Trend Score {ts}**/100 — chance its players double within 2 weeks")
    pm = (state.get("_preds") or {}).get(uid)
    if pm is None:
        row = db.execute("SELECT prob FROM predictions WHERE uid=? ORDER BY day DESC LIMIT 1", (uid,)).fetchone()
        pm = row["prob"] if row else None
    if pm is not None:
        lines.append(f"🎯 Breakout chance: {_pct(min(pm, 0.95))}")
    if compact:
        return name, url, lines
    return {"title": f"🔎 {name[:80]}", "url": url, "description": "\n".join(lines)[:4000], "color": 0x5865F2}


def theme_answer(db, state, word, ctx):
    fmt, today = ctx["fmt"], ctx["today"]
    w = norm(word)
    key = ("b:" if " " in w else "w:") + w
    rows = db.execute("SELECT * FROM theme_daily WHERE theme=? AND day>=? ORDER BY day",
                      (key, _s(_d(today) - timedelta(days=15)))).fetchall()
    if not rows and w.endswith("s"):
        key = key[:-1]
        rows = db.execute("SELECT * FROM theme_daily WHERE theme=? AND day>=? ORDER BY day",
                          (key, _s(_d(today) - timedelta(days=15)))).fetchall()
        w = w[:-1]
    lines = []
    if rows:
        last = rows[-1]
        wk = next((r for r in rows if r["day"] == _s(_d(last["day"]) - timedelta(days=7))), None)
        chg = f" ({(last['ccu'] / wk['ccu'] - 1) * 100:+.0f}% vs a week before)" if wk and wk["ccu"] else ""
        lines.append(f"**{last['games']}** games with \"{w}\" in the title · **{fmt(last['ccu'])}** players{chg}")
        lines.append(f"🆕 {last['new7']} new this week (vs {last['new7_prev']} the week before) · "
                     f"{last['studios7']} studios · {last['hits']} with {fmt(C.THEME_HIT_CCU)}+ players")
        verdict = ("🔥 **Trending up** — new copies arriving and players growing" if last["new7"] > last["new7_prev"] and chg.startswith(" (+")
                   else "📈 Players growing, but few new copies yet" if chg.startswith(" (+")
                   else "🧬 Copies arriving, players not growing yet" if last["new7"] > last["new7_prev"]
                   else "▫️ Not trending right now")
        lines.append(verdict)
    else:
        lines.append(f"No games with \"{w}\" in the title in the bot's database.")
    tops = []
    for r in db.execute("""SELECT g.uid, g.name, d.peak FROM daily d JOIN games g ON g.uid=d.uid
                           WHERE d.day=? AND d.peak IS NOT NULL ORDER BY d.peak DESC""", (_s(_d(today) - timedelta(days=1)),)):
        if re.search(r"\b" + re.escape(w), norm(r["name"])):
            tops.append(r)
            if len(tops) >= 6:
                break
    if tops:
        lines.append("Top games: " + ", ".join(f"[{t['name'][:28]}]({ctx['link'](t['uid'], state).strip('<>')}) {fmt(t['peak'])}"
                                              for t in tops))
    return {"title": f"🌱 Theme: \"{w}\"", "description": "\n".join(lines)[:4000], "color": 0x2ECC71}


def _stem(w):
    """Plural -> singular, so a title-prefix match finds both ("boats" -> "boat" matches boat and boats)."""
    if w.endswith("ies") and len(w) > 4:
        return w[:-3] + "y"
    if w.endswith("s") and not w.endswith("ss") and len(w) > 3:
        return w[:-1]
    return w


def themes_answer(db, state, words, ctx):
    """Several related title words treated as one theme: how big, how fast it's moving, who's new, what it earns."""
    fmt, today = ctx["fmt"], ctx["today"]
    roots = []
    for w in words:
        st = _stem(w)
        for k, rel in RELATED.items():
            if st == k or w in rel or st in rel:
                roots += rel
        roots.append(st)
    roots = list(dict.fromkeys(r for r in roots if len(r) >= 3))
    if any(" " in r for r in roots):   # phrase: also catch the joined spelling ("code rot" -> "coderot")
        roots += [r.replace(" ", "") for r in roots if " " in r]
    rx = re.compile(r"\b(" + "|".join(re.escape(r) for r in roots) + r")")
    y = _s(_d(today) - timedelta(days=1))
    wk = _s(_d(today) - timedelta(days=8))
    young_cut = _s(_d(today) - timedelta(days=60))
    def avg(r):
        return (r["sum_ccu"] / r["n"]) if r["n"] and r["n"] >= 3 else (r["peak"] or 0) * 0.75
    now, before, hits, per_word = {}, {}, {}, {}
    for r in db.execute("""SELECT g.uid, g.name, g.created, d.day, d.peak, d.sum_ccu, d.n, d.rev_usd FROM daily d
                           JOIN games g ON g.uid=d.uid WHERE d.day IN (?, ?)""", (y, wk)):
        m = rx.search(norm(r["name"]))
        if not m:
            continue
        (now if r["day"] == y else before)[r["uid"]] = avg(r)
        if r["day"] == y:
            hits[r["uid"]] = r
            per_word.setdefault(m.group(1), []).append(avg(r))
    if not now:
        return {"title": "🌱 Theme: " + " / ".join(words), "color": 0x2ECC71,
                "description": "No games with those words in the title in the bot's database yet."}
    tot, tot_b = sum(now.values()), sum(v for u, v in before.items() if u in now)
    both = [u for u in now if u in before]
    chg = (sum(now[u] for u in both) / sum(before[u] for u in both) - 1) * 100 if both and sum(before[u] for u in both) else None
    young = [u for u in now if (hits[u]["created"] or "")[:10] >= young_cut]
    new7 = [u for u in now if (hits[u]["created"] or "")[:10] >= _s(_d(today) - timedelta(days=7))]
    lines = [f"Title words: {', '.join(roots[:14])}",
             f"**{len(now)}** games · **{fmt(tot)}** players on average yesterday"
             + (f" · **{chg:+.0f}%** vs a week before (same games)" if chg is not None else ""),
             f"🆕 {len(new7)} launched this week · {len(young)} under 2 months old · "
             f"{sum(1 for u in young if now[u] >= 1000)} of those have 1K+ players"]
    if chg is not None:
        verdict = ("🔥 **Influx** — new games arriving and players growing" if len(new7) >= 5 and chg > 10
                   else "📈 Players growing, but few new games yet — early" if chg > 10
                   else "🧬 New games arriving, players flat — crowding" if len(new7) >= 5
                   else "▫️ **No influx** — steady, few new games")
        lines.append(verdict)
    pw = sorted(per_word.items(), key=lambda kv: -sum(kv[1]))[:6]
    lines.append("By word: " + " · ".join(f"\"{w}\" {len(v)} games, {fmt(sum(v))}" for w, v in pw))
    link = lambda u: ctx["link"](u, state).strip("<>")
    top = sorted(now, key=lambda u: -now[u])[:5]
    lines.append("")
    lines.append("**Biggest:** " + ", ".join(f"[{hits[u]['name'][:28]}]({link(u)}) {fmt(now[u])}" for u in top))
    risers = sorted([u for u in young if before.get(u) and now[u] >= 300 and now[u] >= 1.2 * before[u]],
                    key=lambda u: -(now[u] / before[u]))[:5]
    if risers:
        lines.append("**Young and rising:** " + ", ".join(f"[{hits[u]['name'][:28]}]({link(u)}) ×{now[u] / before[u]:.1f}" for u in risers))
    try:
        rev = []
        for r in db.execute("SELECT uid, AVG(rev_usd) a FROM daily WHERE day>=? AND day<? AND rev_usd IS NOT NULL GROUP BY uid",
                            (_s(_d(today) - timedelta(days=7)), today)):
            if r["uid"] in now and now[r["uid"]] >= 400:
                rev.append((r["a"] * 30.4, r["a"] * 30.4 / now[r["uid"]]))
        if len(rev) >= 4:
            lines.append(f"💰 {len(rev)} with earnings estimates · typical **{ctx['MO'].usd(median(m for m, _ in rev))}/month** · "
                         f"**{ctx['MO'].usd(median(p for _, p in rev))}** per player")
    except Exception:
        pass
    return {"title": "🌱 Theme: " + " / ".join(words[:5]), "description": "\n".join(lines)[:4000], "color": 0x2ECC71,
            "footer": {"text": "players = average online yesterday · change = same games vs 8 days ago"}}


def models_lines(db, state, today, fmt):
    """Every model's track record in one place: which algorithm won its walk-forward test, accuracy, scorecard."""
    import combined as CB
    import engage as E
    import forecast as FC
    import learn as L
    import promo as P
    import themes as T
    import trend as TS
    import warehouse as W
    out = [f"_Model check · {today}_", ""]
    for title, fn in (("🧠 Algorithm mirror", lambda: P.report_lines(db, today)),
                      ("⭐ Trend Score", lambda: TS.weekly_lines(db, state, today)),
                      ("💥 Explosion model + alert scorecard", lambda: L.report_lines(db, today, fmt)),
                      ("🧮 Combined alert chance", lambda: CB.report_lines(db, today)),
                      ("🌱 Theme model", lambda: T.report_lines(db, today, fmt)),
                      ("📈 Forecasts", lambda: FC.weekly_lines(state, fmt))):
        try:
            ls = [l for l in fn() if l is not None]
        except Exception as e:
            ls = [f"(couldn't build: {e.__class__.__name__})"]
        if ls:
            out += [f"**{title}**"] + ls + [""]
    try:
        sw = W.meta_get(db, "stick_weights") or {}
        out += ["**📏 Stickiness weights**", E.weights_label(db)
                + (f" — learned from {sw['n']:,} game-weeks" if sw.get("learned") else
                   f" — starting weights ({sw.get('n', 0):,} of {C.STICK_LEARN_MIN} game-weeks needed to learn)"), ""]
    except Exception:
        pass
    try:
        bf = db.execute("SELECT COUNT(*) n, SUM(status LIKE 'ok%') ok FROM backfill").fetchone()
        out.append(f"📥 Past histories downloaded: **{bf['ok'] or 0:,}** games ({bf['n']:,} tried)")
    except Exception:
        pass
    return out


def models_cards(db, state, today, fmt):
    cards, cur = [], []
    for l in models_lines(db, state, today, fmt):
        if sum(len(x) + 1 for x in cur) + len(l) > 3800:
            cards.append(cur)
            cur = []
        cur.append(l)
    if cur:
        cards.append(cur)
    return [{"title": "🎯 How accurate is the bot" + (f" ({i + 1}/{len(cards)})" if len(cards) > 1 else ""),
             "description": "\n".join(c), "color": 0x9B59B6} for i, c in enumerate(cards)]


def mechanic_answer(state, mech, ctx):
    fmt = ctx["fmt"]
    tab = ctx["I"].mechanic_table(state, ctx["today"])
    r = next((x for x in tab if x["mech"] == mech), None)
    if not r:
        return {"title": f"🧭 {mech}", "description": "No data yet.", "color": 0x1ABC9C}
    chg = f"{r['chg']:+.0f}%" if r["chg"] is not None else "—"
    lines = [f"{r['label']} · **{fmt(r['now'])}** average players this week ({chg} vs last)",
             f"{r['games']} games · {r['new']} new this week · {r['hits']} new hits",
             "Top: " + ", ".join(f"{n[:26]} ({fmt(p)})" for p, n, _ in r["top"])]
    return {"title": f"🧭 {mech}", "description": "\n".join(lines), "color": 0x1ABC9C}


def genre_answer(db, state, genre, ctx):
    fmt, today = ctx["fmt"], ctx["today"]
    rows = db.execute("""SELECT g.uid, g.name, d.peak FROM daily d JOIN games g ON g.uid=d.uid
                         WHERE d.day=? AND g.genre=? ORDER BY d.peak DESC LIMIT 8""",
                      (_s(_d(today) - timedelta(days=1)), genre)).fetchall()
    lines = [f"Top {genre} games yesterday:"] + [f"• [{r['name'][:36]}]({ctx['link'](r['uid'], state).strip('<>')}) — {fmt(r['peak'])}" for r in rows]
    try:
        gt = {x["genre"]: x for x in ctx["HOLD"].genre_table(db, state)}
        x = gt.get(genre)
        if x:
            lines.append(f"🏛️ {_pct(x['share'])} of its games are long-term (median hold {x['median']:.2f}× typical)")
    except Exception:
        pass
    return {"title": f"🎮 Genre: {genre}", "description": "\n".join(lines), "color": 0x1ABC9C}


def help_card(hint=None):
    ex = ["`how is Wash the Car doing`", "`Be a Pirate vs Pilfering Pirates`", "`is chocolate trending`", "`any sea/boat/pirate games trending`", "`how accurate is the bot`",
          "`tycoon games`", "`what's rising`", "`which genres earn the most`", "`tycoon money`", "`long term games`", "`what is roblox rewarding`", "`what's coming up`"]
    d = (f"I couldn't match \"{hint}\" to a game or theme.\n\n" if hint else "") + "Try:\n" + "\n".join("• " + e for e in ex)
    return {"title": "❓ Ask the trend bot", "description": d, "color": 0x95A5A6}


def answer(db, state, question, ctx):
    """Returns (content line, [cards])."""
    kind, arg = classify(question, state, db)
    q = f"**Q:** {question[:200]}"
    if kind == "models":
        return q, models_cards(db, state, ctx["today"], ctx["fmt"])
    if kind == "live":
        return q, [live_card(arg)]
    if kind == "themes":
        return q, [themes_answer(db, state, arg, ctx)]
    if kind == "game":
        if not arg:
            return q, [help_card(question)]
        best = arg[0]
        cards = [game_card(db, state, best[1], ctx)]
        others = [n for s, u, n in arg[1:] if s >= 0.5]
        if others:
            cards[0]["footer"] = {"text": "Did you mean: " + " · ".join(o[:30] for o in others)}
        return q, cards
    if kind == "compare":
        cards = []
        for part in arg:
            hits = find_games(state, db, part, 1)
            if hits:
                name, url, lines = game_card(db, state, hits[0][1], ctx, compact=True)
                cards.append({"title": f"🔎 {name[:80]}", "url": url, "description": "\n".join(lines)[:2000], "color": 0x5865F2})
            else:
                cards.append(theme_answer(db, state, part, ctx))
        return q, cards
    if kind == "theme":
        return q, [theme_answer(db, state, arg, ctx)]
    if kind == "mechanic":
        return q, [mechanic_answer(state, arg, ctx)]
    if kind == "genre":
        return q, [genre_answer(db, state, arg, ctx)]
    if kind == "top":
        try:  # refresh forecasts and promotion scores so the board has every signal
            young = {g for g, r in state["games"].items() if ctx["pctx"]["is_young"](r, ctx["today"])}
            ctx["FC"].update(db, state, ctx["today"], young, ctx["I"].mechanics_of)
            state["_promo"] = ctx["P"].score(db, ctx["today"], list(young))
        except Exception:
            pass
        rows = ctx["PR"].watch_board(state, ctx["today"], state.get("cutoff") or 500, ctx["t"], ctx["pctx"], limit=10)
        lines = [ctx["PR"].board_line(x, ctx["pctx"], state) for x in rows] or ["Nothing stands out yet."]
        return q, [{"title": "🎮 Games to watch right now", "description": "\n".join(lines),
                    "footer": {"text": ctx["PR"].LEGEND}, "color": 0xED4245}]
    if kind == "longterm":
        cards = [c for c in ctx["PR"].weekly_cards(db, state, ctx["today"], ctx["pctx"], []) if c and "Long-term" in c["title"]]
        return q, cards or [help_card()]
    if kind == "algorithm":
        cards = [c for c in ctx["PR"].weekly_cards(db, state, ctx["today"], ctx["pctx"], []) if c and "algorithm" in c["title"]]
        return q, cards or [help_card()]
    if kind == "money":
        M = ctx["MO"]
        rows = M.table(db, state, ctx["today"], ctx["I"].mechanics_of)
        words = [w for w in norm(question).split() if w not in STOP and not re.match(
            r"(money|revenue|earn\w*|profit\w*|income|robux|monetis\w*|monetiz\w*|most|highest|which|genre|genres|best)$", w)]
        sub = [r for r in rows if words and all(w in norm(r["name"] + " " + r["genre"] + " " + r["mech"]) for w in words)]
        lines = M.report_lines(sub or rows, ctx["fmt"], lambda u: ctx["link"](u, state).strip("<>"), n_top=5, bench=False)
        try:
            import passes as PA
            lines += [""] + PA.lines(sub or rows, PA.load(db))
        except Exception:
            pass
        title = f"💰 Earnings: {' '.join(words)}" if sub else "💰 What earns the most"
        return q, [{"title": title, "description": "\n".join(lines)[:4000], "color": 0xFAA61A,
                    "footer": {"text": "RoWatcher revenue estimates, last 7 days · $/player = monthly $ per concurrent player"}}]
    if kind == "coming":
        ups = ctx["FUT"].upcoming(db, ctx["today"])
        lines = [f"🔮 **{u['name'][:40]}** · {ctx['PR']._when(u)} · {ctx['PR']._status(u)}" for u in ups[:10]] or ["Nothing on the calendar."]
        return q, [{"title": "🔮 Coming up", "description": "\n".join(lines), "color": 0xE91E63}]
    return q, [help_card()]
