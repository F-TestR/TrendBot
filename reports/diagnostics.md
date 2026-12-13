# Diagnostics · 2026-12-13

_generated 2026-12-13T10:54:58Z · models retrained in memory only_

## Tables and coverage

- games: 10,884
- daily: 353,340
- hourly: 1,464,552
- alerts: 10,662
- predictions: 3,137
- backfill: 6,538
- trend_feats: 38,054
- promo_preds: 124,030
- theme_daily: 92,818
- theme_preds: 45,643
- hold_weekly: 21,164
- engage_weekly: 29,229
- fc_preds: 59,316
- cp_fires: 450
- renames: 10,399
- effects: 9,568
- upstream: 209,038
- database file: 258 MB
- daily covers 2026-07-26 → 2026-12-13 (141 days)

game-days per day, last 21 days (live / backfill / other):
- 2026-11-22: 2,887 / 279 / 218 · most readings of one game that day (≈ runs): 294
- 2026-11-23: 2,921 / 238 / 231 · most readings of one game that day (≈ runs): 291
- 2026-11-24: 2,798 / 248 / 217 · most readings of one game that day (≈ runs): 295
- 2026-11-25: 2,929 / 204 / 212 · most readings of one game that day (≈ runs): 294
- 2026-11-26: 2,882 / 222 / 217 · most readings of one game that day (≈ runs): 296
- 2026-11-27: 2,880 / 214 / 189 · most readings of one game that day (≈ runs): 295
- 2026-11-28: 2,859 / 208 / 200 · most readings of one game that day (≈ runs): 294
- 2026-11-29: 607 / 250 / 577 · most readings of one game that day (≈ runs): 162
- 2026-11-30: 2,962 / 186 / 0 · most readings of one game that day (≈ runs): 290
- 2026-12-01: 550 / 263 / 619 · most readings of one game that day (≈ runs): 185
- 2026-12-02: 2,539 / 195 / 213 · most readings of one game that day (≈ runs): 292
- 2026-12-03: 2,549 / 172 / 229 · most readings of one game that day (≈ runs): 289
- 2026-12-04: 2,905 / 127 / 190 · most readings of one game that day (≈ runs): 286
- 2026-12-05: 3,075 / 119 / 177 · most readings of one game that day (≈ runs): 60
- 2026-12-06: 2,864 / 99 / 201 · most readings of one game that day (≈ runs): 24
- 2026-12-07: 3,004 / 96 / 176 · most readings of one game that day (≈ runs): 24
- 2026-12-08: 2,933 / 52 / 173 · most readings of one game that day (≈ runs): 24
- 2026-12-09: 2,814 / 54 / 182 · most readings of one game that day (≈ runs): 24
- 2026-12-10: 2,528 / 44 / 205 · most readings of one game that day (≈ runs): 24
- 2026-12-11: 2,778 / 27 / 173 · most readings of one game that day (≈ runs): 24
- 2026-12-12: 2,523 / 14 / 0 · most readings of one game that day (≈ runs): 24
- 2026-12-13: 2,520 / 5 / 0 · most readings of one game that day (≈ runs): 4
- alerts: 2026-10-22 → 2026-12-13 (52 distinct)
- trend_feats: 2026-10-26 → 2026-12-12 (47 distinct)
- promo_preds: 2026-10-24 → 2026-12-12 (49 distinct)
- theme_daily: 2026-08-25 → 2026-12-11 (109 distinct)
- hold_weekly: 2026-09-02 → 2026-12-09 (15 distinct)
- engage_weekly: 2026-09-02 → 2026-12-09 (15 distinct)

state.json: 4.9 MB · biggest keys:
- games: 2.21 MB
- src: 0.87 MB
- rbx_direct: 0.75 MB
- upstream: 0.27 MB
- icon_changes: 0.20 MB
- ins: 0.17 MB
- hold: 0.17 MB
- icons: 0.16 MB
- stick: 0.10 MB
- alerts: 0.09 MB
- rw_trends: 0.08 MB
- tag_seen: 0.07 MB

_0.1s_

## How often games are really read

readings per game on 2026-12-12 (10th / 25th / median / 75th / 90th percentile), by the game's daily high:
- <500: 365 games · 1 / 1 / 1 / 1 / 1 · 100% have under 3 readings
- 500–2K: 1,079 games · 1 / 1 / 1 / 1 / 1 · 100% have under 3 readings
- 2K–10K: 895 games · 1 / 1 / 1 / 1 / 1 · 100% have under 3 readings
- 10K+: 184 games · 1 / 1 / 1 / 1 / 1 · 100% have under 3 readings

hour-adjusted daily average ÷ daily high (games with 8+ readings) — the code assumes 0.75 when a day has under 3 readings:
- <500: —
- 500–2K: —
- 2K–10K: —
- 10K+: —

_0.0s_

## Alerts, updates, breakouts

alerts by kind: total · first day · last day · last 7 days
- abroad: 2902 · 2026-10-26 · 2026-12-13 · 505
- surge: 2543 · 2026-10-23 · 2026-12-13 · 376
- copy: 2006 · 2026-10-23 · 2026-12-13 · 424
- new: 1706 · 2026-10-22 · 2026-12-13 · 182
- early: 527 · 2026-10-22 · 2026-12-13 · 66
- breakout: 328 · 2026-10-23 · 2026-12-12 · 19
- chart: 180 · 2026-10-22 · 2026-12-12 · 19
- update: 144 · 2026-10-22 · 2026-12-13 · 11
- heat: 117 · 2026-10-25 · 2026-12-13 · 22
- longterm: 114 · 2026-10-24 · 2026-12-10 · 15
- studio: 82 · 2026-10-28 · 2026-12-12 · 10
- predict: 13 · 2026-10-30 · 2026-12-10 · 4

update events kept in memory: 400 (cap 400) · with a day-3 result: 1 · dates 2026-12-07 → 2026-12-13
icon/title changes in memory: 2000 · kinds: {"icon": 361, "title": 1639}
breakouts logged: 410 · days from breakout to peak, all: 0 / 0 / 2 / 7 / 10 · only those 14+ days old (338): 0 / 0 / 2 / 7 / 10

_0.0s_

## Plumbing: runs, alert cards, sources, backup

last full run: 2026-12-13T03:04:05.866048+00:00 · RoWatcher requests by day: {"2026-12-10": 57, "2026-12-11": 122, "2026-12-12": 63, "2026-12-13": 62}
alert cards by day: {"2026-12-10": 9, "2026-12-11": 11, "2026-12-12": 9, "2026-12-13": 4} · pings: {"2026-12-10": 4, "2026-12-11": 6, "2026-12-12": 4, "2026-12-13": 2}
alerts waiting for a slot: 82 · strongest: 0.34 🔥 Heating up on 2 platforms: LETHAL APE ; 0.32 🚀 Surging: Cross Country 🚗 [Road Trip]; 0.30 🚀 Surging: Road to Area 51; 0.28 🚀 Surging: IT HELPS YOU CLEAN; 0.28 🆕 Just crossed 2.0K players: [🕺] In This
yesterday's alert priorities: 200 alerts · top 12th = 0.3495 · 0.0706 / 0.088 / 0.103 / 0.174 / 0.311

alert type → chance it's followed by an explosion (starting guess → now, matured alerts behind it):
- chart: 0.350 → 0.485 (114 matured)
- heat: 0.250 → 0.302 (33 matured)
- trend: 0.300 → 0.300 (0 matured)
- predict: 0.350 → 0.276 (9 matured)
- breakout: 0.180 → 0.246 (247 matured)
- update: 0.050 → 0.214 (8 matured)
- cp: 0.200 → 0.200 (0 matured)
- theme: 0.200 → 0.200 (0 matured)
- bridge: 0.150 → 0.150 (0 matured)
- future: 0.150 → 0.150 (0 matured)
- surge: 0.100 → 0.114 (685 matured)
- abroad: 0.090 → 0.102 (681 matured)
- longterm: 0.120 → 0.089 (74 matured)
- studio: 0.200 → 0.088 (48 matured)
- copy: 0.080 → 0.088 (454 matured)
- new: 0.055 → 0.071 (1101 matured)
- early: 0.040 → 0.060 (159 matured)

outside sources last worked: {"steam": "2026-12-13T03:04:05.866048+00:00", "wikipedia": "2026-12-13T03:04:05.866048+00:00", "calendar": "2026-12-13T03:04:05.866048+00:00", "yt_trending": "2026-12-13T03:04:05.866048+00:00"}
outside sources failing today: {} · Wikipedia days held: ['2026-12-04', '2026-12-05', '2026-12-06', '2026-12-07', '2026-12-08', '2026-12-09', '2026-12-10', '2026-12-11', '2026-12-12']
backfill by status: {"error:1": 52, "error:2": 31, "error:3": 423, "ok": 3894, "ok-old": 1529, "ok2": 609}
worldwide trending lists last read: 2026-12-13T03:04:05.866048+00:00 · games in them: 139 · theme words saved for search: ['winter', 'snow', 'monkey', 'pets', 'kill', 'card', 'race', 'zero', 'would', 'time']
title tags currently treated as Roblox events: {"thanksgiving": "2026-11-24", "plus days": "2026-12-05", "advent": "2026-12-05"}
backup: encrypted backup saved (72.1 MB)

_0.0s_

## Digest and weekly cards, built from today's data (not posted)

daily digest: 5 cards built — 📊 Daily digest · Sun 13 Dec · 🎮 Games to watch · 🌱 Trends · 🔮 Coming up & outside Roblox · 👀 Watchlist

weekly report: 9 cards built — 🗓️ Weekly report · week to Sun 13 Dec · 🧭 Mechanics: biggest moves · 🧠 What Roblox's algorithm is rewarding · 🏛️ Long-term games · ⏱ Engagement (from badges) · 🧩 What lasting games have in common · 📈 Forecasts & how long hits last · 🛠️ Do updates, icons and titles help? · 🔬 Are the predictions working?

**📊 Daily digest · Sun 13 Dec**
🚀 **Biggest riser:** [Clean a Pool!💦](https://www.roblox.com/games/105806886567421) — ×24.8 to 25.5K
🔥 **Hottest across platforms:** [LETHAL APE MORPH](https://www.roblox.com/games/100348186435194) — heat 83
⏱ **Most playtime per player:** [(🎄UPD) Chop a Tree and Grow an Egg](https://www.roblox.com/games/86473586185495) — 65 min/day
🔮 **Coming up:** Avengers: Doomsday (in 2 days) — ✨ not on Roblox yet
⚠️ **Watchlist falling:** Clone Baby Care (Anomaly) -41% week on week
📥 **Also flagged** (didn't make the day's 12 alert cards; strongest first): 🌍 Climbing abroad first: [JUPITER INCIDENT]🔑Survive Keys in Area 51🔦; 📈 Entered Roblox's algorithm charts: Real Plane Damage [CRASH PHYSICS]; 🚀 Trend Score 35: Bike Engine [NEW]; 🚀 Trend Score 36: ABC Lima Dasar! [🇮🇩]; 🌍 Climbing abroad first: Steal an Phone (+75 more)
🎄 **Christmas season:** 14% of games are running Christmas events — growth, earnings and "trending" numbers are inflated by them; expect a broad dip when it ends

**🎮 Games to watch**
**[LETHAL APE MORPH](https://www.roblox.com/games/100348186435194)** — 4.0K playing · 32d old · **×4.1** 🔥83 📺221.7K
**[(UPD3) Anime Pixel Defense](https://www.roblox.com/games/119794779241962)** — 17.1K playing · 29d old · **×4.4** 🔥70
**[Think Fast! Word Duel](https://www.roblox.com/games/73228667647696)** — 7.5K playing · 20d old · **×6.0** 🔥64
**[ROB RUSH](https://www.roblox.com/games/134478737307892)** — 4.3K playing · 19d old · **×7.3** 🔥64
**[(🎄UPD) Chop a Tree and Grow an Egg](https://www.roblox.com/games/86473586185495)** — 55.9K playing · 39d old · **×3.7** 🔥71 ⏱65m
**[Build Your Dreams!  🔨](https://www.roblox.com/games/89435993101348)** — 14.4K playing · 21d old · **×4.6** 🔥65
**[Road to Area 51](https://www.roblox.com/games/115862955981341)** — 128.1K playing · 28d old · **×3.8** 🔥67 ⏱37m
**[(BETA) Fated Realms](https://www.roblox.com/games/94585002408436)** — 2.1K playing · 35d old · **×4.2** 🔥62 📺149.8K

**🗓️ Weekly report · week to Sun 13 Dec**
🎄 **Christmas season:** 14% of games are running Christmas events — growth, earnings and "trending" numbers are inflated by them; expect a broad dip when it ends
🧭 **Demand:** Anime / fighting style +91% · Merge / clicker -23%
🏛️ **Most long-term genre:** Social — 64% of its games reliably hold players on weekdays (all genres: 14%)
📏 **Stickiest young game:** [(UPD3) Anime Pixel Defense](https://www.roblox.com/games/119794779241962) — 100/100
⏱ **Most playtime (young):** [Warnetopia: Internet Cafe](https://www.roblox.com/games/106267220422944) — 136 min/player/day

**🧭 Mechanics: biggest moves**
🟡 **Anime / fighting style** · 1.4M (+91%) · 13 new · 1 hit
🟡 **Eat / grow big** · 112.0K (+91%) · 6 new
🟡 **Vehicles / riding** · 276.0K (+37%) · 18 new · 1 hit
🟡 **Disasters / survival** · 205.8K (+36%) · 26 new · 2 hits
🟡 **Care / baby / pets** · 1.0M (+32%) · 9 new · 1 hit
🟡 **Roleplay / life** · 875.8K (+30%) · 19 new · 1 hit
💥 34 breakouts: [Clean a Pool!💦](https://www.roblox.com/games/105806886567421), [(2x WEEKEND) Shadowba…](https://www.roblox.com/games/131671762297520), [Horror One Block (GUN…](https://www.roblox.com/games/83267598392288)

**🧠 What Roblox's algorithm is rewarding**
🟥🟥🟥🟥🟥 favourite rate
🟥🟥🟥🟥🟥🟥 revenue per player — _fast-growing games are full of new players who haven't paid yet, so this mostly means "is growing", not that Roblox punishes monetisation_
🧪 enters a Roblox chart within 7 days: predictions the bot made scored **0.74** · top 10% came true 23% vs 6.9% overall
🧪 players up 50%+ within 7 days: predictions the bot made scored **0.86** · top 10% came true 48% vs 8.9% overall

**🏛️ Long-term games**
Weekday hold is 77% the game, 23% week-to-week noise — so one good week proves little
**Social** · 64% long-term (23/36, likely 50%–76%) ✅
**Sports & Racing** · 23% long-term (16/69, likely 16%–32%) ✅
**Action** · 17% long-term (31/186, likely 13%–22%)
**Simulation** · 14% long-term (107/753, likely 12%–16%)
**Shooter** · 18% long-term (14/76, likely 12%–27%)
Young games already long-term: [Pixel Z (GOGETA ULTRA)](https://www.roblox.com/games/88379863274840), [(❄️) DONT LET IT HEAR](https://rowatcher.com/games/10773866961), [RUN FROM THE DOGS!!](https://www.roblox.com/games/84658855641517)
Stickiest young games: [(UPD3) Anime Pixel De…](https://www.roblox.com/games/119794779241962) (100), [Bit Ghoul (KAKUJA)](https://rowatcher.com/games/10771126051) (100), [(❄️) Roll a Username](https://rowatcher.com/games/10777301850) (98)

**⏱ Engagement (from badges)**
Typical game: **43 min** per player per day (96 games measured)
⏱ [Warnetopia: Internet Cafe](https://www.roblox.com/games/106267220422944) · **136 min** · 118.2K/day
⏱ [(⭐UPD 6) Anime Nexus RNG : JOJO U…](https://www.roblox.com/games/85829558919037) · **106 min** · 99.4K/day
⏱ [(Data Fix) Jujutsu Ragdoll Sandbox](https://www.roblox.com/games/86120014865160) · **96 min** · 108.3K/day
⏱ [คนใต้เนทีฟ - Native Southerner ](https://www.roblox.com/games/129481103505596) · **85 min** · 848.1K/day

**🧩 What lasting games have in common**
✅ leaderboards · **1.9×** as likely to be long-term (likely 1.3–2.8×, 156 games)
✅ pets / collecting · **1.6×** as likely to be long-term (likely 1.2–2.1×, 436 games)
🧪 Stickiness score vs players kept 4 weeks later (weights learned on other weeks): **+0.33** (4,157 game-weeks; 0 = no link)

**📈 Forecasts & how long hits last**
📈 Peak forecasts (made on day 5): typically off by **151%**; 45% within 2× of the real peak (403 games — only rises the bot watched from their start are checked)
   ↳ not proven enough to quote numbers (needs 30+ games with 60% within 2×): the bot says "big rise ahead / more growth / near its peak" instead
🧭 Breakout-start signal: followed by 2× players within 2 weeks **9%** of the time vs 14% for any young game (145 firings) · **alerts paused** until it beats that by 1.3× over 20+ firings
⏳ A typical hit keeps half its peak players for **7 days** (2432 games that peaked while the bot was watching; 1904 have dropped below half so far)
By weekday hold in the weeks BEFORE the peak: average weekday hold **11d** (343) · holds weekday players well **9d** (430) · holds them poorly **4d** (92)
By mechanic: Battles / army **8d** (94) · Sports **8d** (57) · Fashion / makeup **8d** (13) · Roleplay / life **7d** (98)
By genre: Social **28d** (36) · Action **9d** (198) · Obby & Platformer **9d** (156) · RPG **9d** (71)

**🛠️ Do updates, icons and titles help?**
▫️ **Updates after a quiet week**: -2% (likely -8% to +1%) vs similar games that changed nothing · 29% beat them by 10%+ (175 measured)
✅ **Icon changes**: +8% (likely +4% to +11%) vs similar games that changed nothing · 47% beat them by 10%+ (378 measured)
✅ **Title changes**: +1% (likely +0% to +2%) vs similar games that changed nothing · 39% beat them by 10%+ (5072 measured)
🖼️ 10 young games use an icon nearly identical to a hit from another studio (last 30 days)

**🔬 Are the predictions working?**
🚀 **Trend Score** — chance a young game at least doubles and passes 5,000 players within 2 weeks · now using: **learned**
• Starting formula vs real outcomes: accuracy **0.77** (likely 0.75–0.79) · its top 10% took off 24% of the time vs 7.7% for all · 21,791 snapshots over 34 days
• Learned model — Honest test: accuracy **0.81** (likely between 0.78 and 0.83) · 0.5 = coin flip · top 10% picks came true **31%** of the time vs 8% for all · 10,358 predictions, each made by a model trained only on outcomes already known at the time
🎯 Explosion model: **0.77** (0.66–0.87) · top 10% came true 6.9% vs 2.2%
🌱 Theme model: not provable yet (too few finished breakouts among games watched live) — its picks aren't used

_8.3s_

## Trend Score

snapshots old enough to score: 26,987 over 35 days (2026-10-26 → 2026-11-29)

take-off rate by size at the time of the snapshot (took off / snapshots):
| definition | <500 | 500–2K | 2K–10K | 10K+ | all |
|---|---|---|---|---|---|
| old (2× and 1,000, one day) | 439/1121 (39.2%) | 2554/10361 (24.7%) | 1165/8724 (13.4%) | 181/1831 (9.9%) | 4339/22037 (19.7%) |
| 2× and 5,000, one day | 65/1121 (5.8%) | 791/10361 (7.6%) | 1124/8724 (12.9%) | 181/1831 (9.9%) | 2161/22037 (9.8%) |
| NEW (2× and 5,000, two days) | 52/1121 (4.6%) | 662/10361 (6.4%) | 857/8724 (9.8%) | 121/1831 (6.6%) | 1692/22037 (7.7%) |
| 2× and 2,000, two days | 206/1121 (18.4%) | 1730/10361 (16.7%) | 894/8724 (10.2%) | 121/1831 (6.6%) | 2951/22037 (13.4%) |

starting formula vs the NEW outcome: {"n": 22037, "pos": 1692, "auc": 0.773, "base": 0.077, "top": 0.238, "top_n": 2203, "lo": 0.756, "hi": 0.791}
scores as shown at the time vs the NEW outcome: AUC 0.768
- shown 50–100: 243/1047 took off (23%)
- shown 25–50: 330/1366 took off (24%)
- shown 10–25: 452/2934 took off (15%)
- shown 0–10: 667/16690 took off (4%)
starting-formula raw scores (10/25/50/75/90th pct): 0.00583 / 0.0106 / 0.0252 / 0.122 / 0.469
calibration of the starting formula: {"n": 22037, "pos": 1692, "days": 35, "cal": {"a": 0.41795572076076265, "b": -1.4967352569228431}, "auc": 0.773, "lo": 0.756, "hi": 0.791, "base": 0.077, "top": 0.238}
learned model status: {"day": "2026-12-13", "examples": 22037, "positives": 1692, "days": 35, "trained": true, "champion": "simple", "wf": {"folds": 4, "horizon": 14, "test_from": null, "lr": {"n": 10604, "pos": 848, "auc": 0.8085, "base": 0.08, "top": 0.3019, "top_n": 1060, "lo": 0.7829, "hi": 0.8399}, "gbm": {"n": 10604, "pos": 848, "auc": 0.8081, "base": 0.08, "top": 0.3217, "top_n": 1060, "lo": 0.785, "hi": 0.8348}, "p_trees_better": 0.415, "diff": -0.0009}, "honest": {"n": 10604, "pos": 848, "auc": 0.8085227668314419, "base": 0.07996982270841192, "top": 0.3018867924528302, "top_n": 1060, "lo": 0.7829092484806074, "hi": 0.839939081588482}, "test_auc": 0.8085227668314419}

_27.7s_

## Weekday hold: old vs new definition

**OLD: Tue–Wed vs Sat–Sun** — games rated: 3,804 · weeks rated per game: 1 / 1 / 3 / 6 / 7 · week-to-week rank correlation: 0.459 (7,577 pairs) · share of one week's spread that is the game itself: 0.689 · noise sd 0.235 · old-rule 'long-term': 628 of 2574 with 2+ weeks (24%)
**NEW: Mon–Wed vs two busiest of Fri–Sun** — games rated: 3,811 · weeks rated per game: 1 / 1 / 3 / 5 / 7 · week-to-week rank correlation: 0.495 (7,696 pairs) · share of one week's spread that is the game itself: 0.769 · noise sd 0.208 · old-rule 'long-term': 683 of 2625 with 2+ weeks (26%)

games the OLD measure flattered most (old ÷ new relative hold):
- شالية الفهد RP — ×2.21 (2 weeks)
- Defend Your Base From Scary Worm — ×2.03 (2 weeks)
- SpongeBob Tower Defense🍍 — ×1.85 (3 weeks)
- 100 Player Floor Is LAVA! 🔥 — ×1.85 (2 weeks)
- Save an Egg — ×1.84 (3 weeks)
- Napoleonic Wars — ×1.72 (4 weeks)
- [🎃] Shoot For Eggs — ×1.68 (2 weeks)
- Malam Bersama Kaka [HOROR] — ×1.49 (4 weeks)
- [TRENDING🎶] Dance Troll Tower 2 — ×1.48 (2 weeks)
- [⚔️] Steal a Nito — ×1.45 (2 weeks)
- [⏳NOW!] Taxi Sim Berlin — ×1.44 (2 weeks)
- Indo Voice — ×1.43 (2 weeks)

after the new rule: hold_meta {"week": "2026-12-09", "weekend": ["2026-12-05", "2026-12-06"], "weekday": ["2026-12-08", "2026-12-09"], "benchmark": 0.635, "roblox": 0.72, "weeks": 8, "reliability": 0.769, "noise_sd": 0.208} · long-term 284 · promising 415
- Pixel Z [GOGETA ULTRA] — 1.878× over 3 weeks (z 5.78) · 5.6K
- [UPD 7​⛩️​​] Noob Incremental — 1.477× over 8 weeks (z 5.52) · 5.5K
- [PAINT MAGIC!] Clover Retribution — 1.508× over 7 weeks (z 5.46) · 2.6K
- Forest Market [You Sell, I Offer] — 1.462× over 8 weeks (z 5.37) · 5.6K
- Teach Your Granny How To Drive! 🎙️ — 1.678× over 4 weeks (z 5.36) · 5.6K
- [UPD 16] Defeat Anime RNG  — 1.491× over 7 weeks (z 5.31) · 6.6K
- [⚔️] 1.8 KIT PVP — 1.658× over 4 weeks (z 5.24) · 8.6K
- Collect All Pets! — 1.447× over 8 weeks (z 5.22) · 3.2K
- Driving Simulator — 1.476× over 7 weeks (z 5.18) · 5.3K
- [🎄UPD] Fish It! 🐟 — 1.434× over 8 weeks (z 5.1) · 88.4K
- Bee Swarm Simulator — 1.434× over 8 weeks (z 5.09) · 67.5K
- [ Content deleted ] — 1.549× over 5 weeks (z 5.0) · 9.6K

_2.1s_

## What changes do (matched comparison)

games watched for publishes: 1625 · publish days seen: 8,378 · publishes after a quiet week: 318
naive measure (day+3 vs the 3 days before), every publish: median -15.9% over 5,628 · by weekday of the publish: Mon -44% (781), Tue -24% (785), Wed +10% (820), Thu +30% (746), Fri -11% (679), Sat -17% (989), Sun -34% (828)
measured now: 458 changes
- icon: 693 events · 615 with complete weeks · 425 with enough twins
- title: 9057 events · 5895 with complete weeks · 5278 with enough twins
- update: 276 events · 235 with complete weeks · 183 with enough twins
• ▫️ **Updates after a quiet week**: typical lift **-2%** (likely -8% to +1%) vs similar games that changed nothing · 28% beat their twins by 10%+, 40% fell 10%+ behind · 183 measured
   ↳ the games themselves went -19% week on week while their twins went -15% — the naive before/after number is mostly that drift
   ↳ biggest: [NOW🌲] Create Slime Mart ! (+263%), Save the Krusty Krab 🍔 (+213%), [🍂] Clean the Moon! (+172%)
• ✅ **Icon changes**: typical lift **+7%** (likely +1% to +10%) vs similar games that changed nothing · 46% beat their twins by 10%+, 36% fell 10%+ behind · 425 measured
   ↳ the games themselves went -21% week on week while their twins went -24% — the naive before/after number is mostly that drift
• ✅ **Title changes**: typical lift **+1%** (likely +0% to +2%) vs similar games that changed nothing · 38% beat their twins by 10%+, 35% fell 10%+ behind · 5278 measured
   ↳ the games themselves went -14% week on week while their twins went -13% — the naive before/after number is mostly that drift
_Lift = the game's week-on-week change divided by the median change of similar-size, similar-trend games that made no such change. Correlation still, but weekdays, natural decay and market swings are removed._

_2.9s_

## Themes

themes: 3,565 · calm candidate days: 62,009 · breakouts: 222 in 218 themes · history starts 2026-08-25
themes that broke out (count · name · most games): 2× grow (22); 2× baby (15); 2× Word Puzzle & Guessing Games (61); 2× Height & Scale Transformation Mechanics (35); 1× wars (26); 1× walls escape (3); 1× walls (8); 1× voxel (13); 1× verity (32); 1× untitled (18); 1× tree (10); 1× town (14); 1× together (17); 1× throw food (8); 1× throw (27); 1× thai (14); 1× tesla (4); 1× survival (43); 1× studio (11); 1× striker (4); 1× steal eggs (9); 1× steal egg (19); 1× spider (19); 1× smash (9); 1× showdown (12)

model status: {"examples": 12857, "positives": 255, "trained": true, "day": "2026-12-13", "themes": 2153, "base_rate": 0.01983355370615229, "champion": "simple", "wf": {"folds": 0, "horizon": 21, "test_from": null}}
- simple model, test with a 0-day purge: {"n": 10030, "pos": 174, "auc": 0.767, "base": 0.017, "top": 0.074, "top_n": 1003, "lo": 0.72, "hi": 0.807} (folds 3)
- simple model, test with a 21-day purge: {} (folds 0)

top themes it would show today:
- winter — model 0.489 · 3 signals · 4 games, 2 hits, 1 young hits, 0 new
- Backrooms & Liminal Spaces — model 0.233 · 2 signals · 7 games, 2 hits, 1 young hits, 0 new
- snow — model 0.155 · 2 signals · 2 games, 1 hits, 1 young hits, 0 new
- monkey — model 0.15 · 1 signals · 6 games, 2 hits, 1 young hits, 0 new
- pets — model 0.146 · 1 signals · 9 games, 2 hits, 1 young hits, 0 new
- Infinite & Procedural Experiences — model 0.139 · 0 signals · 9 games, 2 hits, 1 young hits, 0 new
- kill — model 0.135 · 0 signals · 8 games, 1 hits, 1 young hits, 0 new
- card — model 0.127 · 2 signals · 9 games, 2 hits, 1 young hits, 0 new
- race — model 0.118 · 1 signals · 8 games, 2 hits, 0 young hits, 0 new
- Modded OP Progression — model 0.118 · 1 signals · 4 games, 1 hits, 0 young hits, 0 new
- Fast Reflex Gun Games — model 0.117 · 1 signals · 6 games, 2 hits, 0 young hits, 0 new
- zero — model 0.117 · 3 signals · 6 games, 2 hits, 0 young hits, 0 new

🌱 **Theme model** (a small theme "breaks out" when, after 21+ calm days, 3+ of its games under 45 days old pass 2.0K players within 21 days; established themes with more than 2 hits aren't candidates)
• Trained on 12,857 calm theme-days from 2,153 themes; 255 (2.0%) were followed by a breakout.
• Honest test: not possible yet — it needs enough history to train only on outcomes that were already known (21-day outcomes).
• Biggest drivers: number of games (+), players across the theme (+), theme growth over 7 days (+), new games this week vs last week (−), Roblox YouTube mentions rising (−)

🔬 **Which indicators actually work** (0 theme breakouts tracked so far)
• No finished firings yet: 🧬 copy burst, 🐣 tiny-game burst, 🏢 3+ studios at once, ✏️ games renaming to it, 📈 theme doubled in a week, 📊 in the algorithm charts, 📺 Roblox YouTube buzz, 🎮 rising on Steam, 📚 Wikipedia spike, 🔥 YouTube trending, 🟣 Twitch top games, 🗓️ in season, 🔮 upcoming release/event, 🎬 YouTube Shorts buzz

_6.3s_

## Algorithm mirror

**chart**: 3,761 game-days over 28 days (2026-11-08 → 2026-12-05) · 207 positive (5.5%) · games: 2,191
**growth**: 4,640 game-days over 28 days (2026-11-08 → 2026-12-05) · 530 positive (11.4%) · games: 2,553

chart: coverage {"playtime": 0.032, "returning": 0.0, "first_step": 0.02, "sessions": 0.032, "hold": 0.661, "session_len": 0.91, "like_ratio": 0.928, "fav_conv": 0.836, "rev_per_player": 0.83, "size": 1.0, "momentum": 1.0, "age": 1.0, "has_badges": 1.0}
chart: stability {"playtime": {"w": 0.054, "lo": -0.04, "hi": 0.226, "sign": 0.8}, "first_step": {"w": 0.074, "lo": -0.021, "hi": 0.216, "sign": 0.883}, "sessions": {"w": 0.042, "lo": -0.118, "hi": 0.136, "sign": 0.617}, "hold": {"w": 0.011, "lo": -0.107, "hi": 0.153, "sign": 0.55}, "session_len": {"w": 0.279, "lo": 0.156, "hi": 0.422, "sign": 1.0}, "like_ratio": {"w": 0.004, "lo": -0.117, "hi": 0.173, "sign": 0.533}, "fav_conv": {"w": -0.358, "lo": -0.525, "hi": -0.218, "sign": 1.0}, "rev_per_player": {"w": -0.061, "lo": -0.235, "hi": 0.103, "sign": 0.767}, "size": {"w": 0.43, "lo": 0.277, "hi": 0.564, "sign": 1.0}, "momentum": {"w": 0.379, "lo": 0.296, "hi": 0.553, "sign": 1.0}, "age": {"w": -0.446, "lo": -0.6, "hi": -0.276, "sign": 1.0}, "has_badges": {"w": -0.008, "lo": -0.168, "hi": 0.101, "sign": 0.733}}
chart: wf {"folds": 4, "horizon": 8, "test_from": null, "lr": {"n": 1949, "pos": 119, "auc": 0.7386, "base": 0.0611, "top": 0.2113, "top_n": 194, "lo": 0.6924, "hi": 0.7818}, "gbm": {"n": 1949, "pos": 119, "auc": 0.8543, "base": 0.0611, "top": 0.2784, "top_n": 194, "lo": 0.8246, "hi": 0.8859}, "p_trees_better": 1.0, "diff": 0.1185}

growth: coverage {"playtime": 0.073, "returning": 0.0, "first_step": 0.035, "sessions": 0.072, "hold": 0.659, "session_len": 0.922, "like_ratio": 0.941, "fav_conv": 0.832, "rev_per_player": 0.825, "size": 1.0, "momentum": 1.0, "age": 1.0, "has_badges": 1.0}
growth: stability {"playtime": {"w": 0.134, "lo": -0.075, "hi": 0.235, "sign": 0.65}, "first_step": {"w": -0.118, "lo": -0.207, "hi": 0.059, "sign": 0.783}, "sessions": {"w": -0.109, "lo": -0.175, "hi": -0.004, "sign": 0.967}, "hold": {"w": -0.032, "lo": -0.113, "hi": 0.027, "sign": 0.833}, "session_len": {"w": 0.044, "lo": -0.056, "hi": 0.163, "sign": 0.783}, "like_ratio": {"w": -0.035, "lo": -0.125, "hi": 0.063, "sign": 0.767}, "fav_conv": {"w": -0.194, "lo": -0.294, "hi": -0.062, "sign": 1.0}, "rev_per_player": {"w": -0.462, "lo": -0.562, "hi": -0.351, "sign": 1.0}, "size": {"w": -0.496, "lo": -0.632, "hi": -0.432, "sign": 1.0}, "momentum": {"w": 1.109, "lo": 1.013, "hi": 1.204, "sign": 1.0}, "age": {"w": -0.595, "lo": -0.691, "hi": -0.493, "sign": 1.0}, "has_badges": {"w": -0.001, "lo": -0.148, "hi": 0.131, "sign": 0.533}}
growth: wf {"folds": 4, "horizon": 8, "test_from": null, "lr": {"n": 2498, "pos": 304, "auc": 0.8856, "base": 0.1217, "top": 0.6225, "top_n": 249, "lo": 0.8628, "hi": 0.9079}, "gbm": {"n": 2498, "pos": 304, "auc": 0.9058, "base": 0.1217, "top": 0.6787, "top_n": 249, "lo": 0.8902, "hi": 0.9221}, "p_trees_better": 0.99, "diff": 0.0199}
- chart, 0-day purge: simple 0.733 · trees 0.835 · n 3052 · folds 4
- chart, 8-day purge: simple 0.739 · trees 0.854 · n 1949 · folds 4
- growth, 0-day purge: simple 0.892 · trees 0.902 · n 3822 · folds 4
- growth, 8-day purge: simple 0.886 · trees 0.906 · n 2498 · folds 4

🧠 **Algorithm mirror: what Roblox is rewarding right now**
_Learned from which games Roblox promoted (chart entries, 50%+ growth) in the following week, after allowing for size, momentum and age. Only signals that keep their direction when the model is refitted on resampled games are listed as findings._
🟥🟥🟥🟥 favourite rate (-0.28)
▫️ Unclear this week (direction flips when resampled, or measured for too few games): session length, playtime per player per day, weekday hold vs a typical game, like ratio, new players reaching the next badge, sessions per player per day, revenue per player
• Model for *enters a Roblox chart within 7 days* (3,761 game-days): Honest test: accuracy **0.85** (likely between 0.82 and 0.89) · 0.5 = coin flip · top 10% picks came true **28%** of the time vs 6% for all · 1,949 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Using **boosted trees**: 0.85 vs 0.74 for the simple model (trees better in 100% of resamples)
• Model for *players up 50%+ within 7 days* (4,640 game-days): Honest test: accuracy **0.91** (likely between 0.89 and 0.92) · 0.5 = coin flip · top 10% picks came true **68%** of the time vs 12% for all · 2,498 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Using **boosted trees**: 0.91 vs 0.89 for the simple model (trees better in 99% of resamples)
🧪 Live check, enters a Roblox chart within 7 days: predictions the bot actually made scored 0.74; their top 10% were promoted 23% of the time vs 7% overall (49,333 predictions).
🧪 Live check, players up 50%+ within 7 days: predictions the bot actually made scored 0.86; their top 10% were promoted 48% of the time vs 9% overall (58,090 predictions).
_Correlation from public data, not Roblox's actual model. The live check is the number to trust: it scores predictions made before the outcome existed._

_15.3s_

## Explosion model

examples: 1025 · exploded: 31 · first noticed on a backfilled day (before the bot watched): 592 (20 exploded) vs live: 433 (11 exploded)
first-noticed dates: 2026-08-08 → 2026-11-21 · by month: {"2026-08": [34, 1], "2026-09": [109, 6], "2026-10": [440, 13], "2026-11": [442, 11]}
log10(peak after ÷ players the day after noticing): 0.0141 / 0.129 / 0.356 / 0.709 / 1.03
status: {"examples": 1025, "positives": 31, "trained": true, "day": "2026-12-13", "live_examples": 608, "live_positives": 14, "champion": "simple", "wf": {"folds": 4, "horizon": 21, "test_from": "2026-10-22", "lr": {"n": 608, "pos": 14, "auc": 0.7392, "base": 0.023, "top": 0.0667, "top_n": 60, "lo": 0.6315, "hi": 0.8466}, "gbm": {"n": 608, "pos": 14, "auc": 0.6962, "base": 0.023, "top": 0.0667, "top_n": 60, "lo": 0.5922, "hi": 0.8269}, "p_trees_better": 0.3, "diff": -0.0314}, "honest": {"n": 608, "pos": 14, "auc": 0.7391774891774892, "base": 0.023026315789473683, "top": 0.06666666666666667, "top_n": 60, "lo": 0.6315456081081081, "hi": 0.8466101694915255}, "test_auc": 0.7391774891774892, "test_n": 608, "test_pos": 14, "test_top10_hit": 0.06666666666666667, "base_rate": 0.023026315789473683, "stable": ["players_d1", "growth_d1", "visits_d1", "late_climb", "age", "weekend", "crowd", "mech_hits"]}

🧠 **Explosion model** (explode = 25.0K+ players within 21 days of first reaching 600)
• Trained on 1025 young games, 31 of which exploded (3%). Only 608 of them (14 explosions) were first noticed while the bot was watching — the rest come from downloaded history, which only contains games that survived, so the test below uses the watched ones only.
• Honest test: accuracy **0.74** (likely between 0.63 and 0.85) · 0.5 = coin flip · top 10% picks came true **7%** of the time vs 2% for all · 608 predictions, each made by a model trained only on outcomes already known at the time
• ⚙️ Simple model kept: 0.74 vs 0.70 for boosted trees (trees better in 30% of resamples; they need 90%+ and a 0.01+ lead)
• Drivers that hold up when resampled: same-mechanic games that exploded in the month before (+), players the day after (+), copies in the same mechanic in the 2 weeks before (−), growth from day 0 to day 1 (+), game age when noticed (−), still climbing late on day 1 (+)

🎯 **Scorecard: how often signals were followed by an explosion**
• 🆕 crossed 2K: **78/1101** (7%) · 601 still in their 21-day window (32 already exploded)
• 🚀 surge: **78/685** (11%) · 419 still in their 21-day window (33 already exploded)
• abroad: **70/681** (10%) · 413 still in their 21-day window (25 already exploded)
• model < 50%: **7/460** (2%) · 320 still in their 21-day window (5 already exploded)
• 🧬 copy wave: **40/454** (9%) · 372 still in their 21-day window (27 already exploded)
• 💥 breakout: **62/247** (25%) · 81 still in their 21-day window (19 already exploded)
• 👀 early warning: **10/159** (6%) · 45 still in their 21-day window (1 already exploded)
• chart: **58/114** (51%) · 66 still in their 21-day window (33 already exploded)
• longterm: **6/74** (8%) · 39 still in their 21-day window (2 already exploded)
• studio: **2/48** (4%) · 33 still in their 21-day window (3 already exploded)
• 🔥 heat: **11/33** (33%) · 14 still in their 21-day window (2 already exploded)
• 🎯 prediction: **1/9** (11%) · 3 still in their 21-day window
• update: **5/8** (62%) · 1 still in their 21-day window (1 already exploded)
• model ≥ 50%: **2/8** (25%) · 4 still in their 21-day window
_Only signals whose 21 days are up are scored, so early wins don't flatter the rate._

_5.7s_

## Stickiness and lasting features

games scored: 2083 · weights {"hold_rel": 0.4954, "playtime": 0.1898, "session_min": 0.0633, "level_kept": 0.2515, "fav_conv": 0.0, "rev_per_ccu": 0.0} · per-signal rank correlation with players kept 4 weeks later: {"hold_rel": 0.321, "playtime": 0.123, "session_min": 0.041, "level_kept": 0.163, "fav_conv": -0.223, "rev_per_ccu": -0.069} · n 4751 · honest cross-check {"rho": 0.325, "n": 4157, "weeks": 3}
description features: 284 long-term vs 1696 others · checked 16
- leaderboards: lift 1.86 (1.26–2.75) · 156 games · reliable: True
- pets / collecting: lift 1.56 (1.16–2.11) · 436 games · reliable: True
- codes: lift 1.29 (0.88–1.88) · 253 games · reliable: False
- PvP: lift 1.43 (0.87–2.34) · 120 games · reliable: False
- trading: lift 1.48 (0.77–2.85) · 62 games · reliable: False
- offline / idle earnings: lift 1.12 (0.65–1.91) · 132 games · reliable: False
- limited events: lift 1.1 (0.65–1.85) · 141 games · reliable: False
- base building / decorating: lift 0.94 (0.64–1.36) · 361 games · reliable: False
- rebirth / prestige: lift 1.16 (0.63–2.13) · 97 games · reliable: False
- group rewards: lift 0.88 (0.58–1.33) · 303 games · reliable: False
- friend bonus: lift 1.12 (0.54–2.31) · 69 games · reliable: False
- roleplay: lift 0.96 (0.53–1.71) · 131 games · reliable: False

_2.8s_

## Money: top earners under 5K players

games with earnings: 2,418 · $/player/month percentiles: 2.02 / 11 / 25.6 / 65.8 · flagged as suspect: 35
- [🐟] Net a Fish! — $294,547/month · 3021 players · $97/player · suspect: True
- [🐜] Ant Evolution — $227,222/month · 4266 players · $53/player · suspect: False
- [🎄] +1 Venom Evolution — $220,551/month · 4438 players · $50/player · suspect: False
- 🔥BATTLES🔥Stop The Tsunami! — $205,756/month · 3575 players · $58/player · suspect: False
- Sweep The Moon 🌕 — $199,777/month · 4837 players · $41/player · suspect: False
- Draw Your Cart! — $185,921/month · 4865 players · $38/player · suspect: False
- [FNAF UPDATE] Be The Biggest Streame — $183,135/month · 2465 players · $74/player · suspect: True
- Evermore High 🦢 — $176,196/month · 4049 players · $44/player · suspect: False

_0.1s_

## Badge streaks

games with badge data: 96 · with a 7-day streak badge: 5
- Illegal Soccer: [7, 0.1379] · base: players who earn "First Tackle"
- Clean The Ballpit! : [5, 0.0142] · base: new players
- Fake Sick!: [10, 0.0455] · base: players who earn "First Day Off"
- [UPD🚁] Lifeguard Sim🌊: [5, 0.0335] · base: players who earn "First rescue"
- [🎄UPD] Chop a Tree and Grow an Egg: [7, 0.0214] · base: players who earn "Timber!"

_0.0s_

## Model check as the bot would now print it

_Model check · 2026-12-13_

**🧠 Algorithm mirror**
🧠 **Algorithm mirror: what Roblox is rewarding right now**
_Learned from which games Roblox promoted (chart entries, 50%+ growth) in the following week, after allowing for size, momentum and age. Only signals that keep their direction when the model is refitted on resampled games are listed as findings._
🟥🟥🟥🟥 favourite rate (-0.28)
▫️ Unclear this week (direction flips when resampled, or measured for too few games): session length, playtime per player per day, weekday hold vs a typical game, like ratio, new players reaching the next badge, sessions per player per day, revenue per player
• Model for *enters a Roblox chart within 7 days* (3,761 game-days): Honest test: accuracy **0.85** (likely between 0.82 and 0.89) · 0.5 = coin flip · top 10% picks came true **28%** of the time vs 6% for all · 1,949 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Using **boosted trees**: 0.85 vs 0.74 for the simple model (trees better in 100% of resamples)
• Model for *players up 50%+ within 7 days* (4,640 game-days): Honest test: accuracy **0.91** (likely between 0.89 and 0.92) · 0.5 = coin flip · top 10% picks came true **68%** of the time vs 12% for all · 2,498 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Using **boosted trees**: 0.91 vs 0.89 for the simple model (trees better in 99% of resamples)
🧪 Live check, enters a Roblox chart within 7 days: predictions the bot actually made scored 0.74; their top 10% were promoted 23% of the time vs 7% overall (49,333 predictions).
🧪 Live check, players up 50%+ within 7 days: predictions the bot actually made scored 0.86; their top 10% were promoted 48% of the time vs 9% overall (58,090 predictions).
_Correlation from public data, not Roblox's actual model. The live check is the number to trust: it scores predictions made before the outcome existed._

**⭐ Trend Score**
🚀 **Trend Score** — chance a young game at least doubles and passes 5,000 players within 2 weeks · now using: **learned**
• Starting formula vs real outcomes: accuracy **0.77** (likely 0.76–0.79) · its top 10% took off 24% of the time vs 7.7% for all · 22,037 snapshots over 35 days
• Learned model — Honest test: accuracy **0.81** (likely between 0.78 and 0.84) · 0.5 = coin flip · top 10% picks came true **30%** of the time vs 8% for all · 10,604 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.81 vs 0.81 for boosted trees (trees better in 42% of resamples; they need 90%+ and a 0.01+ lead)
• Scores as shown at the time: 50+: 23% took off (1047) · 25–49: 24% took off (1366) · 10–24: 15% took off (2934) · under 10: 4% took off (16690)

**💥 Explosion model + alert scorecard**
🧠 **Explosion model** (explode = 25.0K+ players within 21 days of first reaching 600)
• Trained on 1025 young games, 31 of which exploded (3%). Only 608 of them (14 explosions) were first noticed while the bot was watching — the rest come from downloaded history, which only contains games that survived, so the test below uses the watched ones only.
• Honest test: accuracy **0.74** (likely between 0.63 and 0.85) · 0.5 = coin flip · top 10% picks came true **7%** of the time vs 2% for all · 608 predictions, each made by a model trained only on outcomes already known at the time
• ⚙️ Simple model kept: 0.74 vs 0.70 for boosted trees (trees better in 30% of resamples; they need 90%+ and a 0.01+ lead)
• Drivers that hold up when resampled: same-mechanic games that exploded in the month before (+), players the day after (+), copies in the same mechanic in the 2 weeks before (−), growth from day 0 to day 1 (+), game age when noticed (−), still climbing late on day 1 (+)

🎯 **Scorecard: how often signals were followed by an explosion**
• 🆕 crossed 2K: **78/1101** (7%) · 601 still in their 21-day window (32 already exploded)
• 🚀 surge: **78/685** (11%) · 419 still in their 21-day window (33 already exploded)
• abroad: **70/681** (10%) · 413 still in their 21-day window (25 already exploded)
• model < 50%: **7/460** (2%) · 320 still in their 21-day window (5 already exploded)
• 🧬 copy wave: **40/454** (9%) · 372 still in their 21-day window (27 already exploded)
• 💥 breakout: **62/247** (25%) · 81 still in their 21-day window (19 already exploded)
• 👀 early warning: **10/159** (6%) · 45 still in their 21-day window (1 already exploded)
• chart: **58/114** (51%) · 66 still in their 21-day window (33 already exploded)
• longterm: **6/74** (8%) · 39 still in their 21-day window (2 already exploded)
• studio: **2/48** (4%) · 33 still in their 21-day window (3 already exploded)
• 🔥 heat: **11/33** (33%) · 14 still in their 21-day window (2 already exploded)
• 🎯 prediction: **1/9** (11%) · 3 still in their 21-day window
• update: **5/8** (62%) · 1 still in their 21-day window (1 already exploded)
• model ≥ 50%: **2/8** (25%) · 4 still in their 21-day window
_Only signals whose 21 days are up are scored, so early wins don't flatter the rate._

**🌱 Theme model**
🌱 **Theme model** (a small theme "breaks out" when, after 21+ calm days, 3+ of its games under 45 days old pass 2.0K players within 21 days; established themes with more than 2 hits aren't candidates)
• Trained on 12,857 calm theme-days from 2,153 themes; 255 (2.0%) were followed by a breakout.
• Honest test: not possible yet — it needs enough history to train only on outcomes that were already known (21-day outcomes).
• Biggest drivers: number of games (+), players across the theme (+), theme growth over 7 days (+), new games this week vs last week (−), Roblox YouTube mentions rising (−)

🔬 **Which indicators actually work** (0 theme breakouts tracked so far)
• No finished firings yet: 🧬 copy burst, 🐣 tiny-game burst, 🏢 3+ studios at once, ✏️ games renaming to it, 📈 theme doubled in a week, 📊 in the algorithm charts, 📺 Roblox YouTube buzz, 🎮 rising on Steam, 📚 Wikipedia spike, 🔥 YouTube trending, 🟣 Twitch top games, 🗓️ in season, 🔮 upcoming release/event, 🎬 YouTube Shorts buzz

**📈 Forecasts**
📈 Peak forecasts (made on day 5): typically off by **151%**; 45% within 2× of the real peak (403 games — only rises the bot watched from their start are checked)
   ↳ not proven enough to quote numbers (needs 30+ games with 60% within 2×): the bot says "big rise ahead / more growth / near its peak" instead
🧭 Breakout-start signal: followed by 2× players within 2 weeks **9%** of the time vs 14% for any young game (145 firings) · **alerts paused** until it beats that by 1.3× over 20+ firings
⏳ A typical hit keeps half its peak players for **7 days** (2432 games that peaked while the bot was watching; 1904 have dropped below half so far)
By weekday hold in the weeks BEFORE the peak: average weekday hold **11d** (343) · holds weekday players well **9d** (430) · holds them poorly **4d** (92)
By mechanic: Battles / army **8d** (94) · Sports **8d** (57) · Fashion / makeup **8d** (13) · Roleplay / life **7d** (98)
By genre: Social **28d** (36) · Action **9d** (198) · Obby & Platformer **9d** (156) · RPG **9d** (71)

**📏 Stickiness weights**
weekday hold 50% · players kept vs best week 25% · playtime per player 19% · session length 6% — learned from 4,751 game-weeks

📥 Past histories downloaded: **6,032** games (6,538 tried)

_7.3s_