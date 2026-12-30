# Model check

_Model check · 2026-12-30_

**🧠 Algorithm mirror**
🧠 **Algorithm mirror: what Roblox is rewarding right now**
_Learned from which games Roblox promoted (chart entries, 50%+ growth) in the following week, after allowing for size, momentum and age. Only signals that keep their direction when the model is refitted on resampled games are listed as findings._
🟥🟥🟥🟥 favourite rate (-0.25)
▫️ Unclear this week (direction flips when resampled, or measured for too few games): session length, playtime per player per day, weekday hold vs a typical game, like ratio, new players reaching the next badge, sessions per player per day, revenue per player
• Model for *enters a Roblox chart within 7 days* (3,716 game-days): Honest test: accuracy **0.78** (likely between 0.75 and 0.83) · 0.5 = coin flip · top 10% picks came true **25%** of the time vs 6% for all · 2,136 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Using **boosted trees**: 0.78 vs 0.66 for the simple model (trees better in 100% of resamples)
• Model for *players up 50%+ within 7 days* (4,489 game-days): Honest test: accuracy **0.84** (likely between 0.81 and 0.86) · 0.5 = coin flip · top 10% picks came true **64%** of the time vs 16% for all · 2,539 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.84 vs 0.84 for boosted trees (trees better in 51% of resamples; they need 90%+ and a 0.01+ lead)
🧪 Live check, enters a Roblox chart within 7 days: predictions the bot actually made scored 0.75; their top 10% were promoted 28% of the time vs 8% overall (47,668 predictions).
🧪 Live check, players up 50%+ within 7 days: predictions the bot actually made scored 0.82; their top 10% were promoted 50% of the time vs 11% overall (56,250 predictions).
_Correlation from public data, not Roblox's actual model. The live check is the number to trust: it scores predictions made before the outcome existed._

**⭐ Trend Score**
🚀 **Trend Score** — chance a young game at least doubles and passes 5,000 players within 2 weeks · now using: **learned**
• Starting formula vs real outcomes: accuracy **0.74** (likely 0.73–0.75) · its top 10% took off 24% of the time vs 8.5% for all · 34,384 snapshots over 51 days
• Learned model — Honest test: accuracy **0.78** (likely between 0.76 and 0.80) · 0.5 = coin flip · top 10% picks came true **32%** of the time vs 9% for all · 22,258 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.78 vs 0.78 for boosted trees (trees better in 65% of resamples; they need 90%+ and a 0.01+ lead)
• Calibration check on 1,200 newer predictions (correction: stepwise): said 37% → 34% took off (175) · said 16% → 14% took off (270) · said 5% → 4% took off (755)
• Scores as shown at the time (last 60 days, all scoring methods): 50+: 23% took off (889) · 25–49: 28% took off (1852) · 10–24: 18% took off (4720) · under 10: 5% took off (23993)
• Scores made by the current method (since 2026-12-17) are checked once they're 14 days old

**💥 Explosion model + alert scorecard**
🧠 **Explosion model** (explode = 25.0K+ players within 21 days of first reaching 600)
• Trained on 1375 young games, 39 of which exploded (3%). Only 958 of them (22 explosions) were first noticed while the bot was watching — the rest come from downloaded history, which only contains games that survived, so the test below uses the watched ones only.
• Honest test: accuracy **0.70** (likely between 0.59 and 0.78) · 0.5 = coin flip · top 10% picks came true **5%** of the time vs 2% for all · 958 predictions, each made by a model trained only on outcomes already known at the time
• ⚙️ Simple model kept: 0.70 vs 0.69 for boosted trees (trees better in 48% of resamples; they need 90%+ and a 0.01+ lead)
• Drivers that hold up when resampled: same-mechanic games that exploded in the month before (+), players the day after (+), growth from day 0 to day 1 (+), still climbing late on day 1 (+), copies in the same mechanic in the 2 weeks before (−), game age when noticed (−)

🎯 **Scorecard: how often signals were followed by an explosion**
• 🆕 crossed 2K: **120/1596** (8%) · 908 still in their 21-day window (47 already exploded)
• 🚀 surge: **121/1036** (12%) · 596 still in their 21-day window (47 already exploded)
• abroad: **100/1014** (10%) · 481 still in their 21-day window (42 already exploded)
• 🧬 copy wave: **70/731** (10%) · 597 still in their 21-day window (26 already exploded)
• model < 50%: **17/731** (2%) · 328 still in their 21-day window (6 already exploded)
• 💥 breakout: **83/318** (26%) · 214 still in their 21-day window (47 already exploded)
• 👀 early warning: **11/194** (6%) · 75 still in their 21-day window (4 already exploded)
• chart: **91/170** (54%) · 71 still in their 21-day window (35 already exploded)
• longterm: **9/98** (9%) · 27 still in their 21-day window (1 already exploded)
• studio: **7/77** (9%) · 71 still in their 21-day window (2 already exploded)
• 🔥 heat: **13/44** (30%) · 21 still in their 21-day window (5 already exploded)
• 🎯 prediction: **1/12** (8%) · 4 still in their 21-day window
• model ≥ 50%: **2/12** (17%) · 5 still in their 21-day window
• update: **6/9** (67%)
_Only signals whose 21 days are up are scored, so early wins don't flatter the rate._

**🧮 Combined alert chance**
🧮 **Combined alert chance** — one chance per game of reaching 25,000+ players within 21 days, learned from which alerts fired for it together
• Learned from 7,416 finished game-days (2,233 games, 676 explosions)
• Honest test: accuracy **0.76** (likely between 0.72 and 0.81) · 0.5 = coin flip · top 10% picks came true **41%** of the time vs 8% for all · 3,998 predictions, each made by a model trained only on outcomes already known at the time
• Old rule (each alert type's rate, assumed independent) on the same predictions: **0.72**; the learned chance is better in 90% of resamples
• **In use**: it ranks the alert queue and each card shows its chance
• Calibration check on 1,600 newer predictions (correction: stepwise): said 54% → 71% exploded (42) · said 36% → 38% exploded (140) · said 16% → 18% exploded (89) · said 5% → 4% exploded (1,329)
• Pairs of alerts seen together (30+ times): chart entry + crossed 2K **71%** (70) · chart entry + copy wave **70%** (97) · chart entry + breakout **63%** (120) · chart entry + surge **61%** (240) · chart entry + abroad **60%** (103) · heat + surge **47%** (66)

**🌱 Theme model**
🌱 **Theme model** (a small theme "breaks out" when, after 21+ calm days, 3+ of its games under 45 days old pass 2.0K players within 21 days; established themes with more than 2 hits aren't candidates)
• Trained on 21,648 calm theme-days from 2,555 themes; 577 (2.7%) were followed by a breakout.
• Honest test: accuracy **0.75** (likely between 0.72 and 0.79) · 0.5 = coin flip · top 10% picks came true **15%** of the time vs 4% for all · 7,884 predictions, each made by a model trained only on outcomes already known at the time
• ⚙️ Simple model kept: 0.75 vs 0.72 for boosted trees (trees better in 2% of resamples; they need 90%+ and a 0.01+ lead)
• Biggest drivers: number of games (+), players across the theme (+), new games this week vs last week (−), new games this week (+), Roblox YouTube mentions (+)

🔬 **Which indicators actually work** (0 theme breakouts tracked so far)
• Too few firings to judge (under 8): 📊 in the algorithm charts (0/1), 📚 Wikipedia spike (0/1)
• No finished firings yet: 🧬 copy burst, 🐣 tiny-game burst, 🏢 3+ studios at once, ✏️ games renaming to it, 📈 theme doubled in a week, 📺 Roblox YouTube buzz, 🎮 rising on Steam, 🔥 YouTube trending, 🟣 Twitch top games, 🗓️ in season, 🔮 upcoming release/event, 🎬 YouTube Shorts buzz

**📈 Forecasts**
📈 Peak forecasts (made on day 5): typically off by **120%**; 45% within 2× of the real peak (669 games — only rises the bot watched from their start are checked)
   ↳ not proven enough to quote numbers (needs 30+ games with 60% within 2×): the bot says "big rise ahead / more growth / near its peak" instead
🧭 Breakout-start signal: followed by 2× players within 2 weeks **11%** of the time vs 17% for any young game (137 firings) · **alerts paused** until it beats that by 1.3× over 20+ firings
⏳ A typical hit keeps half its peak players for **7 days** (3075 games that peaked while the bot was watching; 2354 have dropped below half so far)
By weekday hold in the weeks BEFORE the peak: average weekday hold **11d** (446) · holds weekday players well **9d** (528) · holds them poorly **6d** (163)
By mechanic: Battles / army **8d** (111) · Tycoon / sell stuff **8d** (107) · Vehicles / riding **8d** (100) · RNG / gacha / luck **8d** (79)
By genre: Social **30d** (28) · Entertainment **15d** (16) · Action **9d** (244) · Obby & Platformer **9d** (176)

**📏 Stickiness weights**
weekday hold 53% · players kept vs best week 22% · playtime per player 21% · session length 4% — learned from 8,152 game-weeks

📥 Past histories downloaded: **6,818** games (8,166 tried)