# Model check

_Model check · 2026-12-20_

**🧠 Algorithm mirror**
🧠 **Algorithm mirror: what Roblox is rewarding right now**
_Learned from which games Roblox promoted (chart entries, 50%+ growth) in the following week, after allowing for size, momentum and age. Only signals that keep their direction when the model is refitted on resampled games are listed as findings._
🟥🟥🟥🟥 revenue per player (-0.28) — fast-growing games are full of new players who haven't paid yet, so this mostly means "is growing", not that Roblox punishes monetisation
▫️ Unclear this week (direction flips when resampled, or measured for too few games): playtime per player per day, weekday hold vs a typical game, like ratio, session length, new players reaching the next badge, sessions per player per day, favourite rate
• Model for *enters a Roblox chart within 7 days* (3,507 game-days): Honest test: accuracy **0.71** (likely between 0.67 and 0.75) · 0.5 = coin flip · top 10% picks came true **22%** of the time vs 7% for all · 1,862 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.71 vs 0.75 for boosted trees (trees better in 90% of resamples; they need 90%+ and a 0.01+ lead)
• Model for *players up 50%+ within 7 days* (4,302 game-days): Honest test: accuracy **0.88** (likely between 0.86 and 0.90) · 0.5 = coin flip · top 10% picks came true **70%** of the time vs 14% for all · 2,301 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.88 vs 0.88 for boosted trees (trees better in 62% of resamples; they need 90%+ and a 0.01+ lead)
🧪 Live check, enters a Roblox chart within 7 days: predictions the bot actually made scored 0.75; their top 10% were promoted 26% of the time vs 7% overall (48,880 predictions).
🧪 Live check, players up 50%+ within 7 days: predictions the bot actually made scored 0.85; their top 10% were promoted 49% of the time vs 9% overall (57,505 predictions).
_Correlation from public data, not Roblox's actual model. The live check is the number to trust: it scores predictions made before the outcome existed._

**⭐ Trend Score**
🚀 **Trend Score** — chance a young game at least doubles and passes 5,000 players within 2 weeks · now using: **learned**
• Starting formula vs real outcomes: accuracy **0.74** (likely 0.73–0.76) · its top 10% took off 23% of the time vs 7.9% for all · 27,627 snapshots over 41 days
• Learned model — Honest test: accuracy **0.78** (likely between 0.75 and 0.80) · 0.5 = coin flip · top 10% picks came true **31%** of the time vs 9% for all · 15,502 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.78 vs 0.78 for boosted trees (trees better in 61% of resamples; they need 90%+ and a 0.01+ lead)
• Calibration check on 1,200 newer predictions (correction: none): said 65% → 29% took off (14) · said 34% → 31% took off (98) · said 16% → 15% took off (181) · said 3% → 4% took off (907)
• Scores as shown at the time (last 60 days, all scoring methods): 50+: 23% took off (1080) · 25–49: 25% took off (1683) · 10–24: 16% took off (3679) · under 10: 4% took off (21185)
• Scores made by the current method (since 2026-12-17) are checked once they're 14 days old

**💥 Explosion model + alert scorecard**
🧠 **Explosion model** (explode = 25.0K+ players within 21 days of first reaching 600)
• Trained on 1153 young games, 34 of which exploded (3%). Only 736 of them (17 explosions) were first noticed while the bot was watching — the rest come from downloaded history, which only contains games that survived, so the test below uses the watched ones only.
• Honest test: accuracy **0.73** (likely between 0.64 and 0.83) · 0.5 = coin flip · top 10% picks came true **8%** of the time vs 2% for all · 736 predictions, each made by a model trained only on outcomes already known at the time
• ⚙️ Simple model kept: 0.73 vs 0.73 for boosted trees (trees better in 53% of resamples; they need 90%+ and a 0.01+ lead)
• Drivers that hold up when resampled: same-mechanic games that exploded in the month before (+), players the day after (+), copies in the same mechanic in the 2 weeks before (−), growth from day 0 to day 1 (+), game age when noticed (−), still climbing late on day 1 (+)

🎯 **Scorecard: how often signals were followed by an explosion**
• 🆕 crossed 2K: **95/1305** (7%) · 713 still in their 21-day window (36 already exploded)
• abroad: **84/828** (10%) · 443 still in their 21-day window (28 already exploded)
• 🚀 surge: **96/820** (12%) · 493 still in their 21-day window (36 already exploded)
• model < 50%: **11/572** (2%) · 457 still in their 21-day window (6 already exploded)
• 🧬 copy wave: **51/571** (9%) · 469 still in their 21-day window (26 already exploded)
• 💥 breakout: **72/283** (25%) · 139 still in their 21-day window (23 already exploded)
• 👀 early warning: **11/171** (6%) · 74 still in their 21-day window (1 already exploded)
• chart: **70/134** (52%) · 77 still in their 21-day window (39 already exploded)
• longterm: **7/88** (8%) · 33 still in their 21-day window (3 already exploded)
• studio: **5/58** (9%) · 47 still in their 21-day window (4 already exploded)
• 🔥 heat: **12/38** (32%) · 19 still in their 21-day window (2 already exploded)
• 🎯 prediction: **1/9** (11%) · 6 still in their 21-day window
• update: **5/8** (62%) · 1 still in their 21-day window (1 already exploded)
• model ≥ 50%: **2/8** (25%) · 7 still in their 21-day window
_Only signals whose 21 days are up are scored, so early wins don't flatter the rate._

**🧮 Combined alert chance**
🧮 **Combined alert chance** — one chance per game of reaching 25,000+ players within 21 days, learned from which alerts fired for it together
• Learned from 5,878 finished game-days (1,840 games, 530 explosions)
• Honest test: accuracy **0.73** (likely between 0.67 and 0.78) · 0.5 = coin flip · top 10% picks came true **32%** of the time vs 7% for all · 2,460 predictions, each made by a model trained only on outcomes already known at the time
• Old rule (each alert type's rate, assumed independent) on the same predictions: **0.72**; the learned chance is better in 62% of resamples
• **Not used**: the queue keeps the old rule until the learned chance beats it in 90%+ of resamples by 0.01+ and scores 0.60+
• Calibration check on 984 newer predictions (correction: none): said 67% → 70% exploded (20) · said 35% → 35% exploded (46) · said 15% → 12% exploded (212) · said 4% → 3% exploded (706)
• Pairs of alerts seen together (30+ times): chart entry + crossed 2K **70%** (54) · chart entry + copy wave **70%** (67) · chart entry + abroad **62%** (89) · chart entry + surge **61%** (182) · chart entry + breakout **61%** (102) · heat + surge **48%** (58)

**🌱 Theme model**
🌱 **Theme model** (a small theme "breaks out" when, after 21+ calm days, 3+ of its games under 45 days old pass 2.0K players within 21 days; established themes with more than 2 hits aren't candidates)
• Trained on 16,652 calm theme-days from 2,315 themes; 359 (2.2%) were followed by a breakout.
• Honest test: accuracy **0.74** (likely between 0.66 and 0.82) · 0.5 = coin flip · top 10% picks came true **11%** of the time vs 3% for all · 2,888 predictions, each made by a model trained only on outcomes already known at the time
• ⚙️ Simple model kept: 0.74 vs 0.70 for boosted trees (trees better in 13% of resamples; they need 90%+ and a 0.01+ lead)
• Biggest drivers: number of games (+), new games this week (+), players across the theme (+), new games this week vs last week (−), Roblox YouTube mentions (+)

🔬 **Which indicators actually work** (0 theme breakouts tracked so far)
• No finished firings yet: 🧬 copy burst, 🐣 tiny-game burst, 🏢 3+ studios at once, ✏️ games renaming to it, 📈 theme doubled in a week, 📊 in the algorithm charts, 📺 Roblox YouTube buzz, 🎮 rising on Steam, 📚 Wikipedia spike, 🔥 YouTube trending, 🟣 Twitch top games, 🗓️ in season, 🔮 upcoming release/event, 🎬 YouTube Shorts buzz

**📈 Forecasts**
📈 Peak forecasts (made on day 5): typically off by **124%**; 46% within 2× of the real peak (514 games — only rises the bot watched from their start are checked)
   ↳ not proven enough to quote numbers (needs 30+ games with 60% within 2×): the bot says "big rise ahead / more growth / near its peak" instead
🧭 Breakout-start signal: followed by 2× players within 2 weeks **10%** of the time vs 14% for any young game (157 firings) · **alerts paused** until it beats that by 1.3× over 20+ firings
⏳ A typical hit keeps half its peak players for **7 days** (2798 games that peaked while the bot was watching; 2152 have dropped below half so far)
By weekday hold in the weeks BEFORE the peak: average weekday hold **11d** (405) · holds weekday players well **9d** (497) · holds them poorly **6d** (129)
By mechanic: Battles / army **8d** (107) · Vehicles / riding **8d** (87) · Sports **8d** (63) · Obby / parkour **8d** (58)
By genre: Social **30d** (39) · Action **9d** (228) · Obby & Platformer **9d** (184) · Roleplay & Avatar Sim **9d** (129)

**📏 Stickiness weights**
weekday hold 51% · players kept vs best week 23% · playtime per player 21% · session length 5% — learned from 6,445 game-weeks

📥 Past histories downloaded: **6,787** games (7,370 tried)