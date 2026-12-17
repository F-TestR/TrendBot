# Model check

_Model check · 2026-12-17_

**🧠 Algorithm mirror**
🧠 **Algorithm mirror: what Roblox is rewarding right now**
_Learned from which games Roblox promoted (chart entries, 50%+ growth) in the following week, after allowing for size, momentum and age. Only signals that keep their direction when the model is refitted on resampled games are listed as findings._
🟥🟥🟥🟥 favourite rate (-0.16)
▫️ Unclear this week (direction flips when resampled, or measured for too few games): like ratio, session length, playtime per player per day, sessions per player per day, new players reaching the next badge, weekday hold vs a typical game, revenue per player
• Model for *enters a Roblox chart within 7 days* (3,588 game-days): Honest test: accuracy **0.76** (likely between 0.71 and 0.80) · 0.5 = coin flip · top 10% picks came true **22%** of the time vs 6% for all · 1,851 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.76 vs 0.78 for boosted trees (trees better in 88% of resamples; they need 90%+ and a 0.01+ lead)
• Model for *players up 50%+ within 7 days* (4,375 game-days): Honest test: accuracy **0.90** (likely between 0.88 and 0.91) · 0.5 = coin flip · top 10% picks came true **72%** of the time vs 12% for all · 2,274 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Using **boosted trees**: 0.90 vs 0.87 for the simple model (trees better in 100% of resamples)
🧪 Live check, enters a Roblox chart within 7 days: predictions the bot actually made scored 0.74; their top 10% were promoted 24% of the time vs 7% overall (49,287 predictions).
🧪 Live check, players up 50%+ within 7 days: predictions the bot actually made scored 0.85; their top 10% were promoted 48% of the time vs 9% overall (57,955 predictions).
_Correlation from public data, not Roblox's actual model. The live check is the number to trust: it scores predictions made before the outcome existed._

**⭐ Trend Score**
🚀 **Trend Score** — chance a young game at least doubles and passes 5,000 players within 2 weeks · now using: **learned**
• Starting formula vs real outcomes: accuracy **0.75** (likely 0.73–0.76) · its top 10% took off 24% of the time vs 8.0% for all · 24,792 snapshots over 38 days
• Learned model — Honest test: accuracy **0.79** (likely between 0.77 and 0.81) · 0.5 = coin flip · top 10% picks came true **32%** of the time vs 9% for all · 12,972 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Using **boosted trees**: 0.79 vs 0.78 for the simple model (trees better in 96% of resamples)
• Calibration check on 1,200 newer predictions (correction: S-curve): said 28% → 38% took off (45) · said 17% → 34% took off (218) · said 4% → 13% took off (937)
• Scores as shown at the time (last 60 days, all scoring methods): 50+: 23% took off (1058) · 25–49: 25% took off (1468) · 10–24: 17% took off (3252) · under 10: 4% took off (19014)
• Scores made by the current method (since 2026-12-17) are checked once they're 14 days old

**💥 Explosion model + alert scorecard**
🧠 **Explosion model** (explode = 25.0K+ players within 21 days of first reaching 600)
• Trained on 1096 young games, 32 of which exploded (3%). Only 679 of them (15 explosions) were first noticed while the bot was watching — the rest come from downloaded history, which only contains games that survived, so the test below uses the watched ones only.
• Honest test: accuracy **0.74** (likely between 0.63 and 0.84) · 0.5 = coin flip · top 10% picks came true **6%** of the time vs 2% for all · 679 predictions, each made by a model trained only on outcomes already known at the time
• ⚙️ Simple model kept: 0.74 vs 0.72 for boosted trees (trees better in 35% of resamples; they need 90%+ and a 0.01+ lead)
• Drivers that hold up when resampled: same-mechanic games that exploded in the month before (+), players the day after (+), growth from day 0 to day 1 (+), copies in the same mechanic in the 2 weeks before (−), game age when noticed (−), noticed on a weekend (+)

🎯 **Scorecard: how often signals were followed by an explosion**
• 🆕 crossed 2K: **89/1190** (7%) · 679 still in their 21-day window (31 already exploded)
• abroad: **79/762** (10%) · 443 still in their 21-day window (24 already exploded)
• 🚀 surge: **88/740** (12%) · 473 still in their 21-day window (33 already exploded)
• model < 50%: **11/522** (2%) · 442 still in their 21-day window (5 already exploded)
• 🧬 copy wave: **44/507** (9%) · 451 still in their 21-day window (28 already exploded)
• 💥 breakout: **65/263** (25%) · 103 still in their 21-day window (20 already exploded)
• 👀 early warning: **11/166** (7%) · 58 still in their 21-day window
• chart: **66/127** (52%) · 72 still in their 21-day window (33 already exploded)
• longterm: **6/74** (8%) · 45 still in their 21-day window (3 already exploded)
• studio: **5/55** (9%) · 44 still in their 21-day window (3 already exploded)
• 🔥 heat: **12/35** (34%) · 20 still in their 21-day window (2 already exploded)
• 🎯 prediction: **1/9** (11%) · 5 still in their 21-day window
• update: **5/8** (62%) · 1 still in their 21-day window (1 already exploded)
• model ≥ 50%: **2/8** (25%) · 6 still in their 21-day window
_Only signals whose 21 days are up are scored, so early wins don't flatter the rate._

**🧮 Combined alert chance**
🧮 **Combined alert chance** — one chance per game of reaching 25,000+ players within 21 days, learned from which alerts fired for it together
• Learned from 5,260 finished game-days (1,697 games, 483 explosions)
• Honest test: accuracy **0.70** (likely between 0.64 and 0.76) · 0.5 = coin flip · top 10% picks came true **31%** of the time vs 7% for all · 1,842 predictions, each made by a model trained only on outcomes already known at the time
• Old rule (each alert type's rate, assumed independent) on the same predictions: **0.71**; the learned chance is better in 44% of resamples
• **Not used**: the queue keeps the old rule until the learned chance beats it in 90%+ of resamples by 0.01+ and scores 0.60+
• Calibration check on 737 newer predictions (correction: none): said 71% → 60% exploded (15) · said 35% → 35% exploded (20) · said 14% → 15% exploded (120) · said 4% → 3% exploded (582)
• Pairs of alerts seen together (30+ times): chart entry + copy wave **69%** (55) · chart entry + crossed 2K **69%** (51) · chart entry + breakout **62%** (96) · chart entry + abroad **60%** (85) · chart entry + surge **59%** (163) · heat + surge **49%** (53)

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
⏳ A typical hit keeps half its peak players for **7 days** (2505 games that peaked while the bot was watching; 2066 have dropped below half so far)
By weekday hold in the weeks BEFORE the peak: average weekday hold **11d** (363) · holds weekday players well **9d** (437) · holds them poorly **5d** (109)
By mechanic: Battles / army **8d** (89) · Vehicles / riding **8d** (84) · Sports **8d** (57) · Roleplay / life **7d** (103)
By genre: Social **28d** (34) · Shopping **9d** (9) · Action **8d** (209) · Obby & Platformer **8d** (153)

**📏 Stickiness weights**
weekday hold 49% · players kept vs best week 25% · playtime per player 19% · session length 6% — learned from 4,748 game-weeks

📥 Past histories downloaded: **6,613** games (7,170 tried)