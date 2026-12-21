# Model check

_Model check · 2026-12-21_

**🧠 Algorithm mirror**
🧠 **Algorithm mirror: what Roblox is rewarding right now**
_Learned from which games Roblox promoted (chart entries, 50%+ growth) in the following week, after allowing for size, momentum and age. Only signals that keep their direction when the model is refitted on resampled games are listed as findings._
🟩 session length (+0.09)
🟥🟥🟥 favourite rate (-0.22)
🟥🟥🟥🟥 revenue per player (-0.35) — fast-growing games are full of new players who haven't paid yet, so this mostly means "is growing", not that Roblox punishes monetisation
▫️ Unclear this week (direction flips when resampled, or measured for too few games): like ratio, playtime per player per day, weekday hold vs a typical game, new players reaching the next badge, sessions per player per day
• Model for *enters a Roblox chart within 7 days* (3,460 game-days): Honest test: accuracy **0.75** (likely between 0.70 and 0.79) · 0.5 = coin flip · top 10% picks came true **22%** of the time vs 6% for all · 1,850 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.75 vs 0.75 for boosted trees (trees better in 52% of resamples; they need 90%+ and a 0.01+ lead)
• Model for *players up 50%+ within 7 days* (4,166 game-days): Honest test: accuracy **0.88** (likely between 0.86 and 0.89) · 0.5 = coin flip · top 10% picks came true **64%** of the time vs 13% for all · 2,227 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.88 vs 0.88 for boosted trees (trees better in 38% of resamples; they need 90%+ and a 0.01+ lead)
🧪 Live check, enters a Roblox chart within 7 days: predictions the bot actually made scored 0.76; their top 10% were promoted 27% of the time vs 7% overall (48,670 predictions).
🧪 Live check, players up 50%+ within 7 days: predictions the bot actually made scored 0.85; their top 10% were promoted 50% of the time vs 10% overall (57,284 predictions).
_Correlation from public data, not Roblox's actual model. The live check is the number to trust: it scores predictions made before the outcome existed._

**⭐ Trend Score**
🚀 **Trend Score** — chance a young game at least doubles and passes 5,000 players within 2 weeks · now using: **learned**
• Starting formula vs real outcomes: accuracy **0.75** (likely 0.73–0.76) · its top 10% took off 23% of the time vs 7.9% for all · 28,390 snapshots over 42 days
• Learned model — Honest test: accuracy **0.78** (likely between 0.75 and 0.80) · 0.5 = coin flip · top 10% picks came true **30%** of the time vs 9% for all · 16,264 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.78 vs 0.78 for boosted trees (trees better in 58% of resamples; they need 90%+ and a 0.01+ lead)
• Calibration check on 1,200 newer predictions (correction: none): said 63% → 26% took off (19) · said 33% → 36% took off (95) · said 16% → 18% took off (180) · said 3% → 4% took off (906)
• Scores as shown at the time (last 60 days, all scoring methods): 50+: 23% took off (1084) · 25–49: 25% took off (1745) · 10–24: 16% took off (3830) · under 10: 4% took off (21731)
• Scores made by the current method (since 2026-12-17) are checked once they're 14 days old

**💥 Explosion model + alert scorecard**
🧠 **Explosion model** (explode = 25.0K+ players within 21 days of first reaching 600)
• Trained on 1158 young games, 34 of which exploded (3%). Only 741 of them (17 explosions) were first noticed while the bot was watching — the rest come from downloaded history, which only contains games that survived, so the test below uses the watched ones only.
• Honest test: accuracy **0.73** (likely between 0.62 and 0.83) · 0.5 = coin flip · top 10% picks came true **8%** of the time vs 2% for all · 741 predictions, each made by a model trained only on outcomes already known at the time
• ⚙️ Simple model kept: 0.73 vs 0.73 for boosted trees (trees better in 47% of resamples; they need 90%+ and a 0.01+ lead)
• Drivers that hold up when resampled: same-mechanic games that exploded in the month before (+), players the day after (+), copies in the same mechanic in the 2 weeks before (−), growth from day 0 to day 1 (+), game age when noticed (−), still climbing late on day 1 (+)

🎯 **Scorecard: how often signals were followed by an explosion**
• 🆕 crossed 2K: **96/1318** (7%) · 752 still in their 21-day window (39 already exploded)
• abroad: **85/840** (10%) · 447 still in their 21-day window (31 already exploded)
• 🚀 surge: **97/834** (12%) · 503 still in their 21-day window (39 already exploded)
• model < 50%: **12/591** (2%) · 453 still in their 21-day window (6 already exploded)
• 🧬 copy wave: **51/576** (9%) · 499 still in their 21-day window (28 already exploded)
• 💥 breakout: **73/286** (26%) · 148 still in their 21-day window (27 already exploded)
• 👀 early warning: **11/173** (6%) · 73 still in their 21-day window (1 already exploded)
• chart: **70/134** (52%) · 78 still in their 21-day window (42 already exploded)
• longterm: **7/88** (8%) · 33 still in their 21-day window (3 already exploded)
• studio: **5/58** (9%) · 50 still in their 21-day window (4 already exploded)
• 🔥 heat: **12/38** (32%) · 19 still in their 21-day window (2 already exploded)
• 🎯 prediction: **1/9** (11%) · 6 still in their 21-day window
• update: **5/8** (62%) · 1 still in their 21-day window (1 already exploded)
• model ≥ 50%: **2/8** (25%) · 7 still in their 21-day window
_Only signals whose 21 days are up are scored, so early wins don't flatter the rate._

**🧮 Combined alert chance**
🧮 **Combined alert chance** — one chance per game of reaching 25,000+ players within 21 days, learned from which alerts fired for it together
• Learned from 6,013 finished game-days (1,854 games, 541 explosions)
• Honest test: accuracy **0.71** (likely between 0.65 and 0.75) · 0.5 = coin flip · top 10% picks came true **31%** of the time vs 7% for all · 2,595 predictions, each made by a model trained only on outcomes already known at the time
• Old rule (each alert type's rate, assumed independent) on the same predictions: **0.72**; the learned chance is better in 33% of resamples
• **Not used**: the queue keeps the old rule until the learned chance beats it in 90%+ of resamples by 0.01+ and scores 0.60+
• Calibration check on 1,038 newer predictions (correction: none): said 65% → 74% exploded (19) · said 35% → 36% exploded (59) · said 15% → 10% exploded (240) · said 4% → 3% exploded (720)
• Pairs of alerts seen together (30+ times): chart entry + crossed 2K **70%** (54) · chart entry + copy wave **70%** (67) · chart entry + abroad **62%** (89) · chart entry + surge **61%** (182) · chart entry + breakout **61%** (102) · heat + surge **47%** (59)

**🌱 Theme model**
🌱 **Theme model** (a small theme "breaks out" when, after 21+ calm days, 3+ of its games under 45 days old pass 2.0K players within 21 days; established themes with more than 2 hits aren't candidates)
• Trained on 16,652 calm theme-days from 2,315 themes; 359 (2.2%) were followed by a breakout.
• Honest test: accuracy **0.74** (likely between 0.66 and 0.82) · 0.5 = coin flip · top 10% picks came true **11%** of the time vs 3% for all · 2,888 predictions, each made by a model trained only on outcomes already known at the time
• ⚙️ Simple model kept: 0.74 vs 0.70 for boosted trees (trees better in 13% of resamples; they need 90%+ and a 0.01+ lead)
• Biggest drivers: number of games (+), new games this week (+), players across the theme (+), new games this week vs last week (−), Roblox YouTube mentions (+)

🔬 **Which indicators actually work** (0 theme breakouts tracked so far)
• Too few firings to judge (under 8): 📊 in the algorithm charts (0/1), 📚 Wikipedia spike (0/1)
• No finished firings yet: 🧬 copy burst, 🐣 tiny-game burst, 🏢 3+ studios at once, ✏️ games renaming to it, 📈 theme doubled in a week, 📺 Roblox YouTube buzz, 🎮 rising on Steam, 🔥 YouTube trending, 🟣 Twitch top games, 🗓️ in season, 🔮 upcoming release/event, 🎬 YouTube Shorts buzz

**📈 Forecasts**
📈 Peak forecasts (made on day 5): typically off by **124%**; 46% within 2× of the real peak (514 games — only rises the bot watched from their start are checked)
   ↳ not proven enough to quote numbers (needs 30+ games with 60% within 2×): the bot says "big rise ahead / more growth / near its peak" instead
🧭 Breakout-start signal: followed by 2× players within 2 weeks **10%** of the time vs 14% for any young game (157 firings) · **alerts paused** until it beats that by 1.3× over 20+ firings
⏳ A typical hit keeps half its peak players for **7 days** (2898 games that peaked while the bot was watching; 2167 have dropped below half so far)
By weekday hold in the weeks BEFORE the peak: average weekday hold **11d** (417) · holds weekday players well **9d** (533) · holds them poorly **6d** (136)
By mechanic: Horror **10d** (41) · Battles / army **9d** (107) · Vehicles / riding **8d** (88) · Sports **8d** (64)
By genre: Social **31d** (40) · Action **9d** (241) · Obby & Platformer **9d** (191) · Roleplay & Avatar Sim **9d** (136)

**📏 Stickiness weights**
weekday hold 51% · players kept vs best week 23% · playtime per player 21% · session length 5% — learned from 6,444 game-weeks

📥 Past histories downloaded: **6,818** games (7,442 tried)