# Diagnostics · 2026-12-17

_generated 2026-12-17T02:01:12Z · models retrained in memory only_

## Tables and coverage

- games: 11,266
- daily: 381,016
- hourly: 1,676,542
- alerts: 12,095
- predictions: 3,562
- backfill: 7,155
- trend_feats: 41,661
- promo_preds: 134,080
- theme_daily: 98,834
- theme_preds: 49,667
- hold_weekly: 21,301
- engage_weekly: 29,450
- fc_preds: 65,281
- cp_fires: 485
- renames: 10,982
- effects: 10,514
- upstream: 228,228
- database file: 287 MB
- daily covers 2026-07-26 → 2026-12-17 (145 days)

game-days per day, last 21 days (live / backfill / other):
- 2026-11-26: 2,882 / 619 / 198 · most readings of one game that day (≈ runs): 296
- 2026-11-27: 2,880 / 586 / 173 · most readings of one game that day (≈ runs): 295
- 2026-11-28: 2,859 / 593 / 184 · most readings of one game that day (≈ runs): 294
- 2026-11-29: 607 / 755 / 531 · most readings of one game that day (≈ runs): 162
- 2026-11-30: 2,962 / 582 / 0 · most readings of one game that day (≈ runs): 290
- 2026-12-01: 550 / 784 / 578 · most readings of one game that day (≈ runs): 185
- 2026-12-02: 2,539 / 609 / 202 · most readings of one game that day (≈ runs): 292
- 2026-12-03: 2,549 / 623 / 212 · most readings of one game that day (≈ runs): 289
- 2026-12-04: 2,905 / 574 / 176 · most readings of one game that day (≈ runs): 286
- 2026-12-05: 3,075 / 573 / 168 · most readings of one game that day (≈ runs): 60
- 2026-12-06: 2,864 / 598 / 184 · most readings of one game that day (≈ runs): 24
- 2026-12-07: 3,004 / 584 / 167 · most readings of one game that day (≈ runs): 24
- 2026-12-08: 2,933 / 563 / 162 · most readings of one game that day (≈ runs): 24
- 2026-12-09: 2,814 / 559 / 171 · most readings of one game that day (≈ runs): 24
- 2026-12-10: 2,528 / 596 / 193 · most readings of one game that day (≈ runs): 24
- 2026-12-11: 2,778 / 572 / 164 · most readings of one game that day (≈ runs): 24
- 2026-12-12: 2,523 / 612 / 175 · most readings of one game that day (≈ runs): 24
- 2026-12-13: 3,205 / 490 / 161 · most readings of one game that day (≈ runs): 40
- 2026-12-14: 2,796 / 453 / 183 · most readings of one game that day (≈ runs): 72
- 2026-12-15: 2,769 / 350 / 193 · most readings of one game that day (≈ runs): 71
- 2026-12-16: 2,672 / 195 / 19 · most readings of one game that day (≈ runs): 72
- 2026-12-17: 2,168 / 15 / 20 · most readings of one game that day (≈ runs): 6
- alerts: 2026-10-22 → 2026-12-17 (56 distinct)
- trend_feats: 2026-10-26 → 2026-12-16 (51 distinct)
- promo_preds: 2026-10-24 → 2026-12-16 (53 distinct)
- theme_daily: 2026-08-25 → 2026-12-15 (113 distinct)
- hold_weekly: 2026-09-02 → 2026-12-09 (15 distinct)
- engage_weekly: 2026-09-02 → 2026-12-09 (15 distinct)

state.json: 5.8 MB · biggest keys:
- games: 2.23 MB
- src: 1.25 MB
- rbx_direct: 1.10 MB
- upstream: 0.26 MB
- alert_queue: 0.23 MB
- icon_changes: 0.19 MB
- ins: 0.19 MB
- icons: 0.17 MB
- hold: 0.17 MB
- stick: 0.10 MB
- alerts: 0.09 MB
- rw_trends: 0.08 MB

_0.2s_

## How often games are really read

readings per game on 2026-12-16 (10th / 25th / median / 75th / 90th percentile), by the game's daily high:
- <500: 5 games · 1 / 72 / 72 / 72 / 72 · 20% have under 3 readings
- 500–2K: 1,400 games · 2 / 6 / 15 / 22 / 56 · 11% have under 3 readings
- 2K–10K: 1,053 games · 20 / 22 / 67 / 72 / 72 · 0% have under 3 readings
- 10K+: 214 games · 72 / 72 / 72 / 72 / 72 · 0% have under 3 readings

hour-adjusted daily average ÷ daily high (games with 8+ readings) — the code assumes 0.75 when a day has under 3 readings:
- <500: median 0.31 (4 games)
- 500–2K: median 0.77 (1010 games)
- 2K–10K: median 0.72 (1047 games)
- 10K+: median 0.75 (214 games)

_0.0s_

## Alerts, updates, breakouts

alerts by kind: total · first day · last day · last 7 days
- abroad: 3305 · 2026-10-26 · 2026-12-17 · 602
- surge: 2882 · 2026-10-23 · 2026-12-17 · 487
- copy: 2369 · 2026-10-23 · 2026-12-17 · 539
- new: 1866 · 2026-10-22 · 2026-12-17 · 254
- early: 601 · 2026-10-22 · 2026-12-17 · 97
- breakout: 366 · 2026-10-23 · 2026-12-16 · 48
- chart: 197 · 2026-10-22 · 2026-12-16 · 22
- update: 145 · 2026-10-22 · 2026-12-13 · 7
- heat: 137 · 2026-10-25 · 2026-12-17 · 30
- longterm: 114 · 2026-10-24 · 2026-12-10 · 15
- studio: 98 · 2026-10-28 · 2026-12-15 · 20
- predict: 15 · 2026-10-30 · 2026-12-15 · 3

update events kept in memory: 400 (cap 400) · with a day-3 result: 397 · dates 2026-12-10 → 2026-12-13
icon/title changes in memory: 2000 · kinds: {"icon": 321, "title": 1679}
breakouts logged: 450 · days from breakout to peak, all: 0 / 0 / 2 / 7 / 10 · only those 14+ days old (349): 0 / 0 / 2 / 7 / 11

_0.0s_

## Plumbing: runs, alert cards, sources, backup

last full run: 2026-12-17T01:41:18.068379+00:00 · RoWatcher requests by day: {"2026-12-14": 950, "2026-12-15": 950, "2026-12-16": 950, "2026-12-17": 80}
alert cards by day: {"2026-12-14": 13, "2026-12-15": 13, "2026-12-16": 13, "2026-12-17": 4} · pings: {"2026-12-14": 6, "2026-12-15": 6, "2026-12-16": 6, "2026-12-17": 2}
alerts waiting for a slot: 257 · strongest: 0.54 🚀 Surging: {brx} [MOD] Find The Lost Pla; 0.38 📈 Entered Roblox's algorithm charts: Sur; 0.38 📈 Entered Roblox's algorithm charts: Rea; 0.38 💥 Breakout: Siren Head: INVASION; 0.36 🌍 Climbing abroad first: Birmingham Vehi
yesterday's alert priorities: 363 alerts · top 12th = 0.36 · 0.0861 / 0.0861 / 0.114 / 0.17 / 0.3

alert type → chance it's followed by an explosion (starting guess → now, matured alerts behind it):
- chart: 0.350 → 0.497 (127 matured)
- heat: 0.250 → 0.309 (35 matured)
- trend: 0.300 → 0.300 (0 matured)
- predict: 0.350 → 0.276 (9 matured)
- breakout: 0.180 → 0.242 (263 matured)
- update: 0.050 → 0.214 (8 matured)
- cp: 0.200 → 0.200 (0 matured)
- theme: 0.200 → 0.200 (0 matured)
- bridge: 0.150 → 0.150 (0 matured)
- future: 0.150 → 0.150 (0 matured)
- studio: 0.200 → 0.120 (55 matured)
- surge: 0.100 → 0.118 (740 matured)
- abroad: 0.090 → 0.103 (762 matured)
- longterm: 0.120 → 0.089 (74 matured)
- copy: 0.080 → 0.086 (507 matured)
- new: 0.055 → 0.074 (1190 matured)
- early: 0.040 → 0.063 (166 matured)

outside sources last worked: {"steam": "2026-12-17T00:01:16.402587+00:00", "wikipedia": "2026-12-16T03:21:27.372530+00:00", "calendar": "2026-12-17T00:01:16.402587+00:00", "yt_trending": "2026-12-17T01:01:20.229499+00:00"}
outside sources failing today: {"wikipedia": ["2026-12-17T01:41:18.068379+00:00", 2]} · Wikipedia days held: ['2026-12-08', '2026-12-09', '2026-12-10', '2026-12-11', '2026-12-12', '2026-12-13', '2026-12-14', '2026-12-15']
backfill by status: {"error:1": 12, "error:2": 13, "error:3": 532, "ok": 3919, "ok-old": 1541, "ok2": 1138}
worldwide trending lists last read: 2026-12-17T01:21:15.186334+00:00 · games in them: 144 · theme words saved for search: ['winter', 'time', 'demon', 'story', 'would', 'big', 'driveway', 'merge', 'rather', 'center', 'mountain', 'race', 'person']
title tags currently treated as Roblox events: {"thanksgiving": "2026-11-24", "plus days": "2026-12-05", "advent": "2026-12-05"}
backup: encrypted backup saved (78.7 MB)

_0.0s_

## Digest and weekly cards, built from today's data (not posted)

daily digest: 5 cards built — 📊 Daily digest · Thu 17 Dec · 🎮 Games to watch · 🌱 Trends · 🔮 Coming up & outside Roblox · 👀 Watchlist

weekly report: 9 cards built — 🗓️ Weekly report · week to Thu 17 Dec · 🧭 Mechanics: biggest moves · 🧠 What Roblox's algorithm is rewarding · 🏛️ Long-term games · ⏱ Engagement (from badges) · 🧩 What lasting games have in common · 📈 Forecasts & how long hits last · 🛠️ Do updates, icons and titles help? · 🔬 Are the predictions working?

**📊 Daily digest · Thu 17 Dec**
🚀 **Biggest riser:** [(💥) Claws in Suits! 🐱](https://rowatcher.com/games/10772115246) — ×38.8 to 20.4K
🔥 **Hottest across platforms:** [Snipe For Animals](https://www.roblox.com/games/134649509355224) — heat 73
⏱ **Most playtime per player:** [Fix the Planet](https://www.roblox.com/games/122657140658813) — 103 min/day
🔮 **Coming up:** Avengers: Doomsday (out 1 day ago) — ✨ not on Roblox yet
📥 **Also flagged** (didn't make the day's 12 alert cards; strongest first): 🚀 Trend Score 51: Siren Head: INVASION; 🚀 Trend Score 42: [Pokemon Brick Bronze] Roria Conquest; 🌍 Climbing abroad first: The Purge; 🚀 Trend Score 40: Snipe For Cars; 🚀 Trend Score 39: One Block Horrors But Gun (+68 more)
🎄 **Christmas season:** 16% of games are running Christmas events — growth, earnings and "trending" numbers are inflated by them; expect a broad dip when it ends

**🎮 Games to watch**
**[(UPD4+TRADING) Anime Pixel Defense](https://www.roblox.com/games/119794779241962)** — 20.4K playing · 33d old · **×4.5** 🔥70
**[Advanced Engine Simulator](https://www.roblox.com/games/122370225980929)** — 10.8K playing · 19d old · **×6.1** 🔥55
**[Build Your Dreams!  🔨](https://www.roblox.com/games/89435993101348)** — 15.2K playing · 25d old · **×3.7** 🔥62 ⏱66m
**[ Chop a Tree and Grow an Egg (🎄)](https://www.roblox.com/games/86473586185495)** — 63.2K playing · 43d old · **×3.2** 🔥64 ⏱85m
**[(❄️) Musket Defender](https://www.roblox.com/games/115914101861407)** — 7.4K playing · 26d old · **×4.4** 🔥57 ⏱89m
**[Five Nights TD Legacy (RELEASE)](https://rowatcher.com/games/10787596341)** — 5.2K playing · 3d old · **×7.7** 🔥45 🆕
**[Snipe For Animals](https://www.roblox.com/games/134649509355224)** — 175.2K playing · 33d old · **×1.3** 🔥73 ⏱78m 📺645.8K
**[(🎄) In This Town (ORIGINAL)](https://www.roblox.com/games/140464664550948)** — 1.6K playing · 30d old · **×1.7** 🔥70 📺6.0M

**🗓️ Weekly report · week to Thu 17 Dec**
🎄 **Christmas season:** 16% of games are running Christmas events — growth, earnings and "trending" numbers are inflated by them; expect a broad dip when it ends
🧭 **Demand:** Anime / fighting style +63% · Care / baby / pets -43% · best opening: **Fashion / makeup**
🏛️ **Most long-term genre:** Social — 64% of its games reliably hold players on weekdays (all genres: 14%)
📏 **Stickiest young game:** [(UPD4+TRADING) Anime Pixel Defense](https://www.roblox.com/games/119794779241962) — 100/100
🧠 **Roblox is reliably rewarding:** session length
⏱ **Most playtime (young):** [(UPD) Dig the Desert!](https://www.roblox.com/games/97355502968762) — 122 min/player/day

**🧭 Mechanics: biggest moves**
🟢 **Fashion / makeup** · 128.3K (+35%) · 1 new
🟡 **Anime / fighting style** · 1.9M (+63%) · 23 new · 1 hit
🟡 **Eat / grow big** · 159.1K (+57%) · 8 new · 1 hit
🔴 **Care / baby / pets** · 687.1K (-43%) · 18 new · 1 hit
🟡 **Obby / parkour** · 151.1K (+28%) · 12 new · 1 hit
🟡 **Vehicles / riding** · 334.2K (+20%) · 13 new · 1 hit
💥 60 breakouts: [Real Plane Damage (CR…](https://www.roblox.com/games/91523653293303), [DONT SLIP](https://www.roblox.com/games/128907779901494), [Ragdoll Prison](https://www.roblox.com/games/92528719214375)

**🧠 What Roblox's algorithm is rewarding**
🟩🟩 session length
🟥🟥🟥🟥🟥 favourite rate
🟥🟥🟥🟥🟥🟥 revenue per player — _fast-growing games are full of new players who haven't paid yet, so this mostly means "is growing", not that Roblox punishes monetisation_
🧪 enters a Roblox chart within 7 days: predictions the bot made scored **0.74** · top 10% came true 24% vs 7.2% overall
🧪 players up 50%+ within 7 days: predictions the bot made scored **0.85** · top 10% came true 48% vs 9.1% overall

**🏛️ Long-term games**
Weekday hold is 77% the game, 23% week-to-week noise — so one good week proves little
**Social** · 64% long-term (23/36, likely 50%–76%) ✅
**Sports & Racing** · 25% long-term (17/69, likely 17%–34%) ✅
**Action** · 16% long-term (31/189, likely 12%–21%)
**Simulation** · 14% long-term (109/757, likely 12%–17%)
**Shooter** · 18% long-term (14/76, likely 12%–27%)
Young games already long-term: [Pixel Z (GOGETA ULTRA)](https://www.roblox.com/games/88379863274840), [(❄️) DONT LET IT HEAR](https://rowatcher.com/games/10773866961), [RUN FROM THE DOGS!!](https://www.roblox.com/games/84658855641517)
Stickiest young games: [(UPD4+TRADING) Anime …](https://www.roblox.com/games/119794779241962) (100), [Dig to Empty the Dese…](https://www.roblox.com/games/82001143003150) (98), [(❄️) Roll a Username](https://www.roblox.com/games/92988546226876) (98)

**⏱ Engagement (from badges)**
Typical game: **48 min** per player per day (256 games measured)
⏱ [(UPD) Dig the Desert!](https://www.roblox.com/games/97355502968762) · **122 min** · 55.1K/day
⏱ [Bat for Pets! ⚾️](https://www.roblox.com/games/109211863101849) · **121 min** · 23.3K/day
⏱ [Warnetopia: Internet Cafe](https://www.roblox.com/games/106267220422944) · **121 min** · 51.9K/day
⏱ [(⭐UPD 6) Anime Nexus RNG : JOJO U…](https://www.roblox.com/games/85829558919037) · **116 min** · 37.0K/day
🔁 Best 7-day streak retention: [Feed a Million People…](https://rowatcher.com/games/10779812821) 18.3%, [Clean The Ballpit! ](https://www.roblox.com/games/126221718321318) 2.7%, [Clean The Bugs 🐜](https://www.roblox.com/games/126810262789538) 1.3%

**🧩 What lasting games have in common**
✅ leaderboards · **1.8×** as likely to be long-term (likely 1.2–2.7×, 157 games)
✅ pets / collecting · **1.6×** as likely to be long-term (likely 1.2–2.2×, 440 games)
🧪 Stickiness score vs players kept 4 weeks later (weights learned on other weeks): **+0.32** (4,158 game-weeks; 0 = no link)

**📈 Forecasts & how long hits last**
📈 Peak forecasts (made on day 5): typically off by **151%**; 45% within 2× of the real peak (403 games — only rises the bot watched from their start are checked)
   ↳ not proven enough to quote numbers (needs 30+ games with 60% within 2×): the bot says "big rise ahead / more growth / near its peak" instead
🧭 Breakout-start signal: followed by 2× players within 2 weeks **9%** of the time vs 14% for any young game (145 firings) · **alerts paused** until it beats that by 1.3× over 20+ firings
⏳ A typical hit keeps half its peak players for **7 days** (2495 games that peaked while the bot was watching; 2049 have dropped below half so far)
By weekday hold in the weeks BEFORE the peak: average weekday hold **11d** (366) · holds weekday players well **8d** (433) · holds them poorly **5d** (105)
By mechanic: Battles / army **8d** (90) · Vehicles / riding **8d** (83) · Sports **8d** (58) · Roleplay / life **7d** (99)
By genre: Social **28d** (34) · Action **9d** (203) · Shopping **9d** (9) · Obby & Platformer **8d** (154)

**🛠️ Do updates, icons and titles help?**
▫️ **Updates after a quiet week**: +0% (likely -5% to +2%) vs similar games that changed nothing · 32% beat them by 10%+ (199 measured)
✅ **Icon changes**: +8% (likely +3% to +11%) vs similar games that changed nothing · 47% beat them by 10%+ (403 measured)
✅ **Title changes**: +1% (likely +0% to +2%) vs similar games that changed nothing · 39% beat them by 10%+ (5574 measured)
🖼️ 9 young games use an icon nearly identical to a hit from another studio (last 30 days)

**🔬 Are the predictions working?**
🚀 **Trend Score** — chance a young game at least doubles and passes 5,000 players within 2 weeks · now using: **learned**
• Starting formula vs real outcomes: accuracy **0.76** (likely 0.75–0.78) · its top 10% took off 24% of the time vs 7.7% for all · 23,847 snapshots over 37 days
• Learned model — Honest test: accuracy **0.80** (likely between 0.77 and 0.82) · 0.5 = coin flip · top 10% picks came true **30%** of the time vs 8% for all · 12,165 predictions, each made by a model trained only on outcomes already known at the time
🎯 Explosion model: **0.74** (0.61–0.85) · top 10% came true 6.2% vs 2.3%
🌱 Theme model: not provable yet (too few finished breakouts among games watched live) — its picks aren't used

_13.4s_

## Trend Score

snapshots old enough to score: 29,668 over 38 days (2026-10-26 → 2026-12-03)

take-off rate by size at the time of the snapshot (took off / snapshots):
| definition | <500 | 500–2K | 2K–10K | 10K+ | all |
|---|---|---|---|---|---|
| old (2× and 1,000, one day) | 591/1590 (37.2%) | 3143/11844 (26.5%) | 1373/9356 (14.7%) | 212/1955 (10.8%) | 5319/24745 (21.5%) |
| 2× and 5,000, one day | 74/1590 (4.7%) | 907/11844 (7.7%) | 1322/9356 (14.1%) | 212/1955 (10.8%) | 2515/24745 (10.2%) |
| NEW (2× and 5,000, two days) | 59/1590 (3.7%) | 746/11844 (6.3%) | 1030/9356 (11.0%) | 147/1955 (7.5%) | 1982/24745 (8.0%) |
| 2× and 2,000, two days | 260/1590 (16.4%) | 2113/11844 (17.8%) | 1076/9356 (11.5%) | 147/1955 (7.5%) | 3596/24745 (14.5%) |

starting formula vs the NEW outcome: {"n": 24745, "pos": 1982, "auc": 0.746, "base": 0.08, "top": 0.239, "top_n": 2474, "lo": 0.731, "hi": 0.762}
scores as shown at the time vs the NEW outcome: AUC 0.759
- shown 50–100: 243/1058 took off (23%)
- shown 25–50: 361/1468 took off (25%)
- shown 10–25: 538/3251 took off (17%)
- shown 0–10: 840/18968 took off (4%)
starting-formula raw scores (10/25/50/75/90th pct): 0.00569 / 0.0105 / 0.0236 / 0.106 / 0.437
calibration of the starting formula: {"n": 24745, "pos": 1982, "days": 38, "cal": {"a": 0.38529466829974607, "b": -1.462808355848619}, "auc": 0.746, "lo": 0.731, "hi": 0.762, "base": 0.08, "top": 0.239}
learned model status: {"day": "2026-12-17", "examples": 24745, "positives": 1982, "days": 38, "trained": true, "champion": "boosted trees", "wf": {"folds": 4, "horizon": 14, "test_from": null, "lr": {"n": 12948, "pos": 1138, "auc": 0.7797, "base": 0.0879, "top": 0.3068, "top_n": 1294, "lo": 0.7546, "hi": 0.8086}, "gbm": {"n": 12948, "pos": 1138, "auc": 0.791, "base": 0.0879, "top": 0.3192, "top_n": 1294, "lo": 0.7705, "hi": 0.815}, "p_trees_better": 0.955, "diff": 0.0109}, "honest": {"n": 12948, "pos": 1138, "auc": 0.7910030521332938, "base": 0.08789002162496139, "top": 0.31916537867078826, "top_n": 1294, "lo": 0.7704629297292391, "hi": 0.8149842826122884}, "test_auc": 0.7910030521332938}

_52.1s_

## Weekday hold: old vs new definition

**OLD: Tue–Wed vs Sat–Sun** — games rated: 3,937 · weeks rated per game: 1 / 1 / 3 / 5 / 7 · week-to-week rank correlation: 0.456 (7,623 pairs) · share of one week's spread that is the game itself: 0.623 · noise sd 0.274 · old-rule 'long-term': 701 of 2712 with 2+ weeks (26%)
**NEW: Mon–Wed vs two busiest of Fri–Sun** — games rated: 3,965 · weeks rated per game: 1 / 1 / 3 / 5 / 7 · week-to-week rank correlation: 0.495 (7,729 pairs) · share of one week's spread that is the game itself: 0.77 · noise sd 0.213 · old-rule 'long-term': 725 of 2728 with 2+ weeks (27%)

games the OLD measure flattered most (old ÷ new relative hold):
- Throw Food For Clowns — ×3.17 (2 weeks)
- شالية الفهد RP — ×2.21 (2 weeks)
- [🎄] FUNNY BEASTS [RAGDOLL] — ×2.12 (2 weeks)
- Defend Your Base From Scary Worm — ×2.03 (2 weeks)
- SpongeBob Tower Defense🍍 — ×1.85 (3 weeks)
- Save an Egg — ×1.85 (3 weeks)
- 100 Player Floor Is LAVA! 🔥 — ×1.84 (2 weeks)
- [UPDATE] Fix a Console — ×1.84 (2 weeks)
- Get Your First Car! 🚗 — ×1.73 (2 weeks)
- Napoleonic Wars — ×1.72 (4 weeks)
- [👑 NEW MODES] Arena of Survival — ×1.67 (2 weeks)
- [BARU] Kampung Nelayan - Horror — ×1.62 (2 weeks)

after the new rule: hold_meta {"week": "2026-12-16", "weekend": ["2026-12-12", "2026-12-13"], "weekday": ["2026-12-15", "2026-12-16"], "benchmark": 0.82, "roblox": 0.755, "weeks": 8, "reliability": 0.769, "noise_sd": 0.213} · long-term 294 · promising 445
- [🎄 CHRISTMAS] Raise a Baby 🍼 Family RP — 2.027× over 3 weeks (z 6.33) · 21.3K
- [TRADING!] Clover Retribution — 1.534× over 7 weeks (z 5.55) · 2.5K
- [EVENT❄️​​] Noob Incremental — 1.449× over 8 weeks (z 5.12) · 5.5K
- [⚔️] 1.8 KIT PVP — 1.659× over 4 weeks (z 5.12) · 8.6K
- TANPANAMA — 1.458× over 7 weeks (z 4.9) · 6.6K
- Driving Simulator — 1.494× over 6 weeks (z 4.86) · 5.3K
- BOOMSTICK Football 🏈 — 1.517× over 5 weeks (z 4.65) · 1.8K
- Forest Market [You Sell, I Offer] — 1.4× over 8 weeks (z 4.65) · 5.6K
- Collect All Pets! — 1.4× over 8 weeks (z 4.64) · 3.1K
- Bee Swarm Simulator — 1.428× over 7 weeks (z 4.62) · 67.5K
- Pixel Z [GOGETA ULTRA] — 1.565× over 4 weeks (z 4.53) · 5.6K
- [🎄] Sleep For UGC — 1.381× over 8 weeks (z 4.46) · 1.5K

_2.6s_

## What changes do (matched comparison)

games watched for publishes: 1659 · publish days seen: 8,656 · publishes after a quiet week: 330
naive measure (day+3 vs the 3 days before), every publish: median -13.2% over 6,155 · by weekday of the publish: Mon -43% (781), Tue -24% (788), Wed +11% (821), Thu +35% (752), Fri -4% (845), Sat -13% (1172), Sun -28% (996)
measured now: 158 changes
- icon: 683 events · 603 with complete weeks · 420 with enough twins
- title: 9687 events · 6311 with complete weeks · 5652 with enough twins
- update: 302 events · 259 with complete weeks · 203 with enough twins
• ▫️ **Updates after a quiet week**: typical lift **-0%** (likely -6% to +2%) vs similar games that changed nothing · 32% beat their twins by 10%+, 38% fell 10%+ behind · 203 measured
   ↳ the games themselves went -17% week on week while their twins went -14% — the naive before/after number is mostly that drift
   ↳ biggest: Speed Draw! (+276%), [NOW🌲] Create Slime Mart ! (+263%), Save the Krusty Krab 🍔 (+213%)
• ✅ **Icon changes**: typical lift **+7%** (likely +2% to +10%) vs similar games that changed nothing · 46% beat their twins by 10%+, 36% fell 10%+ behind · 420 measured
   ↳ the games themselves went -20% week on week while their twins went -22% — the naive before/after number is mostly that drift
• ✅ **Title changes**: typical lift **+1%** (likely +0% to +2%) vs similar games that changed nothing · 38% beat their twins by 10%+, 35% fell 10%+ behind · 5652 measured
   ↳ the games themselves went -14% week on week while their twins went -13% — the naive before/after number is mostly that drift
_Lift = the game's week-on-week change divided by the median change of similar-size, similar-trend games that made no such change. Correlation still, but weekdays, natural decay and market swings are removed._

_3.7s_

## Themes

themes: 3,620 · calm candidate days: 65,802 · breakouts: 248 in 241 themes · history starts 2026-08-25
themes that broke out (count · name · most games): 2× grow (22); 2× football (35); 2× baby (15); 2× Word Puzzle & Guessing Games (61); 2× Trading & Item Economy Systems (29); 2× School & Campus Life Roleplay (55); 2× Height & Scale Transformation Mechanics (35); 1× word (12); 1× wars (26); 1× walls escape (3); 1× walls (8); 1× voxel (13); 1× verity (32); 1× untitled (18); 1× tree (10); 1× train (29); 1× town (14); 1× together (17); 1× throw food (10); 1× throw (35); 1× thai (15); 1× tesla (4); 1× survival (43); 1× studio (11); 1× striker (4)

model status: {"examples": 14765, "positives": 305, "trained": true, "day": "2026-12-17", "themes": 2243, "base_rate": 0.020656959024720624, "champion": "simple", "wf": {"folds": 0, "horizon": 21, "test_from": null}}
- simple model, test with a 0-day purge: {"n": 11938, "pos": 224, "auc": 0.754, "base": 0.019, "top": 0.076, "top_n": 1193, "lo": 0.707, "hi": 0.802} (folds 4)
- simple model, test with a 21-day purge: {} (folds 0)

top themes it would show today:
- winter — model 0.555 · 3 signals · 7 games, 2 hits, 0 young hits, 0 new
- time — model 0.492 · 2 signals · 6 games, 2 hits, 1 young hits, 0 new
- demon — model 0.321 · 5 signals · 7 games, 2 hits, 0 young hits, 0 new
- story — model 0.297 · 5 signals · 3 games, 2 hits, 1 young hits, 0 new
- would — model 0.276 · 2 signals · 18 games, 2 hits, 0 young hits, 0 new
- big — model 0.25 · 2 signals · 5 games, 1 hits, 0 young hits, 0 new
- driveway — model 0.243 · 2 signals · 3 games, 1 hits, 1 young hits, 0 new
- merge — model 0.239 · 1 signals · 8 games, 2 hits, 0 young hits, 0 new
- Would You Rather & Choice Games — model 0.21 · 0 signals · 19 games, 2 hits, 0 young hits, 0 new
- Choice & Consequence Systems — model 0.21 · 0 signals · 19 games, 2 hits, 0 young hits, 0 new
- rather — model 0.196 · 0 signals · 18 games, 2 hits, 0 young hits, 0 new
- center — model 0.181 · 2 signals · 2 games, 0 hits, 0 young hits, 0 new

🌱 **Theme model** (a small theme "breaks out" when, after 21+ calm days, 3+ of its games under 45 days old pass 2.0K players within 21 days; established themes with more than 2 hits aren't candidates)
• Trained on 14,765 calm theme-days from 2,243 themes; 305 (2.1%) were followed by a breakout.
• Honest test: not possible yet — it needs enough history to train only on outcomes that were already known (21-day outcomes).
• Biggest drivers: number of games (+), new games this week (+), players across the theme (+), new games this week vs last week (−), theme growth over 7 days (+)

🔬 **Which indicators actually work** (0 theme breakouts tracked so far)
• No finished firings yet: 🧬 copy burst, 🐣 tiny-game burst, 🏢 3+ studios at once, ✏️ games renaming to it, 📈 theme doubled in a week, 📊 in the algorithm charts, 📺 Roblox YouTube buzz, 🎮 rising on Steam, 📚 Wikipedia spike, 🔥 YouTube trending, 🟣 Twitch top games, 🗓️ in season, 🔮 upcoming release/event, 🎬 YouTube Shorts buzz

_10.0s_

## Algorithm mirror

**chart**: 3,672 game-days over 28 days (2026-11-12 → 2026-12-09) · 208 positive (5.7%) · games: 2,195
**growth**: 4,431 game-days over 28 days (2026-11-12 → 2026-12-09) · 561 positive (12.7%) · games: 2,520

chart: coverage {"playtime": 0.029, "returning": 0.0, "first_step": 0.017, "sessions": 0.028, "hold": 0.602, "session_len": 0.909, "like_ratio": 0.892, "fav_conv": 0.797, "rev_per_player": 0.791, "size": 1.0, "momentum": 1.0, "age": 1.0, "has_badges": 1.0}
chart: stability {"playtime": {"w": 0.061, "lo": -0.049, "hi": 0.274, "sign": 0.867}, "first_step": {"w": 0.057, "lo": -0.016, "hi": 0.216, "sign": 0.867}, "sessions": {"w": 0.113, "lo": 0.022, "hi": 0.263, "sign": 0.983}, "hold": {"w": 0.106, "lo": -0.031, "hi": 0.277, "sign": 0.917}, "session_len": {"w": 0.113, "lo": -0.013, "hi": 0.257, "sign": 0.917}, "like_ratio": {"w": 0.097, "lo": -0.004, "hi": 0.266, "sign": 0.917}, "fav_conv": {"w": -0.487, "lo": -0.639, "hi": -0.309, "sign": 1.0}, "rev_per_player": {"w": -0.192, "lo": -0.339, "hi": -0.056, "sign": 1.0}, "size": {"w": 0.517, "lo": 0.37, "hi": 0.687, "sign": 1.0}, "momentum": {"w": 0.506, "lo": 0.427, "hi": 0.647, "sign": 1.0}, "age": {"w": -0.313, "lo": -0.501, "hi": -0.166, "sign": 1.0}, "has_badges": {"w": 0.016, "lo": -0.078, "hi": 0.11, "sign": 0.517}}
chart: wf {"folds": 4, "horizon": 8, "test_from": null, "lr": {"n": 1915, "pos": 137, "auc": 0.7617, "base": 0.0715, "top": 0.2775, "top_n": 191, "lo": 0.7229, "hi": 0.8008}, "gbm": {"n": 1915, "pos": 137, "auc": 0.7855, "base": 0.0715, "top": 0.2775, "top_n": 191, "lo": 0.7528, "hi": 0.8193}, "p_trees_better": 0.85, "diff": 0.0237}

growth: coverage {"playtime": 0.064, "returning": 0.0, "first_step": 0.032, "sessions": 0.063, "hold": 0.606, "session_len": 0.92, "like_ratio": 0.91, "fav_conv": 0.806, "rev_per_player": 0.799, "size": 1.0, "momentum": 1.0, "age": 1.0, "has_badges": 1.0}
growth: stability {"playtime": {"w": 0.053, "lo": -0.066, "hi": 0.147, "sign": 0.7}, "first_step": {"w": 0.172, "lo": 0.051, "hi": 0.287, "sign": 1.0}, "sessions": {"w": -0.079, "lo": -0.158, "hi": 0.008, "sign": 0.95}, "hold": {"w": -0.054, "lo": -0.117, "hi": 0.041, "sign": 0.817}, "session_len": {"w": 0.018, "lo": -0.071, "hi": 0.165, "sign": 0.633}, "like_ratio": {"w": 0.053, "lo": -0.004, "hi": 0.128, "sign": 0.9}, "fav_conv": {"w": -0.11, "lo": -0.228, "hi": 0.017, "sign": 0.933}, "rev_per_player": {"w": -0.403, "lo": -0.504, "hi": -0.291, "sign": 1.0}, "size": {"w": -0.368, "lo": -0.484, "hi": -0.232, "sign": 1.0}, "momentum": {"w": 1.151, "lo": 1.063, "hi": 1.278, "sign": 1.0}, "age": {"w": -0.514, "lo": -0.615, "hi": -0.429, "sign": 1.0}, "has_badges": {"w": 0.018, "lo": -0.153, "hi": 0.179, "sign": 0.45}}
growth: wf {"folds": 4, "horizon": 8, "test_from": null, "lr": {"n": 2360, "pos": 338, "auc": 0.8702, "base": 0.1432, "top": 0.7203, "top_n": 236, "lo": 0.8472, "hi": 0.8928}, "gbm": {"n": 2360, "pos": 338, "auc": 0.9044, "base": 0.1432, "top": 0.7415, "top_n": 236, "lo": 0.8864, "hi": 0.9219}, "p_trees_better": 1.0, "diff": 0.0346}
- chart, 0-day purge: simple 0.755 · trees 0.819 · n 2979 · folds 4
- chart, 8-day purge: simple 0.762 · trees 0.786 · n 1915 · folds 4
- growth, 0-day purge: simple 0.859 · trees 0.891 · n 3632 · folds 4
- growth, 8-day purge: simple 0.87 · trees 0.904 · n 2360 · folds 4

🧠 **Algorithm mirror: what Roblox is rewarding right now**
_Learned from which games Roblox promoted (chart entries, 50%+ growth) in the following week, after allowing for size, momentum and age. Only signals that keep their direction when the model is refitted on resampled games are listed as findings._
🟩 like ratio (+0.08)
🟥🟥🟥🟥 revenue per player (-0.30) — fast-growing games are full of new players who haven't paid yet, so this mostly means "is growing", not that Roblox punishes monetisation
🟥🟥🟥🟥 favourite rate (-0.30)
▫️ Unclear this week (direction flips when resampled, or measured for too few games): new players reaching the next badge, session length, playtime per player per day, weekday hold vs a typical game, sessions per player per day
• Model for *enters a Roblox chart within 7 days* (3,672 game-days): Honest test: accuracy **0.76** (likely between 0.72 and 0.80) · 0.5 = coin flip · top 10% picks came true **28%** of the time vs 7% for all · 1,915 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.76 vs 0.79 for boosted trees (trees better in 85% of resamples; they need 90%+ and a 0.01+ lead)
• Model for *players up 50%+ within 7 days* (4,431 game-days): Honest test: accuracy **0.90** (likely between 0.89 and 0.92) · 0.5 = coin flip · top 10% picks came true **74%** of the time vs 14% for all · 2,360 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Using **boosted trees**: 0.90 vs 0.87 for the simple model (trees better in 100% of resamples)
🧪 Live check, enters a Roblox chart within 7 days: predictions the bot actually made scored 0.74; their top 10% were promoted 24% of the time vs 7% overall (49,251 predictions).
🧪 Live check, players up 50%+ within 7 days: predictions the bot actually made scored 0.85; their top 10% were promoted 48% of the time vs 9% overall (57,919 predictions).
_Correlation from public data, not Roblox's actual model. The live check is the number to trust: it scores predictions made before the outcome existed._

_22.9s_

## Explosion model

examples: 1097 · exploded: 32 · first noticed on a backfilled day (before the bot watched): 626 (21 exploded) vs live: 471 (11 exploded)
first-noticed dates: 2026-08-08 → 2026-11-25 · by month: {"2026-08": [34, 1], "2026-09": [109, 6], "2026-10": [440, 13], "2026-11": [514, 12]}
log10(peak after ÷ players the day after noticing): 0.00971 / 0.129 / 0.351 / 0.712 / 1.03
status: {"examples": 1097, "positives": 32, "trained": true, "day": "2026-12-17", "live_examples": 680, "live_positives": 15, "champion": "simple", "wf": {"folds": 4, "horizon": 21, "test_from": "2026-10-22", "lr": {"n": 680, "pos": 15, "auc": 0.7397, "base": 0.0221, "top": 0.0588, "top_n": 68, "lo": 0.6306, "hi": 0.8319}, "gbm": {"n": 680, "pos": 15, "auc": 0.7194, "base": 0.0221, "top": 0.0441, "top_n": 68, "lo": 0.6092, "hi": 0.8013}, "p_trees_better": 0.325, "diff": -0.024}, "honest": {"n": 680, "pos": 15, "auc": 0.7397493734335839, "base": 0.022058823529411766, "top": 0.058823529411764705, "top_n": 68, "lo": 0.6305764411027569, "hi": 0.8319065090365538}, "test_auc": 0.7397493734335839, "test_n": 680, "test_pos": 15, "test_top10_hit": 0.058823529411764705, "base_rate": 0.022058823529411766, "stable": ["players_d1", "growth_d1", "visits_d1", "late_climb", "late_missing", "age", "weekend", "cr

🧠 **Explosion model** (explode = 25.0K+ players within 21 days of first reaching 600)
• Trained on 1097 young games, 32 of which exploded (3%). Only 680 of them (15 explosions) were first noticed while the bot was watching — the rest come from downloaded history, which only contains games that survived, so the test below uses the watched ones only.
• Honest test: accuracy **0.74** (likely between 0.63 and 0.83) · 0.5 = coin flip · top 10% picks came true **6%** of the time vs 2% for all · 680 predictions, each made by a model trained only on outcomes already known at the time
• ⚙️ Simple model kept: 0.74 vs 0.72 for boosted trees (trees better in 32% of resamples; they need 90%+ and a 0.01+ lead)
• Drivers that hold up when resampled: same-mechanic games that exploded in the month before (+), players the day after (+), growth from day 0 to day 1 (+), copies in the same mechanic in the 2 weeks before (−), game age when noticed (−), noticed on a weekend (+)

🎯 **Scorecard: how often signals were followed by an explosion**
• 🆕 crossed 2K: **89/1190** (7%) · 672 still in their 21-day window (31 already exploded)
• abroad: **79/762** (10%) · 437 still in their 21-day window (24 already exploded)
• 🚀 surge: **88/740** (12%) · 471 still in their 21-day window (33 already exploded)
• model < 50%: **11/522** (2%) · 413 still in their 21-day window (5 already exploded)
• 🧬 copy wave: **44/507** (9%) · 448 still in their 21-day window (28 already exploded)
• 💥 breakout: **65/263** (25%) · 103 still in their 21-day window (20 already exploded)
• 👀 early warning: **11/166** (7%) · 58 still in their 21-day window
• chart: **66/127** (52%) · 70 still in their 21-day window (33 already exploded)
• longterm: **6/74** (8%) · 39 still in their 21-day window (3 already exploded)
• studio: **5/55** (9%) · 42 still in their 21-day window (3 already exploded)
• 🔥 heat: **12/35** (34%) · 20 still in their 21-day window (2 already exploded)
• 🎯 prediction: **1/9** (11%) · 5 still in their 21-day window
• update: **5/8** (62%) · 1 still in their 21-day window (1 already exploded)
• model ≥ 50%: **2/8** (25%) · 6 still in their 21-day window
_Only signals whose 21 days are up are scored, so early wins don't flatter the rate._

_9.2s_

## Stickiness and lasting features

games scored: 2447 · weights {"hold_rel": 0.4923, "playtime": 0.1929, "session_min": 0.0633, "level_kept": 0.2515, "fav_conv": 0.0, "rev_per_ccu": 0.0} · per-signal rank correlation with players kept 4 weeks later: {"hold_rel": 0.319, "playtime": 0.125, "session_min": 0.041, "level_kept": 0.163, "fav_conv": -0.221, "rev_per_ccu": -0.068} · n 4748 · honest cross-check {"rho": 0.323, "n": 4158, "weeks": 3}
description features: 294 long-term vs 1738 others · checked 16
- pets / collecting: lift 1.53 (1.14–2.06) · 443 games · reliable: True
- trading: lift 1.89 (1.08–3.29) · 64 games · reliable: True
- leaderboards: lift 1.51 (1.0–2.28) · 167 games · reliable: False
- PvP: lift 1.48 (0.92–2.37) · 125 games · reliable: False
- codes: lift 1.25 (0.86–1.82) · 263 games · reliable: False
- base building / decorating: lift 1.03 (0.72–1.48) · 363 games · reliable: False
- friend bonus: lift 1.27 (0.67–2.4) · 77 games · reliable: False
- limited events: lift 0.99 (0.59–1.68) · 153 games · reliable: False
- quests / missions: lift 1.0 (0.58–1.74) · 138 games · reliable: False
- group rewards: lift 0.87 (0.57–1.31) · 305 games · reliable: False
- roleplay: lift 0.99 (0.56–1.74) · 133 games · reliable: False
- co-op / teams: lift 0.83 (0.49–1.42) · 180 games · reliable: False

_4.5s_

## Money: top earners under 5K players

games with earnings: 2,565 · $/player/month percentiles: 1.76 / 9.97 / 24.7 / 61.2 · flagged as suspect: 28
- Break and Steal an Egg — $696,319/month · 3973 players · $175/player · suspect: True
- Throw a Seed — $308,938/month · 3948 players · $78/player · suspect: True
- [🐟] Net a Fish! — $245,091/month · 1941 players · $126/player · suspect: True
- [🔔] GloryBound  — $239,716/month · 2860 players · $84/player · suspect: True
- Shoot Arrows For Animals — $238,454/month · 3176 players · $75/player · suspect: True
- Volley Bomb — $233,972/month · 4812 players · $49/player · suspect: False
- [🐜] Ant Evolution — $202,152/month · 3186 players · $63/player · suspect: True
- 🔥BATTLES🔥Stop The Tsunami! — $197,304/month · 2024 players · $97/player · suspect: True

_0.2s_

## Badge streaks

games with badge data: 256 · with a 7-day streak badge: 13
- Illegal Soccer: [7, 0.1429] · base: players who earn "First Tackle"
- Clean The Ballpit! : [5, 0.0266] · base: new players
- Fake Sick!: [10, 0.0437] · base: players who earn "First Day Off"
- Lifeguard Sim🌊: [5, 0.0454] · base: players who earn "First rescue"
-  Chop a Tree and Grow an Egg [🎄]: [7, 0.0531] · base: players who earn "Timber!"
- [🎄] Skip School!: [7, 0.0] · base: new players
- [❄️] My KPOP Shop!: [7, 0.0318] · base: players who earn "First Sale"
- [X-mas Maps] Fairy Hide & Seek: [7, 0.0006] · base: new players
- Clean The Bugs 🐜: [7, 0.0126] · base: new players
- [🎄XMAS] Gym Monster 💪: [7, 0.0] · base: new players
- [2v2 UPD] Bomb Soccer Goalie!: [7, 0.0] · base: new players
- [🎄] My Lucky Scoop Studio: [7, 0.0081] · base: players who earn "First Parcel"
- Feed a Million People [BETA]: [10, 0.1826] · base: new players

_0.0s_

## Model check as the bot would now print it

_Model check · 2026-12-17_

**🧠 Algorithm mirror**
🧠 **Algorithm mirror: what Roblox is rewarding right now**
_Learned from which games Roblox promoted (chart entries, 50%+ growth) in the following week, after allowing for size, momentum and age. Only signals that keep their direction when the model is refitted on resampled games are listed as findings._
🟩 like ratio (+0.08)
🟥🟥🟥🟥 revenue per player (-0.30) — fast-growing games are full of new players who haven't paid yet, so this mostly means "is growing", not that Roblox punishes monetisation
🟥🟥🟥🟥 favourite rate (-0.30)
▫️ Unclear this week (direction flips when resampled, or measured for too few games): new players reaching the next badge, session length, playtime per player per day, weekday hold vs a typical game, sessions per player per day
• Model for *enters a Roblox chart within 7 days* (3,672 game-days): Honest test: accuracy **0.76** (likely between 0.72 and 0.80) · 0.5 = coin flip · top 10% picks came true **28%** of the time vs 7% for all · 1,915 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.76 vs 0.79 for boosted trees (trees better in 85% of resamples; they need 90%+ and a 0.01+ lead)
• Model for *players up 50%+ within 7 days* (4,431 game-days): Honest test: accuracy **0.90** (likely between 0.89 and 0.92) · 0.5 = coin flip · top 10% picks came true **74%** of the time vs 14% for all · 2,360 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Using **boosted trees**: 0.90 vs 0.87 for the simple model (trees better in 100% of resamples)
🧪 Live check, enters a Roblox chart within 7 days: predictions the bot actually made scored 0.74; their top 10% were promoted 24% of the time vs 7% overall (49,251 predictions).
🧪 Live check, players up 50%+ within 7 days: predictions the bot actually made scored 0.85; their top 10% were promoted 48% of the time vs 9% overall (57,919 predictions).
_Correlation from public data, not Roblox's actual model. The live check is the number to trust: it scores predictions made before the outcome existed._

**⭐ Trend Score**
🚀 **Trend Score** — chance a young game at least doubles and passes 5,000 players within 2 weeks · now using: **learned**
• Starting formula vs real outcomes: accuracy **0.75** (likely 0.73–0.76) · its top 10% took off 24% of the time vs 8.0% for all · 24,745 snapshots over 38 days
• Learned model — Honest test: accuracy **0.79** (likely between 0.77 and 0.81) · 0.5 = coin flip · top 10% picks came true **32%** of the time vs 9% for all · 12,948 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Using **boosted trees**: 0.79 vs 0.78 for the simple model (trees better in 96% of resamples)
• Scores as shown at the time: 50+: 23% took off (1058) · 25–49: 25% took off (1468) · 10–24: 17% took off (3251) · under 10: 4% took off (18968)

**💥 Explosion model + alert scorecard**
🧠 **Explosion model** (explode = 25.0K+ players within 21 days of first reaching 600)
• Trained on 1097 young games, 32 of which exploded (3%). Only 680 of them (15 explosions) were first noticed while the bot was watching — the rest come from downloaded history, which only contains games that survived, so the test below uses the watched ones only.
• Honest test: accuracy **0.74** (likely between 0.63 and 0.83) · 0.5 = coin flip · top 10% picks came true **6%** of the time vs 2% for all · 680 predictions, each made by a model trained only on outcomes already known at the time
• ⚙️ Simple model kept: 0.74 vs 0.72 for boosted trees (trees better in 32% of resamples; they need 90%+ and a 0.01+ lead)
• Drivers that hold up when resampled: same-mechanic games that exploded in the month before (+), players the day after (+), growth from day 0 to day 1 (+), copies in the same mechanic in the 2 weeks before (−), game age when noticed (−), noticed on a weekend (+)

🎯 **Scorecard: how often signals were followed by an explosion**
• 🆕 crossed 2K: **89/1190** (7%) · 672 still in their 21-day window (31 already exploded)
• abroad: **79/762** (10%) · 437 still in their 21-day window (24 already exploded)
• 🚀 surge: **88/740** (12%) · 471 still in their 21-day window (33 already exploded)
• model < 50%: **11/522** (2%) · 413 still in their 21-day window (5 already exploded)
• 🧬 copy wave: **44/507** (9%) · 448 still in their 21-day window (28 already exploded)
• 💥 breakout: **65/263** (25%) · 103 still in their 21-day window (20 already exploded)
• 👀 early warning: **11/166** (7%) · 58 still in their 21-day window
• chart: **66/127** (52%) · 70 still in their 21-day window (33 already exploded)
• longterm: **6/74** (8%) · 39 still in their 21-day window (3 already exploded)
• studio: **5/55** (9%) · 42 still in their 21-day window (3 already exploded)
• 🔥 heat: **12/35** (34%) · 20 still in their 21-day window (2 already exploded)
• 🎯 prediction: **1/9** (11%) · 5 still in their 21-day window
• update: **5/8** (62%) · 1 still in their 21-day window (1 already exploded)
• model ≥ 50%: **2/8** (25%) · 6 still in their 21-day window
_Only signals whose 21 days are up are scored, so early wins don't flatter the rate._

**🌱 Theme model**
🌱 **Theme model** (a small theme "breaks out" when, after 21+ calm days, 3+ of its games under 45 days old pass 2.0K players within 21 days; established themes with more than 2 hits aren't candidates)
• Trained on 14,765 calm theme-days from 2,243 themes; 305 (2.1%) were followed by a breakout.
• Honest test: not possible yet — it needs enough history to train only on outcomes that were already known (21-day outcomes).
• Biggest drivers: number of games (+), new games this week (+), players across the theme (+), new games this week vs last week (−), theme growth over 7 days (+)

🔬 **Which indicators actually work** (0 theme breakouts tracked so far)
• No finished firings yet: 🧬 copy burst, 🐣 tiny-game burst, 🏢 3+ studios at once, ✏️ games renaming to it, 📈 theme doubled in a week, 📊 in the algorithm charts, 📺 Roblox YouTube buzz, 🎮 rising on Steam, 📚 Wikipedia spike, 🔥 YouTube trending, 🟣 Twitch top games, 🗓️ in season, 🔮 upcoming release/event, 🎬 YouTube Shorts buzz

**📈 Forecasts**
📈 Peak forecasts (made on day 5): typically off by **151%**; 45% within 2× of the real peak (403 games — only rises the bot watched from their start are checked)
   ↳ not proven enough to quote numbers (needs 30+ games with 60% within 2×): the bot says "big rise ahead / more growth / near its peak" instead
🧭 Breakout-start signal: followed by 2× players within 2 weeks **9%** of the time vs 14% for any young game (145 firings) · **alerts paused** until it beats that by 1.3× over 20+ firings
⏳ A typical hit keeps half its peak players for **7 days** (2495 games that peaked while the bot was watching; 2049 have dropped below half so far)
By weekday hold in the weeks BEFORE the peak: average weekday hold **11d** (366) · holds weekday players well **8d** (433) · holds them poorly **5d** (105)
By mechanic: Battles / army **8d** (90) · Vehicles / riding **8d** (83) · Sports **8d** (58) · Roleplay / life **7d** (99)
By genre: Social **28d** (34) · Action **9d** (203) · Shopping **9d** (9) · Obby & Platformer **8d** (154)

**📏 Stickiness weights**
weekday hold 49% · players kept vs best week 25% · playtime per player 19% · session length 6% — learned from 4,748 game-weeks

📥 Past histories downloaded: **6,598** games (7,155 tried)

_11.9s_