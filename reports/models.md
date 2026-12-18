# Model check

_Model check · 2026-12-18_

**🧠 Algorithm mirror**
🧠 **Algorithm mirror: what Roblox is rewarding right now**
_Learned from which games Roblox promoted (chart entries, 50%+ growth) in the following week, after allowing for size, momentum and age. Only signals that keep their direction when the model is refitted on resampled games are listed as findings._
🟥🟥🟥🟥 favourite rate (-0.26)
▫️ Unclear this week (direction flips when resampled, or measured for too few games): weekday hold vs a typical game, session length, playtime per player per day, like ratio, sessions per player per day, new players reaching the next badge, revenue per player
• Model for *enters a Roblox chart within 7 days* (3,564 game-days): Honest test: accuracy **0.75** (likely between 0.72 and 0.79) · 0.5 = coin flip · top 10% picks came true **20%** of the time vs 7% for all · 1,848 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Using **boosted trees**: 0.75 vs 0.70 for the simple model (trees better in 99% of resamples)
• Model for *players up 50%+ within 7 days* (4,296 game-days): Honest test: accuracy **0.90** (likely between 0.87 and 0.91) · 0.5 = coin flip · top 10% picks came true **68%** of the time vs 12% for all · 2,255 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Using **boosted trees**: 0.90 vs 0.88 for the simple model (trees better in 99% of resamples)
🧪 Live check, enters a Roblox chart within 7 days: predictions the bot actually made scored 0.74; their top 10% were promoted 24% of the time vs 7% overall (49,183 predictions).
🧪 Live check, players up 50%+ within 7 days: predictions the bot actually made scored 0.85; their top 10% were promoted 49% of the time vs 9% overall (57,836 predictions).
_Correlation from public data, not Roblox's actual model. The live check is the number to trust: it scores predictions made before the outcome existed._

**⭐ Trend Score**
🚀 **Trend Score** — chance a young game at least doubles and passes 5,000 players within 2 weeks · now using: **learned**
• Starting formula vs real outcomes: accuracy **0.74** (likely 0.73–0.76) · its top 10% took off 24% of the time vs 8.1% for all · 25,754 snapshots over 39 days
• Learned model — Honest test: accuracy **0.79** (likely between 0.77 and 0.81) · 0.5 = coin flip · top 10% picks came true **32%** of the time vs 9% for all · 13,810 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Using **boosted trees**: 0.79 vs 0.77 for the simple model (trees better in 94% of resamples)
• Calibration check on 1,200 newer predictions (correction: S-curve): said 31% → 40% took off (139) · said 16% → 19% took off (281) · said 5% → 13% took off (780)
• Scores as shown at the time (last 60 days, all scoring methods): 50+: 23% took off (1064) · 25–49: 25% took off (1530) · 10–24: 17% took off (3369) · under 10: 5% took off (19791)
• Scores made by the current method (since 2026-12-17) are checked once they're 14 days old

**💥 Explosion model + alert scorecard**
🧠 **Explosion model** (explode = 25.0K+ players within 21 days of first reaching 600)
• Trained on 1104 young games, 32 of which exploded (3%). Only 687 of them (15 explosions) were first noticed while the bot was watching — the rest come from downloaded history, which only contains games that survived, so the test below uses the watched ones only.
• Honest test: accuracy **0.74** (likely between 0.63 and 0.84) · 0.5 = coin flip · top 10% picks came true **6%** of the time vs 2% for all · 687 predictions, each made by a model trained only on outcomes already known at the time
• ⚙️ Simple model kept: 0.74 vs 0.72 for boosted trees (trees better in 42% of resamples; they need 90%+ and a 0.01+ lead)
• Drivers that hold up when resampled: same-mechanic games that exploded in the month before (+), players the day after (+), growth from day 0 to day 1 (+), copies in the same mechanic in the 2 weeks before (−), game age when noticed (−), noticed on a weekend (+)

🎯 **Scorecard: how often signals were followed by an explosion**
• 🆕 crossed 2K: **91/1217** (7%) · 698 still in their 21-day window (31 already exploded)
• abroad: **81/786** (10%) · 445 still in their 21-day window (23 already exploded)
• 🚀 surge: **90/754** (12%) · 497 still in their 21-day window (33 already exploded)
• model < 50%: **11/534** (2%) · 449 still in their 21-day window (6 already exploded)
• 🧬 copy wave: **47/532** (9%) · 451 still in their 21-day window (25 already exploded)
• 💥 breakout: **67/265** (25%) · 116 still in their 21-day window (20 already exploded)
• 👀 early warning: **11/169** (7%) · 63 still in their 21-day window
• chart: **69/132** (52%) · 71 still in their 21-day window (31 already exploded)
• longterm: **7/88** (8%) · 32 still in their 21-day window (2 already exploded)
• studio: **5/56** (9%) · 44 still in their 21-day window (3 already exploded)
• 🔥 heat: **12/37** (32%) · 19 still in their 21-day window (2 already exploded)
• 🎯 prediction: **1/9** (11%) · 5 still in their 21-day window
• update: **5/8** (62%) · 1 still in their 21-day window (1 already exploded)
• model ≥ 50%: **2/8** (25%) · 6 still in their 21-day window
_Only signals whose 21 days are up are scored, so early wins don't flatter the rate._

**🧮 Combined alert chance**
🧮 **Combined alert chance** — one chance per game of reaching 25,000+ players within 21 days, learned from which alerts fired for it together
• Learned from 5,463 finished game-days (1,740 games, 501 explosions)
• Honest test: accuracy **0.72** (likely between 0.67 and 0.77) · 0.5 = coin flip · top 10% picks came true **32%** of the time vs 7% for all · 2,045 predictions, each made by a model trained only on outcomes already known at the time
• Old rule (each alert type's rate, assumed independent) on the same predictions: **0.71**; the learned chance is better in 55% of resamples
• **Not used**: the queue keeps the old rule until the learned chance beats it in 90%+ of resamples by 0.01+ and scores 0.60+
• Calibration check on 818 newer predictions (correction: none): said 69% → 68% exploded (19) · said 35% → 50% exploded (24) · said 14% → 14% exploded (145) · said 4% → 3% exploded (630)
• Pairs of alerts seen together (30+ times): chart entry + copy wave **71%** (62) · chart entry + crossed 2K **70%** (53) · chart entry + breakout **62%** (99) · chart entry + abroad **61%** (87) · chart entry + surge **60%** (172) · heat + surge **49%** (55)

**🌱 Theme model**
🌱 **Theme model** (a small theme "breaks out" when, after 21+ calm days, 3+ of its games under 45 days old pass 2.0K players within 21 days; established themes with more than 2 hits aren't candidates)
• Trained on 15,764 calm theme-days from 2,291 themes; 335 (2.1%) were followed by a breakout.
• Honest test: accuracy **0.73** (likely between 0.66 and 0.80) · 0.5 = coin flip · top 10% picks came true **12%** of the time vs 3% for all · 2,000 predictions, each made by a model trained only on outcomes already known at the time
• ⚙️ Simple model kept: 0.73 vs 0.71 for boosted trees (trees better in 18% of resamples; they need 90%+ and a 0.01+ lead)
• Biggest drivers: number of games (+), new games this week (+), new games this week vs last week (−), players across the theme (+), theme growth over 7 days (+)

🔬 **Which indicators actually work** (0 theme breakouts tracked so far)
• No finished firings yet: 🧬 copy burst, 🐣 tiny-game burst, 🏢 3+ studios at once, ✏️ games renaming to it, 📈 theme doubled in a week, 📊 in the algorithm charts, 📺 Roblox YouTube buzz, 🎮 rising on Steam, 📚 Wikipedia spike, 🔥 YouTube trending, 🟣 Twitch top games, 🗓️ in season, 🔮 upcoming release/event, 🎬 YouTube Shorts buzz

**📈 Forecasts**
📈 Peak forecasts (made on day 5): typically off by **124%**; 46% within 2× of the real peak (514 games — only rises the bot watched from their start are checked)
   ↳ not proven enough to quote numbers (needs 30+ games with 60% within 2×): the bot says "big rise ahead / more growth / near its peak" instead
🧭 Breakout-start signal: followed by 2× players within 2 weeks **10%** of the time vs 14% for any young game (157 firings) · **alerts paused** until it beats that by 1.3× over 20+ firings
⏳ A typical hit keeps half its peak players for **7 days** (2559 games that peaked while the bot was watching; 2085 have dropped below half so far)
By weekday hold in the weeks BEFORE the peak: average weekday hold **11d** (371) · holds weekday players well **9d** (448) · holds them poorly **4d** (109)
By mechanic: Battles / army **8d** (92) · Vehicles / riding **8d** (87) · Sports **8d** (59) · Roleplay / life **7d** (103)
By genre: Social **28d** (34) · Shopping **9d** (9) · Action **8d** (213) · Obby & Platformer **8d** (160)

**📏 Stickiness weights**
weekday hold 50% · players kept vs best week 23% · playtime per player 21% · session length 6% — learned from 6,448 game-weeks

📥 Past histories downloaded: **6,674** games (7,246 tried)