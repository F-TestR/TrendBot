# Model check

_Model check · 2026-12-29_

**🧠 Algorithm mirror**
🧠 **Algorithm mirror: what Roblox is rewarding right now**
_Learned from which games Roblox promoted (chart entries, 50%+ growth) in the following week, after allowing for size, momentum and age. Only signals that keep their direction when the model is refitted on resampled games are listed as findings._
🟥🟥🟥 favourite rate (-0.30)
🟥🟥🟥🟥 revenue per player (-0.34) — fast-growing games are full of new players who haven't paid yet, so this mostly means "is growing", not that Roblox punishes monetisation
▫️ Unclear this week (direction flips when resampled, or measured for too few games): like ratio, weekday hold vs a typical game, new players reaching the next badge, playtime per player per day, sessions per player per day, session length
• Model for *enters a Roblox chart within 7 days* (3,613 game-days): Honest test: accuracy **0.73** (likely between 0.70 and 0.77) · 0.5 = coin flip · top 10% picks came true **18%** of the time vs 6% for all · 2,117 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Using **boosted trees**: 0.73 vs 0.69 for the simple model (trees better in 95% of resamples)
• Model for *players up 50%+ within 7 days* (4,422 game-days): Honest test: accuracy **0.85** (likely between 0.83 and 0.87) · 0.5 = coin flip · top 10% picks came true **60%** of the time vs 14% for all · 2,560 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.85 vs 0.86 for boosted trees (trees better in 70% of resamples; they need 90%+ and a 0.01+ lead)
🧪 Live check, enters a Roblox chart within 7 days: predictions the bot actually made scored 0.76; their top 10% were promoted 29% of the time vs 8% overall (47,709 predictions).
🧪 Live check, players up 50%+ within 7 days: predictions the bot actually made scored 0.83; their top 10% were promoted 51% of the time vs 11% overall (56,279 predictions).
_Correlation from public data, not Roblox's actual model. The live check is the number to trust: it scores predictions made before the outcome existed._

**⭐ Trend Score**
🚀 **Trend Score** — chance a young game at least doubles and passes 5,000 players within 2 weeks · now using: **learned**
• Starting formula vs real outcomes: accuracy **0.74** (likely 0.73–0.75) · its top 10% took off 24% of the time vs 8.5% for all · 33,729 snapshots over 50 days
• Learned model — Honest test: accuracy **0.78** (likely between 0.75 and 0.80) · 0.5 = coin flip · top 10% picks came true **32%** of the time vs 9% for all · 21,603 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.78 vs 0.78 for boosted trees (trees better in 66% of resamples; they need 90%+ and a 0.01+ lead)
• Calibration check on 1,200 newer predictions (correction: none): said 60% → 17% took off (6) · said 33% → 31% took off (83) · said 16% → 25% took off (175) · said 3% → 5% took off (936)
• Scores as shown at the time (last 60 days, all scoring methods): 50+: 22% took off (965) · 25–49: 28% took off (1863) · 10–24: 18% took off (4583) · under 10: 5% took off (23994)
• Scores made by the current method (since 2026-12-17) are checked once they're 14 days old

**💥 Explosion model + alert scorecard**
🧠 **Explosion model** (explode = 25.0K+ players within 21 days of first reaching 600)
• Trained on 1346 young games, 39 of which exploded (3%). Only 929 of them (22 explosions) were first noticed while the bot was watching — the rest come from downloaded history, which only contains games that survived, so the test below uses the watched ones only.
• Honest test: accuracy **0.69** (likely between 0.58 and 0.79) · 0.5 = coin flip · top 10% picks came true **5%** of the time vs 2% for all · 929 predictions, each made by a model trained only on outcomes already known at the time
• ⚙️ Simple model kept: 0.69 vs 0.68 for boosted trees (trees better in 44% of resamples; they need 90%+ and a 0.01+ lead)
• Drivers that hold up when resampled: same-mechanic games that exploded in the month before (+), players the day after (+), growth from day 0 to day 1 (+), still climbing late on day 1 (+), copies in the same mechanic in the 2 weeks before (−), game age when noticed (−)

🎯 **Scorecard: how often signals were followed by an explosion**
• 🆕 crossed 2K: **119/1570** (8%) · 858 still in their 21-day window (39 already exploded)
• 🚀 surge: **117/1009** (12%) · 572 still in their 21-day window (43 already exploded)
• abroad: **99/987** (10%) · 476 still in their 21-day window (37 already exploded)
• 🧬 copy wave: **69/722** (10%) · 572 still in their 21-day window (24 already exploded)
• model < 50%: **16/718** (2%) · 339 still in their 21-day window (6 already exploded)
• 💥 breakout: **81/314** (26%) · 200 still in their 21-day window (42 already exploded)
• 👀 early warning: **11/190** (6%) · 75 still in their 21-day window (4 already exploded)
• chart: **87/165** (53%) · 73 still in their 21-day window (39 already exploded)
• longterm: **9/98** (9%) · 27 still in their 21-day window (1 already exploded)
• studio: **7/75** (9%) · 63 still in their 21-day window (2 already exploded)
• 🔥 heat: **13/42** (31%) · 21 still in their 21-day window (5 already exploded)
• model ≥ 50%: **2/12** (17%) · 5 still in their 21-day window
• update: **6/9** (67%)
• 🎯 prediction: **1/9** (11%) · 7 still in their 21-day window
_Only signals whose 21 days are up are scored, so early wins don't flatter the rate._

**🧮 Combined alert chance**
🧮 **Combined alert chance** — one chance per game of reaching 25,000+ players within 21 days, learned from which alerts fired for it together
• Learned from 7,256 finished game-days (2,192 games, 664 explosions)
• Honest test: accuracy **0.75** (likely between 0.71 and 0.79) · 0.5 = coin flip · top 10% picks came true **38%** of the time vs 8% for all · 3,838 predictions, each made by a model trained only on outcomes already known at the time
• Old rule (each alert type's rate, assumed independent) on the same predictions: **0.72**; the learned chance is better in 93% of resamples
• **In use**: it ranks the alert queue and each card shows its chance
• Calibration check on 1,536 newer predictions (correction: none): said 65% → 72% exploded (40) · said 34% → 35% exploded (104) · said 15% → 14% exploded (359) · said 4% → 3% exploded (1,033)
• Pairs of alerts seen together (30+ times): chart entry + crossed 2K **72%** (68) · chart entry + copy wave **70%** (92) · chart entry + breakout **63%** (120) · chart entry + surge **60%** (234) · chart entry + abroad **60%** (102) · heat + surge **48%** (65)

**🌱 Theme model**
🌱 **Theme model** (a small theme "breaks out" when, after 21+ calm days, 3+ of its games under 45 days old pass 2.0K players within 21 days; established themes with more than 2 hits aren't candidates)
• Trained on 20,630 calm theme-days from 2,505 themes; 532 (2.6%) were followed by a breakout.
• Honest test: accuracy **0.75** (likely between 0.71 and 0.79) · 0.5 = coin flip · top 10% picks came true **15%** of the time vs 4% for all · 6,866 predictions, each made by a model trained only on outcomes already known at the time
• ⚙️ Simple model kept: 0.75 vs 0.72 for boosted trees (trees better in 2% of resamples; they need 90%+ and a 0.01+ lead)
• Biggest drivers: number of games (+), new games this week vs last week (−), players across the theme (+), new games this week (+), Roblox YouTube mentions (+)

🔬 **Which indicators actually work** (0 theme breakouts tracked so far)
• Too few firings to judge (under 8): 📊 in the algorithm charts (0/1), 📚 Wikipedia spike (0/1)
• No finished firings yet: 🧬 copy burst, 🐣 tiny-game burst, 🏢 3+ studios at once, ✏️ games renaming to it, 📈 theme doubled in a week, 📺 Roblox YouTube buzz, 🎮 rising on Steam, 🔥 YouTube trending, 🟣 Twitch top games, 🗓️ in season, 🔮 upcoming release/event, 🎬 YouTube Shorts buzz

**📈 Forecasts**
📈 Peak forecasts (made on day 5): typically off by **123%**; 44% within 2× of the real peak (578 games — only rises the bot watched from their start are checked)
   ↳ not proven enough to quote numbers (needs 30+ games with 60% within 2×): the bot says "big rise ahead / more growth / near its peak" instead
🧭 Breakout-start signal: followed by 2× players within 2 weeks **9%** of the time vs 16% for any young game (166 firings) · **alerts paused** until it beats that by 1.3× over 20+ firings
⏳ A typical hit keeps half its peak players for **7 days** (3183 games that peaked while the bot was watching; 2357 have dropped below half so far)
By weekday hold in the weeks BEFORE the peak: average weekday hold **11d** (486) · holds weekday players well **9d** (552) · holds them poorly **6d** (166)
By mechanic: Merge / clicker **9d** (28) · Battles / army **8d** (115) · Vehicles / riding **8d** (101) · Sports **8d** (74)
By genre: Social **31d** (30) · Entertainment **15d** (17) · Action **9d** (254) · Obby & Platformer **9d** (198)

**📏 Stickiness weights**
weekday hold 53% · players kept vs best week 22% · playtime per player 21% · session length 4% — learned from 8,152 game-weeks

📥 Past histories downloaded: **6,818** games (8,040 tried)