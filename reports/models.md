# Model check

_Model check · 2026-12-13_

**🧠 Algorithm mirror**
🧠 **Algorithm mirror: what Roblox is rewarding right now**
_Learned from which games Roblox promoted (chart entries, 50%+ growth) in the following week, after allowing for size, momentum and age. Only signals that keep their direction when the model is refitted on resampled games are listed as findings._
🟥🟥🟥 favourite rate (-0.24)
🟥🟥🟥🟥 revenue per player (-0.34) — fast-growing games are full of new players who haven't paid yet, so this mostly means "is growing", not that Roblox punishes monetisation
▫️ Unclear this week (direction flips when resampled, or measured for too few games): playtime per player per day, session length, weekday hold vs a typical game, like ratio, sessions per player per day, new players reaching the next badge
• Model for *enters a Roblox chart within 7 days* (3,776 game-days): Honest test: accuracy **0.80** (likely between 0.77 and 0.83) · 0.5 = coin flip · top 10% picks came true **31%** of the time vs 7% for all · 1,984 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Using **boosted trees**: 0.80 vs 0.74 for the simple model (trees better in 100% of resamples)
• Model for *players up 50%+ within 7 days* (4,614 game-days): Honest test: accuracy **0.90** (likely between 0.88 and 0.92) · 0.5 = coin flip · top 10% picks came true **71%** of the time vs 13% for all · 2,492 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Using **boosted trees**: 0.90 vs 0.88 for the simple model (trees better in 98% of resamples)
🧪 Live check, enters a Roblox chart within 7 days: predictions the bot actually made scored 0.74; their top 10% were promoted 23% of the time vs 7% overall (49,333 predictions).
🧪 Live check, players up 50%+ within 7 days: predictions the bot actually made scored 0.86; their top 10% were promoted 48% of the time vs 9% overall (58,090 predictions).
_Correlation from public data, not Roblox's actual model. The live check is the number to trust: it scores predictions made before the outcome existed._

**⭐ Trend Score**
🚀 **Trend Score** — chance a young game at least doubles and passes 5,000 players within 2 weeks · now using: **learned**
• Starting formula vs real outcomes: accuracy **0.77** (likely 0.76–0.79) · its top 10% took off 24% of the time vs 7.7% for all · 22,037 snapshots over 35 days
• Learned model — Honest test: accuracy **0.81** (likely between 0.78 and 0.84) · 0.5 = coin flip · top 10% picks came true **30%** of the time vs 8% for all · 10,604 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.81 vs 0.81 for boosted trees (trees better in 42% of resamples; they need 90%+ and a 0.01+ lead)
• Scores as shown at the time: 50+: 23% took off (1047) · 25–49: 24% took off (1366) · 10–24: 15% took off (2934) · under 10: 4% took off (16690)

**💥 Explosion model + alert scorecard**
🧠 **Explosion model** (explode = 25.0K+ players within 21 days of first reaching 600)
• Trained on 1025 young games, 31 of which exploded (3%). Only 608 of them (14 explosions) were first noticed while the bot was watching — the rest come from downloaded history, which only contains games that survived, so the test below uses the watched ones only.
• Honest test: accuracy **0.74** (likely between 0.63 and 0.85) · 0.5 = coin flip · top 10% picks came true **7%** of the time vs 2% for all · 608 predictions, each made by a model trained only on outcomes already known at the time
• ⚙️ Simple model kept: 0.74 vs 0.70 for boosted trees (trees better in 30% of resamples; they need 90%+ and a 0.01+ lead)
• Drivers that hold up when resampled: same-mechanic games that exploded in the month before (+), players the day after (+), copies in the same mechanic in the 2 weeks before (−), growth from day 0 to day 1 (+), game age when noticed (−), still climbing late on day 1 (+)

🎯 **Scorecard: how often signals were followed by an explosion**
• 🆕 crossed 2K: **78/1101** (7%) · 614 still in their 21-day window (32 already exploded)
• 🚀 surge: **78/685** (11%) · 427 still in their 21-day window (33 already exploded)
• abroad: **70/681** (10%) · 417 still in their 21-day window (25 already exploded)
• model < 50%: **7/460** (2%) · 333 still in their 21-day window (5 already exploded)
• 🧬 copy wave: **40/454** (9%) · 378 still in their 21-day window (27 already exploded)
• 💥 breakout: **62/247** (25%) · 83 still in their 21-day window (19 already exploded)
• 👀 early warning: **10/159** (6%) · 46 still in their 21-day window (1 already exploded)
• chart: **58/114** (51%) · 66 still in their 21-day window (33 already exploded)
• longterm: **6/74** (8%) · 39 still in their 21-day window (2 already exploded)
• studio: **2/48** (4%) · 38 still in their 21-day window (3 already exploded)
• 🔥 heat: **11/33** (33%) · 14 still in their 21-day window (2 already exploded)
• 🎯 prediction: **1/9** (11%) · 3 still in their 21-day window
• update: **5/8** (62%) · 1 still in their 21-day window (1 already exploded)
• model ≥ 50%: **2/8** (25%) · 4 still in their 21-day window
_Only signals whose 21 days are up are scored, so early wins don't flatter the rate._

**🌱 Theme model**
🌱 **Theme model** (a small theme "breaks out" when, after 21+ calm days, 3+ of its games under 45 days old pass 2.0K players within 21 days; established themes with more than 2 hits aren't candidates)
• Trained on 12,857 calm theme-days from 2,153 themes; 255 (2.0%) were followed by a breakout.
• Honest test: not possible yet — it needs enough history to train only on outcomes that were already known (21-day outcomes).
• Biggest drivers: number of games (+), players across the theme (+), theme growth over 7 days (+), new games this week vs last week (−), Roblox YouTube mentions rising (−)

🔬 **Which indicators actually work** (0 theme breakouts tracked so far)
• No finished firings yet: 🧬 copy burst, 🐣 tiny-game burst, 🏢 3+ studios at once, ✏️ games renaming to it, 📈 theme doubled in a week, 📊 in the algorithm charts, 📺 Roblox YouTube buzz, 🎮 rising on Steam, 📚 Wikipedia spike, 🔥 YouTube trending, 🟣 Twitch top games, 🗓️ in season, 🔮 upcoming release/event, 🎬 YouTube Shorts buzz

**📈 Forecasts**
📈 Peak forecasts (made on day 5): typically off by **151%**; 45% within 2× of the real peak (403 games — only rises the bot watched from their start are checked)
   ↳ not proven enough to quote numbers (needs 30+ games with 60% within 2×): the bot says "big rise ahead / more growth / near its peak" instead
🧭 Breakout-start signal: followed by 2× players within 2 weeks **9%** of the time vs 14% for any young game (145 firings) · **alerts paused** until it beats that by 1.3× over 20+ firings
⏳ A typical hit keeps half its peak players for **7 days** (2474 games that peaked while the bot was watching; 1986 have dropped below half so far)
By weekday hold in the weeks BEFORE the peak: average weekday hold **10d** (352) · holds weekday players well **8d** (428) · holds them poorly **4d** (100)
By mechanic: Battles / army **8d** (96) · Vehicles / riding **8d** (83) · Sports **8d** (57) · Fashion / makeup **8d** (13)
By genre: Social **28d** (36) · Obby & Platformer **9d** (157) · Shopping **9d** (10) · Action **8d** (200)

**📏 Stickiness weights**
weekday hold 50% · players kept vs best week 25% · playtime per player 19% · session length 6% — learned from 4,751 game-weeks

📥 Past histories downloaded: **6,058** games (6,570 tried)