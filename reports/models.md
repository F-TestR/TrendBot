# Model check

_Model check · 2026-12-07_

**🧠 Algorithm mirror**
🧠 **Algorithm mirror: what Roblox is rewarding right now**
_Learned from which games Roblox promoted (chart entries, 50%+ growth) in the following week, after allowing for size, momentum and age. Only signals that keep their direction when the model is refitted on resampled games are listed as findings._
🟥🟥🟥🟥 revenue per player (-0.29) — fast-growing games are full of new players who haven't paid yet, so this mostly means "is growing", not that Roblox punishes monetisation
🟥🟥🟥🟥 favourite rate (-0.29)
▫️ Unclear this week (direction flips when resampled, or measured for too few games): session length, sessions per player per day, like ratio, playtime per player per day, new players reaching the next badge, weekday hold vs a typical game
• Model for *enters a Roblox chart within 7 days* (3,845 game-days): Honest test: accuracy **0.80** (likely between 0.76 and 0.83) · 0.5 = coin flip · top 10% picks came true **18%** of the time vs 5% for all · 2,043 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Using **boosted trees**: 0.80 vs 0.76 for the simple model (trees better in 91% of resamples)
• Model for *players up 50%+ within 7 days* (4,688 game-days): Honest test: accuracy **0.88** (likely between 0.86 and 0.91) · 0.5 = coin flip · top 10% picks came true **65%** of the time vs 12% for all · 2,539 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.88 vs 0.89 for boosted trees (trees better in 79% of resamples; they need 90%+ and a 0.01+ lead)
🧪 Live check, enters a Roblox chart within 7 days: predictions the bot actually made scored 0.73; their top 10% were promoted 21% of the time vs 7% overall (52,149 predictions).
🧪 Live check, players up 50%+ within 7 days: predictions the bot actually made scored 0.84; their top 10% were promoted 45% of the time vs 8% overall (61,370 predictions).
_Correlation from public data, not Roblox's actual model. The live check is the number to trust: it scores predictions made before the outcome existed._

**⭐ Trend Score**
🚀 **Trend Score** — chance a young game at least doubles and passes 5,000 players within 2 weeks · now using: **learned**
• Starting formula vs real outcomes: accuracy **0.78** (likely 0.76–0.80) · its top 10% took off 24% of the time vs 7.7% for all · 18,445 snapshots over 29 days
• Learned model — Honest test: accuracy **0.81** (likely between 0.77 and 0.84) · 0.5 = coin flip · top 10% picks came true **31%** of the time vs 8% for all · 7,012 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.81 vs 0.81 for boosted trees (trees better in 42% of resamples; they need 90%+ and a 0.01+ lead)
• Scores as shown at the time: 50+: 23% took off (1029) · 25–49: 24% took off (1262) · 10–24: 15% took off (2485) · under 10: 4% took off (13669)

**💥 Explosion model + alert scorecard**
🧠 **Explosion model** (explode = 25.0K+ players within 21 days of first reaching 600)
• Trained on 908 young games, 25 of which exploded (3%). Only 491 of them (8 explosions) were first noticed while the bot was watching — the rest come from downloaded history, which only contains games that survived, so the test below uses the watched ones only.
• Honest test: too few explosions in the test window to score (8 of 491; needs 10+). Treat this model's picks as unproven.
• **Not used yet**: its picks stay off the board and out of alerts until it passes that test.
• Drivers that hold up when resampled: same-mechanic games that exploded in the month before (+), copies in the same mechanic in the 2 weeks before (−), players the day after (+), game age when noticed (−), growth from day 0 to day 1 (+), still climbing late on day 1 (+)

🎯 **Scorecard: how often signals were followed by an explosion**
• 🆕 crossed 2K: **67/914** (7%) · 656 still in their 21-day window (35 already exploded)
• abroad: **62/557** (11%) · 430 still in their 21-day window (27 already exploded)
• 🚀 surge: **67/554** (12%) · 455 still in their 21-day window (36 already exploded)
• model < 50%: **2/318** (1%) · 400 still in their 21-day window (9 already exploded)
• 🧬 copy wave: **30/303** (10%) · 419 still in their 21-day window (27 already exploded)
• 💥 breakout: **54/215** (25%) · 99 still in their 21-day window (22 already exploded)
• 👀 early warning: **7/139** (5%) · 51 still in their 21-day window (4 already exploded)
• chart: **50/93** (54%) · 72 still in their 21-day window (33 already exploded)
• longterm: **4/56** (7%) · 42 still in their 21-day window (4 already exploded)
• studio: **2/34** (6%) · 41 still in their 21-day window (3 already exploded)
• 🔥 heat: **8/27** (30%) · 15 still in their 21-day window (5 already exploded)
• 🎯 prediction: **1/9** (11%)
• update: **5/8** (62%) · 1 still in their 21-day window (1 already exploded)
• model ≥ 50%: **2/7** (29%) · 5 still in their 21-day window
_Only signals whose 21 days are up are scored, so early wins don't flatter the rate._

**🌱 Theme model**
🌱 **Theme model** (a small theme "breaks out" when, after 21+ calm days, 3+ of its games under 45 days old pass 2.0K players within 21 days; established themes with more than 2 hits aren't candidates)
• Trained on 9,522 calm theme-days from 1,958 themes; 200 (2.1%) were followed by a breakout.
• Honest test: not possible yet — it needs enough history to train only on outcomes that were already known (21-day outcomes).
• Biggest drivers: number of games (+), theme growth over 7 days (+), players across the theme (+), new games this week vs last week (−), Roblox YouTube mentions rising (−)

🔬 **Which indicators actually work** (0 theme breakouts tracked so far)
• No finished firings yet: 🧬 copy burst, 🐣 tiny-game burst, 🏢 3+ studios at once, ✏️ games renaming to it, 📈 theme doubled in a week, 📊 in the algorithm charts, 📺 Roblox YouTube buzz, 🎮 rising on Steam, 📚 Wikipedia spike, 🔥 YouTube trending, 🟣 Twitch top games, 🗓️ in season, 🔮 upcoming release/event, 🎬 YouTube Shorts buzz

**📈 Forecasts**
📈 Peak forecasts (made on day 5): typically off by **128%**; 46% within 2× of the real peak (335 games — only rises the bot watched from their start are checked)
   ↳ not proven enough to quote numbers (needs 30+ games with 60% within 2×): the bot says "big rise ahead / more growth / near its peak" instead
🧭 Breakout-start signal: followed by 2× players within 2 weeks **10%** of the time vs 14% for any young game (125 firings) · **alerts paused** until it beats that by 1.3× over 20+ firings
⏳ A typical hit keeps half its peak players for **7 days** (2127 games that peaked while the bot was watching; 1719 have dropped below half so far)
By weekday hold in the weeks BEFORE the peak: average weekday hold **11d** (305) · holds weekday players well **9d** (389) · holds them poorly **4d** (87)
By mechanic: Battles / army **8d** (82) · Vehicles / riding **8d** (68) · Sports **8d** (50) · Fashion / makeup **8d** (11)
By genre: Social **28d** (32) · Action **9d** (163) · Obby & Platformer **9d** (145) · Shopping **9d** (9)

**📏 Stickiness weights**
weekday hold 52% · playtime per player 21% · players kept vs best week 20% · session length 7% — learned from 3,174 game-weeks

📥 Past histories downloaded: **5,775** games (6,256 tried)