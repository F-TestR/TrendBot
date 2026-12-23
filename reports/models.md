# Model check

_Model check · 2026-12-23_

**🧠 Algorithm mirror**
🧠 **Algorithm mirror: what Roblox is rewarding right now**
_Learned from which games Roblox promoted (chart entries, 50%+ growth) in the following week, after allowing for size, momentum and age. Only signals that keep their direction when the model is refitted on resampled games are listed as findings._
🟥🟥🟥 revenue per player (-0.24) — fast-growing games are full of new players who haven't paid yet, so this mostly means "is growing", not that Roblox punishes monetisation
🟥🟥🟥🟥 favourite rate (-0.28)
▫️ Unclear this week (direction flips when resampled, or measured for too few games): like ratio, sessions per player per day, session length, weekday hold vs a typical game, playtime per player per day, new players reaching the next badge
• Model for *enters a Roblox chart within 7 days* (3,505 game-days): Honest test: accuracy **0.75** (likely between 0.71 and 0.80) · 0.5 = coin flip · top 10% picks came true **27%** of the time vs 7% for all · 1,909 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Using **boosted trees**: 0.75 vs 0.71 for the simple model (trees better in 96% of resamples)
• Model for *players up 50%+ within 7 days* (4,219 game-days): Honest test: accuracy **0.89** (likely between 0.87 and 0.90) · 0.5 = coin flip · top 10% picks came true **75%** of the time vs 15% for all · 2,288 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Using **boosted trees**: 0.89 vs 0.88 for the simple model (trees better in 93% of resamples)
🧪 Live check, enters a Roblox chart within 7 days: predictions the bot actually made scored 0.77; their top 10% were promoted 27% of the time vs 7% overall (48,392 predictions).
🧪 Live check, players up 50%+ within 7 days: predictions the bot actually made scored 0.85; their top 10% were promoted 51% of the time vs 10% overall (57,015 predictions).
_Correlation from public data, not Roblox's actual model. The live check is the number to trust: it scores predictions made before the outcome existed._

**⭐ Trend Score**
🚀 **Trend Score** — chance a young game at least doubles and passes 5,000 players within 2 weeks · now using: **learned**
• Starting formula vs real outcomes: accuracy **0.75** (likely 0.73–0.76) · its top 10% took off 24% of the time vs 8.0% for all · 29,767 snapshots over 44 days
• Learned model — Honest test: accuracy **0.78** (likely between 0.76 and 0.80) · 0.5 = coin flip · top 10% picks came true **31%** of the time vs 9% for all · 17,641 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.78 vs 0.78 for boosted trees (trees better in 44% of resamples; they need 90%+ and a 0.01+ lead)
• Calibration check on 1,200 newer predictions (correction: stepwise): said 28% → 44% took off (111) · said 17% → 20% took off (273) · said 3% → 4% took off (816)
• Scores as shown at the time (last 60 days, all scoring methods): 50+: 23% took off (1102) · 25–49: 26% took off (1845) · 10–24: 17% took off (4067) · under 10: 4% took off (22753)
• Scores made by the current method (since 2026-12-17) are checked once they're 14 days old

**💥 Explosion model + alert scorecard**
🧠 **Explosion model** (explode = 25.0K+ players within 21 days of first reaching 600)
• Trained on 1189 young games, 35 of which exploded (3%). Only 772 of them (18 explosions) were first noticed while the bot was watching — the rest come from downloaded history, which only contains games that survived, so the test below uses the watched ones only.
• Honest test: accuracy **0.73** (likely between 0.62 and 0.82) · 0.5 = coin flip · top 10% picks came true **6%** of the time vs 2% for all · 772 predictions, each made by a model trained only on outcomes already known at the time
• ⚙️ Simple model kept: 0.73 vs 0.72 for boosted trees (trees better in 52% of resamples; they need 90%+ and a 0.01+ lead)
• Drivers that hold up when resampled: same-mechanic games that exploded in the month before (+), players the day after (+), copies in the same mechanic in the 2 weeks before (−), growth from day 0 to day 1 (+), game age when noticed (−), still climbing late on day 1 (+)

🎯 **Scorecard: how often signals were followed by an explosion**
• 🆕 crossed 2K: **99/1353** (7%) · 801 still in their 21-day window (38 already exploded)
• abroad: **86/871** (10%) · 470 still in their 21-day window (32 already exploded)
• 🚀 surge: **99/858** (12%) · 557 still in their 21-day window (40 already exploded)
• model < 50%: **12/597** (2%) · 451 still in their 21-day window (6 already exploded)
• 🧬 copy wave: **51/596** (9%) · 539 still in their 21-day window (29 already exploded)
• 💥 breakout: **73/286** (26%) · 163 still in their 21-day window (29 already exploded)
• 👀 early warning: **11/176** (6%) · 74 still in their 21-day window (2 already exploded)
• chart: **76/143** (53%) · 81 still in their 21-day window (37 already exploded)
• longterm: **7/88** (8%) · 33 still in their 21-day window (3 already exploded)
• studio: **5/60** (8%) · 55 still in their 21-day window (4 already exploded)
• 🔥 heat: **12/38** (32%) · 20 still in their 21-day window (3 already exploded)
• 🎯 prediction: **1/9** (11%) · 7 still in their 21-day window
• model ≥ 50%: **2/9** (22%) · 8 still in their 21-day window
• update: **5/8** (62%) · 1 still in their 21-day window (1 already exploded)
_Only signals whose 21 days are up are scored, so early wins don't flatter the rate._

**🧮 Combined alert chance**
🧮 **Combined alert chance** — one chance per game of reaching 25,000+ players within 21 days, learned from which alerts fired for it together
• Learned from 6,176 finished game-days (1,908 games, 555 explosions)
• Honest test: accuracy **0.71** (likely between 0.67 and 0.77) · 0.5 = coin flip · top 10% picks came true **33%** of the time vs 7% for all · 2,758 predictions, each made by a model trained only on outcomes already known at the time
• Old rule (each alert type's rate, assumed independent) on the same predictions: **0.72**; the learned chance is better in 48% of resamples
• **Not used**: the queue keeps the old rule until the learned chance beats it in 90%+ of resamples by 0.01+ and scores 0.60+
• Calibration check on 1,104 newer predictions (correction: none): said 65% → 75% exploded (24) · said 35% → 39% exploded (67) · said 15% → 8% exploded (264) · said 4% → 3% exploded (749)
• Pairs of alerts seen together (30+ times): chart entry + crossed 2K **71%** (58) · chart entry + copy wave **71%** (68) · chart entry + abroad **62%** (92) · chart entry + breakout **62%** (104) · chart entry + surge **61%** (189) · heat + surge **47%** (60)

**🌱 Theme model**
🌱 **Theme model** (a small theme "breaks out" when, after 21+ calm days, 3+ of its games under 45 days old pass 2.0K players within 21 days; established themes with more than 2 hits aren't candidates)
• Trained on 17,711 calm theme-days from 2,353 themes; 401 (2.3%) were followed by a breakout.
• Honest test: accuracy **0.75** (likely between 0.69 and 0.80) · 0.5 = coin flip · top 10% picks came true **13%** of the time vs 3% for all · 3,947 predictions, each made by a model trained only on outcomes already known at the time
• ⚙️ Simple model kept: 0.75 vs 0.73 for boosted trees (trees better in 16% of resamples; they need 90%+ and a 0.01+ lead)
• Biggest drivers: number of games (+), players across the theme (+), new games this week (+), new games this week vs last week (−), Roblox YouTube mentions (+)

🔬 **Which indicators actually work** (0 theme breakouts tracked so far)
• Too few firings to judge (under 8): 📊 in the algorithm charts (0/1), 📚 Wikipedia spike (0/1)
• No finished firings yet: 🧬 copy burst, 🐣 tiny-game burst, 🏢 3+ studios at once, ✏️ games renaming to it, 📈 theme doubled in a week, 📺 Roblox YouTube buzz, 🎮 rising on Steam, 🔥 YouTube trending, 🟣 Twitch top games, 🗓️ in season, 🔮 upcoming release/event, 🎬 YouTube Shorts buzz

**📈 Forecasts**
📈 Peak forecasts (made on day 5): typically off by **124%**; 46% within 2× of the real peak (514 games — only rises the bot watched from their start are checked)
   ↳ not proven enough to quote numbers (needs 30+ games with 60% within 2×): the bot says "big rise ahead / more growth / near its peak" instead
🧭 Breakout-start signal: followed by 2× players within 2 weeks **10%** of the time vs 14% for any young game (157 firings) · **alerts paused** until it beats that by 1.3× over 20+ firings
⏳ A typical hit keeps half its peak players for **7 days** (2665 games that peaked while the bot was watching; 2136 have dropped below half so far)
By weekday hold in the weeks BEFORE the peak: average weekday hold **10d** (356) · holds weekday players well **9d** (457) · holds them poorly **6d** (125)
By mechanic: Battles / army **8d** (96) · Vehicles / riding **8d** (84) · Sports **8d** (58) · Roleplay / life **7d** (100)
By genre: Social **30d** (27) · Action **9d** (219) · Obby & Platformer **8d** (162) · Roleplay & Avatar Sim **8d** (123)

**📏 Stickiness weights**
weekday hold 51% · players kept vs best week 23% · playtime per player 21% · session length 5% — learned from 6,444 game-weeks

📥 Past histories downloaded: **6,818** games (7,570 tried)