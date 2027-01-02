# Model check

_Model check · 2027-01-02_

**🧠 Algorithm mirror**
🧠 **Algorithm mirror: what Roblox is rewarding right now**
_Learned from which games Roblox promoted (chart entries, 50%+ growth) in the following week, after allowing for size, momentum and age. Only signals that keep their direction when the model is refitted on resampled games are listed as findings._
• No quality signal is reliably rewarded or penalised in this window.
▫️ Unclear this week (direction flips when resampled, or measured for too few games): playtime per player per day, session length, new players reaching the next badge, weekday hold vs a typical game, like ratio, sessions per player per day, favourite rate, revenue per player
• Model for *enters a Roblox chart within 7 days* (3,821 game-days): Honest test: accuracy **0.75** (likely between 0.71 and 0.80) · 0.5 = coin flip · top 10% picks came true **16%** of the time vs 5% for all · 2,215 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Using **boosted trees**: 0.75 vs 0.70 for the simple model (trees better in 94% of resamples)
• Model for *players up 50%+ within 7 days* (4,677 game-days): Honest test: accuracy **0.82** (likely between 0.79 and 0.84) · 0.5 = coin flip · top 10% picks came true **54%** of the time vs 13% for all · 2,721 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.82 vs 0.82 for boosted trees (trees better in 49% of resamples; they need 90%+ and a 0.01+ lead)
🧪 Live check, enters a Roblox chart within 7 days: predictions the bot actually made scored 0.75; their top 10% were promoted 28% of the time vs 8% overall (47,808 predictions).
🧪 Live check, players up 50%+ within 7 days: predictions the bot actually made scored 0.82; their top 10% were promoted 49% of the time vs 11% overall (56,423 predictions).
_Correlation from public data, not Roblox's actual model. The live check is the number to trust: it scores predictions made before the outcome existed._

**⭐ Trend Score**
🚀 **Trend Score** — chance a young game at least doubles and passes 5,000 players within 2 weeks · now using: **learned**
• Starting formula vs real outcomes: accuracy **0.74** (likely 0.73–0.75) · its top 10% took off 24% of the time vs 8.6% for all · 36,297 snapshots over 54 days
• Learned model — Honest test: accuracy **0.78** (likely between 0.75 and 0.79) · 0.5 = coin flip · top 10% picks came true **32%** of the time vs 9% for all · 24,171 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.78 vs 0.78 for boosted trees (trees better in 58% of resamples; they need 90%+ and a 0.01+ lead)
• Calibration check on 1,200 newer predictions (correction: stepwise): said 32% → 33% took off (187) · said 16% → 13% took off (219) · said 4% → 5% took off (794)
• Scores as shown at the time (last 60 days, all scoring methods): 50+: 24% took off (725) · 25–49: 30% took off (1902) · 10–24: 18% took off (5330) · under 10: 5% took off (23598)
• Since the current method began (2026-12-17): 50+: 25% took off (8) · 25–49: 38% took off (192) · 10–24: 12% took off (779) · under 10: 3% took off (934)

**💥 Explosion model + alert scorecard**
🧠 **Explosion model** (explode = 25.0K+ players within 21 days of first reaching 600)
• Trained on 1452 young games, 42 of which exploded (3%). Only 1035 of them (25 explosions) were first noticed while the bot was watching — the rest come from downloaded history, which only contains games that survived, so the test below uses the watched ones only.
• Honest test: accuracy **0.70** (likely between 0.60 and 0.78) · 0.5 = coin flip · top 10% picks came true **9%** of the time vs 2% for all · 1,035 predictions, each made by a model trained only on outcomes already known at the time
• ⚙️ Simple model kept: 0.70 vs 0.67 for boosted trees (trees better in 28% of resamples; they need 90%+ and a 0.01+ lead)
• Drivers that hold up when resampled: same-mechanic games that exploded in the month before (+), players the day after (+), game age when noticed (−), visits gained on day 1 (−), growth from day 0 to day 1 (+), still climbing late on day 1 (+)

🎯 **Scorecard: how often signals were followed by an explosion**
• 🆕 crossed 2K: **124/1654** (7%) · 1079 still in their 21-day window (58 already exploded)
• 🚀 surge: **124/1073** (12%) · 710 still in their 21-day window (59 already exploded)
• abroad: **106/1069** (10%) · 525 still in their 21-day window (49 already exploded)
• 🧬 copy wave: **74/796** (9%) · 652 still in their 21-day window (35 already exploded)
• model < 50%: **17/768** (2%) · 296 still in their 21-day window (6 already exploded)
• 💥 breakout: **85/324** (26%) · 258 still in their 21-day window (60 already exploded)
• 👀 early warning: **11/200** (6%) · 78 still in their 21-day window (5 already exploded)
• chart: **95/178** (53%) · 69 still in their 21-day window (35 already exploded)
• longterm: **9/113** (8%) · 19 still in their 21-day window (1 already exploded)
• studio: **7/80** (9%) · 80 still in their 21-day window (3 already exploded)
• 🔥 heat: **14/46** (30%) · 24 still in their 21-day window (5 already exploded)
• 🎯 prediction: **1/12** (8%) · 4 still in their 21-day window
• model ≥ 50%: **2/12** (17%) · 5 still in their 21-day window
• update: **6/9** (67%)
_Only signals whose 21 days are up are scored, so early wins don't flatter the rate._

**🧮 Combined alert chance**
🧮 **Combined alert chance** — one chance per game of reaching 25,000+ players within 21 days, learned from which alerts fired for it together
• Learned from 7,915 finished game-days (2,339 games, 727 explosions)
• Honest test: accuracy **0.77** (likely between 0.74 and 0.81) · 0.5 = coin flip · top 10% picks came true **43%** of the time vs 8% for all · 4,497 predictions, each made by a model trained only on outcomes already known at the time
• Old rule (each alert type's rate, assumed independent) on the same predictions: **0.71**; the learned chance is better in 98% of resamples
• **In use**: it ranks the alert queue and each card shows its chance
• Calibration check on 1,799 newer predictions (correction: none): said 68% → 73% exploded (48) · said 34% → 47% exploded (97) · said 15% → 16% exploded (349) · said 4% → 3% exploded (1,305)
• Pairs of alerts seen together (30+ times): chart entry + crossed 2K **73%** (73) · chart entry + copy wave **72%** (109) · chart entry + breakout **64%** (127) · chart entry + surge **61%** (260) · chart entry + abroad **61%** (107) · heat + surge **46%** (70)

**🌱 Theme model**
🌱 **Theme model** (a small theme "breaks out" when, after 21+ calm days, 3+ of its games under 45 days old pass 2.0K players within 21 days; established themes with more than 2 hits aren't candidates)
• Trained on 22,606 calm theme-days from 2,584 themes; 637 (2.8%) were followed by a breakout.
• Honest test: accuracy **0.74** (likely between 0.71 and 0.78) · 0.5 = coin flip · top 10% picks came true **17%** of the time vs 4% for all · 8,842 predictions, each made by a model trained only on outcomes already known at the time
• ⚙️ Simple model kept: 0.74 vs 0.72 for boosted trees (trees better in 2% of resamples; they need 90%+ and a 0.01+ lead)
• Biggest drivers: number of games (+), players across the theme (+), new games this week vs last week (−), new games this week (+), an upcoming release or event (+)

🔬 **Which indicators actually work** (0 theme breakouts tracked so far)
• Too few firings to judge (under 8): 📊 in the algorithm charts (0/1), 📚 Wikipedia spike (0/1)
• No finished firings yet: 🧬 copy burst, 🐣 tiny-game burst, 🏢 3+ studios at once, ✏️ games renaming to it, 📈 theme doubled in a week, 📺 Roblox YouTube buzz, 🎮 rising on Steam, 🔥 YouTube trending, 🟣 Twitch top games, 🗓️ in season, 🔮 upcoming release/event, 🎬 YouTube Shorts buzz

**📈 Forecasts**
📈 Peak forecasts (made on day 5): typically off by **120%**; 45% within 2× of the real peak (669 games — only rises the bot watched from their start are checked)
   ↳ not proven enough to quote numbers (needs 30+ games with 60% within 2×): the bot says "big rise ahead / more growth / near its peak" instead
🧭 Breakout-start signal: followed by 2× players within 2 weeks **11%** of the time vs 17% for any young game (137 firings) · **alerts paused** until it beats that by 1.3× over 20+ firings
⏳ A typical hit keeps half its peak players for **8 days** (3310 games that peaked while the bot was watching; 2380 have dropped below half so far)
By weekday hold in the weeks BEFORE the peak: average weekday hold **12d** (506) · holds weekday players well **9d** (589) · holds them poorly **6d** (169)
By mechanic: Battles / army **8d** (124) · Tycoon / sell stuff **8d** (113) · Vehicles / riding **8d** (103) · RNG / gacha / luck **8d** (82)
By genre: Social **30d** (28) · Shopping **23d** (12) · Entertainment **15d** (17) · Obby & Platformer **10d** (204)

**📏 Stickiness weights**
weekday hold 48% · players kept vs best week 31% · playtime per player 19% · session length 2% — learned from 9,808 game-weeks

📥 Past histories downloaded: **6,818** games (8,502 tried)