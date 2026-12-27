# Model check

_Model check · 2026-12-27_

**🧠 Algorithm mirror**
🧠 **Algorithm mirror: what Roblox is rewarding right now**
_Learned from which games Roblox promoted (chart entries, 50%+ growth) in the following week, after allowing for size, momentum and age. Only signals that keep their direction when the model is refitted on resampled games are listed as findings._
🟥🟥🟥🟥 revenue per player (-0.32) — fast-growing games are full of new players who haven't paid yet, so this mostly means "is growing", not that Roblox punishes monetisation
🟥🟥🟥🟥 favourite rate (-0.36)
▫️ Unclear this week (direction flips when resampled, or measured for too few games): new players reaching the next badge, session length, weekday hold vs a typical game, sessions per player per day, like ratio, playtime per player per day
• Model for *enters a Roblox chart within 7 days* (3,611 game-days): Honest test: accuracy **0.73** (likely between 0.69 and 0.77) · 0.5 = coin flip · top 10% picks came true **17%** of the time vs 6% for all · 2,080 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.73 vs 0.74 for boosted trees (trees better in 64% of resamples; they need 90%+ and a 0.01+ lead)
• Model for *players up 50%+ within 7 days* (4,395 game-days): Honest test: accuracy **0.85** (likely between 0.83 and 0.87) · 0.5 = coin flip · top 10% picks came true **65%** of the time vs 15% for all · 2,492 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.85 vs 0.85 for boosted trees (trees better in 42% of resamples; they need 90%+ and a 0.01+ lead)
🧪 Live check, enters a Roblox chart within 7 days: predictions the bot actually made scored 0.77; their top 10% were promoted 28% of the time vs 8% overall (47,799 predictions).
🧪 Live check, players up 50%+ within 7 days: predictions the bot actually made scored 0.84; their top 10% were promoted 51% of the time vs 11% overall (56,387 predictions).
_Correlation from public data, not Roblox's actual model. The live check is the number to trust: it scores predictions made before the outcome existed._

**⭐ Trend Score**
🚀 **Trend Score** — chance a young game at least doubles and passes 5,000 players within 2 weeks · now using: **learned**
• Starting formula vs real outcomes: accuracy **0.74** (likely 0.72–0.75) · its top 10% took off 24% of the time vs 8.5% for all · 32,418 snapshots over 48 days
• Learned model — Honest test: accuracy **0.78** (likely between 0.76 and 0.79) · 0.5 = coin flip · top 10% picks came true **32%** of the time vs 9% for all · 20,292 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.78 vs 0.78 for boosted trees (trees better in 66% of resamples; they need 90%+ and a 0.01+ lead)
• Calibration check on 1,200 newer predictions (correction: stepwise): said 52% → 50% took off (10) · said 36% → 30% took off (185) · said 14% → 9% took off (619) · said 5% → 4% took off (386)
• Scores as shown at the time (last 60 days, all scoring methods): 50+: 23% took off (1084) · 25–49: 28% took off (1936) · 10–24: 18% took off (4452) · under 10: 5% took off (23773)
• Scores made by the current method (since 2026-12-17) are checked once they're 14 days old

**💥 Explosion model + alert scorecard**
🧠 **Explosion model** (explode = 25.0K+ players within 21 days of first reaching 600)
• Trained on 1315 young games, 38 of which exploded (3%). Only 898 of them (21 explosions) were first noticed while the bot was watching — the rest come from downloaded history, which only contains games that survived, so the test below uses the watched ones only.
• Honest test: accuracy **0.69** (likely between 0.58 and 0.77) · 0.5 = coin flip · top 10% picks came true **4%** of the time vs 2% for all · 898 predictions, each made by a model trained only on outcomes already known at the time
• ⚙️ Simple model kept: 0.69 vs 0.69 for boosted trees (trees better in 50% of resamples; they need 90%+ and a 0.01+ lead)
• Drivers that hold up when resampled: same-mechanic games that exploded in the month before (+), players the day after (+), growth from day 0 to day 1 (+), game age when noticed (−), still climbing late on day 1 (+), copies in the same mechanic in the 2 weeks before (−)

🎯 **Scorecard: how often signals were followed by an explosion**
• 🆕 crossed 2K: **113/1521** (7%) · 804 still in their 21-day window (38 already exploded)
• 🚀 surge: **112/970** (12%) · 548 still in their 21-day window (41 already exploded)
• abroad: **96/964** (10%) · 468 still in their 21-day window (34 already exploded)
• 🧬 copy wave: **60/670** (9%) · 569 still in their 21-day window (29 already exploded)
• model < 50%: **14/658** (2%) · 397 still in their 21-day window (8 already exploded)
• 💥 breakout: **80/309** (26%) · 180 still in their 21-day window (35 already exploded)
• 👀 early warning: **11/184** (6%) · 78 still in their 21-day window (4 already exploded)
• chart: **84/161** (52%) · 74 still in their 21-day window (37 already exploded)
• longterm: **9/98** (9%) · 27 still in their 21-day window (1 already exploded)
• studio: **7/71** (10%) · 60 still in their 21-day window (2 already exploded)
• 🔥 heat: **13/40** (32%) · 22 still in their 21-day window (4 already exploded)
• update: **6/9** (67%)
• 🎯 prediction: **1/9** (11%) · 7 still in their 21-day window
• model ≥ 50%: **2/9** (22%) · 8 still in their 21-day window
_Only signals whose 21 days are up are scored, so early wins don't flatter the rate._

**🧮 Combined alert chance**
🧮 **Combined alert chance** — one chance per game of reaching 25,000+ players within 21 days, learned from which alerts fired for it together
• Learned from 6,862 finished game-days (2,116 games, 626 explosions)
• Honest test: accuracy **0.74** (likely between 0.70 and 0.78) · 0.5 = coin flip · top 10% picks came true **37%** of the time vs 8% for all · 3,444 predictions, each made by a model trained only on outcomes already known at the time
• Old rule (each alert type's rate, assumed independent) on the same predictions: **0.71**; the learned chance is better in 80% of resamples
• **Not used**: the queue keeps the old rule until the learned chance beats it in 90%+ of resamples by 0.01+ and scores 0.60+
• Calibration check on 1,378 newer predictions (correction: none): said 64% → 71% exploded (35) · said 34% → 33% exploded (100) · said 16% → 11% exploded (333) · said 4% → 3% exploded (910)
• Pairs of alerts seen together (30+ times): chart entry + crossed 2K **71%** (65) · chart entry + copy wave **70%** (86) · chart entry + breakout **62%** (114) · chart entry + surge **60%** (223) · chart entry + abroad **60%** (99) · heat + surge **48%** (62)

**🌱 Theme model**
🌱 **Theme model** (a small theme "breaks out" when, after 21+ calm days, 3+ of its games under 45 days old pass 2.0K players within 21 days; established themes with more than 2 hits aren't candidates)
• Trained on 19,732 calm theme-days from 2,461 themes; 502 (2.5%) were followed by a breakout.
• Honest test: accuracy **0.75** (likely between 0.71 and 0.80) · 0.5 = coin flip · top 10% picks came true **15%** of the time vs 4% for all · 5,968 predictions, each made by a model trained only on outcomes already known at the time
• ⚙️ Simple model kept: 0.75 vs 0.72 for boosted trees (trees better in 5% of resamples; they need 90%+ and a 0.01+ lead)
• Biggest drivers: number of games (+), new games this week vs last week (−), Roblox YouTube mentions (+), players across the theme (+), new games this week (+)

🔬 **Which indicators actually work** (0 theme breakouts tracked so far)
• Too few firings to judge (under 8): 📊 in the algorithm charts (0/1), 📚 Wikipedia spike (0/1)
• No finished firings yet: 🧬 copy burst, 🐣 tiny-game burst, 🏢 3+ studios at once, ✏️ games renaming to it, 📈 theme doubled in a week, 📺 Roblox YouTube buzz, 🎮 rising on Steam, 🔥 YouTube trending, 🟣 Twitch top games, 🗓️ in season, 🔮 upcoming release/event, 🎬 YouTube Shorts buzz

**📈 Forecasts**
📈 Peak forecasts (made on day 5): typically off by **123%**; 44% within 2× of the real peak (578 games — only rises the bot watched from their start are checked)
   ↳ not proven enough to quote numbers (needs 30+ games with 60% within 2×): the bot says "big rise ahead / more growth / near its peak" instead
🧭 Breakout-start signal: followed by 2× players within 2 weeks **9%** of the time vs 16% for any young game (166 firings) · **alerts paused** until it beats that by 1.3× over 20+ firings
⏳ A typical hit keeps half its peak players for **7 days** (3245 games that peaked while the bot was watching; 2240 have dropped below half so far)
By weekday hold in the weeks BEFORE the peak: average weekday hold **13d** (501) · holds weekday players well **9d** (588) · holds them poorly **7d** (167)
By mechanic: Fashion / makeup **11d** (14) · Sports **10d** (73) · Merge / clicker **9d** (28) · Battles / army **8d** (120)
By genre: Social **31d** (40) · Entertainment **15d** (21) · Obby & Platformer **10d** (196) · Action **9d** (261)

**📏 Stickiness weights**
weekday hold 53% · players kept vs best week 22% · playtime per player 21% · session length 4% — learned from 8,152 game-weeks

📥 Past histories downloaded: **6,818** games (7,864 tried)