# Model check

_Model check · 2026-12-24_

**🧠 Algorithm mirror**
🧠 **Algorithm mirror: what Roblox is rewarding right now**
_Learned from which games Roblox promoted (chart entries, 50%+ growth) in the following week, after allowing for size, momentum and age. Only signals that keep their direction when the model is refitted on resampled games are listed as findings._
🟩 session length (+0.11)
🟥🟥🟥 favourite rate (-0.27)
🟥🟥🟥🟥 revenue per player (-0.35) — fast-growing games are full of new players who haven't paid yet, so this mostly means "is growing", not that Roblox punishes monetisation
▫️ Unclear this week (direction flips when resampled, or measured for too few games): weekday hold vs a typical game, playtime per player per day, like ratio, sessions per player per day, new players reaching the next badge
• Model for *enters a Roblox chart within 7 days* (3,547 game-days): Honest test: accuracy **0.77** (likely between 0.72 and 0.81) · 0.5 = coin flip · top 10% picks came true **25%** of the time vs 7% for all · 1,990 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Using **boosted trees**: 0.77 vs 0.72 for the simple model (trees better in 95% of resamples)
• Model for *players up 50%+ within 7 days* (4,280 game-days): Honest test: accuracy **0.87** (likely between 0.85 and 0.89) · 0.5 = coin flip · top 10% picks came true **67%** of the time vs 14% for all · 2,369 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.87 vs 0.88 for boosted trees (trees better in 81% of resamples; they need 90%+ and a 0.01+ lead)
🧪 Live check, enters a Roblox chart within 7 days: predictions the bot actually made scored 0.76; their top 10% were promoted 27% of the time vs 7% overall (48,229 predictions).
🧪 Live check, players up 50%+ within 7 days: predictions the bot actually made scored 0.85; their top 10% were promoted 51% of the time vs 10% overall (56,851 predictions).
_Correlation from public data, not Roblox's actual model. The live check is the number to trust: it scores predictions made before the outcome existed._

**⭐ Trend Score**
🚀 **Trend Score** — chance a young game at least doubles and passes 5,000 players within 2 weeks · now using: **learned**
• Starting formula vs real outcomes: accuracy **0.74** (likely 0.73–0.76) · its top 10% took off 24% of the time vs 8.2% for all · 30,436 snapshots over 45 days
• Learned model — Honest test: accuracy **0.78** (likely between 0.76 and 0.80) · 0.5 = coin flip · top 10% picks came true **31%** of the time vs 9% for all · 18,310 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.78 vs 0.78 for boosted trees (trees better in 48% of resamples; they need 90%+ and a 0.01+ lead)
• Calibration check on 1,200 newer predictions (correction: S-curve): said 64% → 44% took off (16) · said 34% → 34% took off (87) · said 16% → 28% took off (170) · said 4% → 8% took off (927)
• Scores as shown at the time (last 60 days, all scoring methods): 50+: 23% took off (1108) · 25–49: 27% took off (1893) · 10–24: 17% took off (4177) · under 10: 4% took off (23258)
• Scores made by the current method (since 2026-12-17) are checked once they're 14 days old

**💥 Explosion model + alert scorecard**
🧠 **Explosion model** (explode = 25.0K+ players within 21 days of first reaching 600)
• Trained on 1212 young games, 36 of which exploded (3%). Only 795 of them (19 explosions) were first noticed while the bot was watching — the rest come from downloaded history, which only contains games that survived, so the test below uses the watched ones only.
• Honest test: accuracy **0.73** (likely between 0.63 and 0.82) · 0.5 = coin flip · top 10% picks came true **6%** of the time vs 2% for all · 795 predictions, each made by a model trained only on outcomes already known at the time
• ⚙️ Simple model kept: 0.73 vs 0.73 for boosted trees (trees better in 46% of resamples; they need 90%+ and a 0.01+ lead)
• Drivers that hold up when resampled: same-mechanic games that exploded in the month before (+), players the day after (+), copies in the same mechanic in the 2 weeks before (−), growth from day 0 to day 1 (+), visits gained on day 1 (−), game age when noticed (−)

🎯 **Scorecard: how often signals were followed by an explosion**
• 🆕 crossed 2K: **103/1369** (8%) · 826 still in their 21-day window (37 already exploded)
• abroad: **89/895** (10%) · 465 still in their 21-day window (32 already exploded)
• 🚀 surge: **103/868** (12%) · 578 still in their 21-day window (39 already exploded)
• 🧬 copy wave: **56/615** (9%) · 544 still in their 21-day window (25 already exploded)
• model < 50%: **12/607** (2%) · 442 still in their 21-day window (7 already exploded)
• 💥 breakout: **73/286** (26%) · 181 still in their 21-day window (32 already exploded)
• 👀 early warning: **11/177** (6%) · 75 still in their 21-day window (3 already exploded)
• chart: **77/147** (52%) · 77 still in their 21-day window (38 already exploded)
• longterm: **7/88** (8%) · 37 still in their 21-day window (3 already exploded)
• studio: **6/63** (10%) · 55 still in their 21-day window (3 already exploded)
• 🔥 heat: **12/38** (32%) · 22 still in their 21-day window (3 already exploded)
• 🎯 prediction: **1/9** (11%) · 7 still in their 21-day window
• model ≥ 50%: **2/9** (22%) · 8 still in their 21-day window
• update: **5/8** (62%) · 1 still in their 21-day window (1 already exploded)
_Only signals whose 21 days are up are scored, so early wins don't flatter the rate._

**🧮 Combined alert chance**
🧮 **Combined alert chance** — one chance per game of reaching 25,000+ players within 21 days, learned from which alerts fired for it together
• Learned from 6,303 finished game-days (1,937 games, 570 explosions)
• Honest test: accuracy **0.73** (likely between 0.68 and 0.77) · 0.5 = coin flip · top 10% picks came true **34%** of the time vs 8% for all · 2,885 predictions, each made by a model trained only on outcomes already known at the time
• Old rule (each alert type's rate, assumed independent) on the same predictions: **0.72**; the learned chance is better in 54% of resamples
• **Not used**: the queue keeps the old rule until the learned chance beats it in 90%+ of resamples by 0.01+ and scores 0.60+
• Calibration check on 1,154 newer predictions (correction: none): said 65% → 73% exploded (26) · said 35% → 39% exploded (71) · said 15% → 10% exploded (274) · said 4% → 3% exploded (783)
• Pairs of alerts seen together (30+ times): chart entry + copy wave **71%** (73) · chart entry + crossed 2K **71%** (59) · chart entry + abroad **62%** (94) · chart entry + breakout **62%** (104) · chart entry + surge **61%** (198) · heat + surge **47%** (60)

**🌱 Theme model**
🌱 **Theme model** (a small theme "breaks out" when, after 21+ calm days, 3+ of its games under 45 days old pass 2.0K players within 21 days; established themes with more than 2 hits aren't candidates)
• Trained on 18,739 calm theme-days from 2,422 themes; 460 (2.5%) were followed by a breakout.
• Honest test: accuracy **0.73** (likely between 0.68 and 0.78) · 0.5 = coin flip · top 10% picks came true **14%** of the time vs 4% for all · 4,975 predictions, each made by a model trained only on outcomes already known at the time
• ⚙️ Simple model kept: 0.73 vs 0.72 for boosted trees (trees better in 23% of resamples; they need 90%+ and a 0.01+ lead)
• Biggest drivers: number of games (+), new games this week vs last week (−), Roblox YouTube mentions (+), players across the theme (+), new games this week (+)

🔬 **Which indicators actually work** (0 theme breakouts tracked so far)
• Too few firings to judge (under 8): 📊 in the algorithm charts (0/1), 📚 Wikipedia spike (0/1)
• No finished firings yet: 🧬 copy burst, 🐣 tiny-game burst, 🏢 3+ studios at once, ✏️ games renaming to it, 📈 theme doubled in a week, 📺 Roblox YouTube buzz, 🎮 rising on Steam, 🔥 YouTube trending, 🟣 Twitch top games, 🗓️ in season, 🔮 upcoming release/event, 🎬 YouTube Shorts buzz

**📈 Forecasts**
📈 Peak forecasts (made on day 5): typically off by **123%**; 44% within 2× of the real peak (578 games — only rises the bot watched from their start are checked)
   ↳ not proven enough to quote numbers (needs 30+ games with 60% within 2×): the bot says "big rise ahead / more growth / near its peak" instead
🧭 Breakout-start signal: followed by 2× players within 2 weeks **9%** of the time vs 16% for any young game (166 firings) · **alerts paused** until it beats that by 1.3× over 20+ firings
⏳ A typical hit keeps half its peak players for **7 days** (2635 games that peaked while the bot was watching; 2125 have dropped below half so far)
By weekday hold in the weeks BEFORE the peak: average weekday hold **10d** (350) · holds weekday players well **9d** (456) · holds them poorly **6d** (122)
By mechanic: Sports **9d** (59) · Battles / army **8d** (94) · Vehicles / riding **8d** (85) · Roleplay / life **7d** (95)
By genre: Social **30d** (26) · Entertainment **15d** (10) · Action **8d** (214) · Obby & Platformer **8d** (157)

**📏 Stickiness weights**
weekday hold 51% · players kept vs best week 23% · playtime per player 21% · session length 5% — learned from 6,444 game-weeks

📥 Past histories downloaded: **6,818** games (7,629 tried)