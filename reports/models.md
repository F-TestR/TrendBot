# Model check

_Model check · 2026-12-08_

**🧠 Algorithm mirror**
🧠 **Algorithm mirror: what Roblox is rewarding right now**
_Learned from which games Roblox promoted (chart entries, 50%+ growth) in the following week, after allowing for size, momentum and age. Only signals that keep their direction when the model is refitted on resampled games are listed as findings._
🟩🟩🟩 like ratio (+0.15)
🟥🟥🟥🟥 favourite rate (-0.24)
▫️ Unclear this week (direction flips when resampled, or measured for too few games): session length, weekday hold vs a typical game, playtime per player per day, sessions per player per day, new players reaching the next badge, revenue per player
• Model for *enters a Roblox chart within 7 days* (3,746 game-days): Honest test: accuracy **0.75** (likely between 0.70 and 0.80) · 0.5 = coin flip · top 10% picks came true **24%** of the time vs 6% for all · 1,970 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.75 vs 0.76 for boosted trees (trees better in 69% of resamples; they need 90%+ and a 0.01+ lead)
• Model for *players up 50%+ within 7 days* (4,582 game-days): Honest test: accuracy **0.88** (likely between 0.86 and 0.90) · 0.5 = coin flip · top 10% picks came true **57%** of the time vs 11% for all · 2,473 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.88 vs 0.89 for boosted trees (trees better in 79% of resamples; they need 90%+ and a 0.01+ lead)
🧪 Live check, enters a Roblox chart within 7 days: predictions the bot actually made scored 0.73; their top 10% were promoted 22% of the time vs 7% overall (51,992 predictions).
🧪 Live check, players up 50%+ within 7 days: predictions the bot actually made scored 0.85; their top 10% were promoted 46% of the time vs 8% overall (61,200 predictions).
_Correlation from public data, not Roblox's actual model. The live check is the number to trust: it scores predictions made before the outcome existed._

**⭐ Trend Score**
🚀 **Trend Score** — chance a young game at least doubles and passes 5,000 players within 2 weeks · now using: **learned**
• Starting formula vs real outcomes: accuracy **0.78** (likely 0.76–0.79) · its top 10% took off 24% of the time vs 7.7% for all · 19,082 snapshots over 30 days
• Learned model — Honest test: accuracy **0.81** (likely between 0.78 and 0.84) · 0.5 = coin flip · top 10% picks came true **31%** of the time vs 8% for all · 7,649 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.81 vs 0.81 for boosted trees (trees better in 40% of resamples; they need 90%+ and a 0.01+ lead)
• Scores as shown at the time: 50+: 23% took off (1030) · 25–49: 24% took off (1276) · 10–24: 15% took off (2562) · under 10: 4% took off (14214)

**💥 Explosion model + alert scorecard**
🧠 **Explosion model** (explode = 25.0K+ players within 21 days of first reaching 600)
• Trained on 918 young games, 27 of which exploded (3%). Only 501 of them (10 explosions) were first noticed while the bot was watching — the rest come from downloaded history, which only contains games that survived, so the test below uses the watched ones only.
• Honest test: accuracy **0.75** (likely between 0.61 and 0.89) · 0.5 = coin flip · top 10% picks came true **8%** of the time vs 2% for all · 501 predictions, each made by a model trained only on outcomes already known at the time
• Drivers that hold up when resampled: same-mechanic games that exploded in the month before (+), copies in the same mechanic in the 2 weeks before (−), players the day after (+), game age when noticed (−), growth from day 0 to day 1 (+), still climbing late on day 1 (+)

🎯 **Scorecard: how often signals were followed by an explosion**
• 🆕 crossed 2K: **68/931** (7%) · 657 still in their 21-day window (34 already exploded)
• abroad: **62/581** (11%) · 429 still in their 21-day window (27 already exploded)
• 🚀 surge: **67/566** (12%) · 465 still in their 21-day window (36 already exploded)
• model < 50%: **2/363** (1%) · 368 still in their 21-day window (9 already exploded)
• 🧬 copy wave: **33/331** (10%) · 396 still in their 21-day window (25 already exploded)
• 💥 breakout: **56/218** (26%) · 96 still in their 21-day window (20 already exploded)
• 👀 early warning: **7/145** (5%) · 49 still in their 21-day window (4 already exploded)
• chart: **51/95** (54%) · 74 still in their 21-day window (32 already exploded)
• longterm: **4/56** (7%) · 42 still in their 21-day window (4 already exploded)
• studio: **2/34** (6%) · 43 still in their 21-day window (3 already exploded)
• 🔥 heat: **9/30** (30%) · 14 still in their 21-day window (4 already exploded)
• 🎯 prediction: **1/9** (11%) · 3 still in their 21-day window
• update: **5/8** (62%) · 1 still in their 21-day window (1 already exploded)
• model ≥ 50%: **2/7** (29%) · 5 still in their 21-day window
_Only signals whose 21 days are up are scored, so early wins don't flatter the rate._

**🌱 Theme model**
🌱 **Theme model** (a small theme "breaks out" when, after 21+ calm days, 3+ of its games under 45 days old pass 2.0K players within 21 days; established themes with more than 2 hits aren't candidates)
• Trained on 10,702 calm theme-days from 2,052 themes; 225 (2.1%) were followed by a breakout.
• Honest test: not possible yet — it needs enough history to train only on outcomes that were already known (21-day outcomes).
• Biggest drivers: number of games (+), theme growth over 7 days (+), players across the theme (+), new games this week vs last week (−), in season (+)

🔬 **Which indicators actually work** (0 theme breakouts tracked so far)
• No finished firings yet: 🧬 copy burst, 🐣 tiny-game burst, 🏢 3+ studios at once, ✏️ games renaming to it, 📈 theme doubled in a week, 📊 in the algorithm charts, 📺 Roblox YouTube buzz, 🎮 rising on Steam, 📚 Wikipedia spike, 🔥 YouTube trending, 🟣 Twitch top games, 🗓️ in season, 🔮 upcoming release/event, 🎬 YouTube Shorts buzz

**📈 Forecasts**
📈 Peak forecasts (made on day 5): typically off by **128%**; 46% within 2× of the real peak (335 games — only rises the bot watched from their start are checked)
   ↳ not proven enough to quote numbers (needs 30+ games with 60% within 2×): the bot says "big rise ahead / more growth / near its peak" instead
🧭 Breakout-start signal: followed by 2× players within 2 weeks **10%** of the time vs 14% for any young game (125 firings) · **alerts paused** until it beats that by 1.3× over 20+ firings
⏳ A typical hit keeps half its peak players for **7 days** (2200 games that peaked while the bot was watching; 1746 have dropped below half so far)
By weekday hold in the weeks BEFORE the peak: average weekday hold **11d** (314) · holds weekday players well **9d** (403) · holds them poorly **4d** (85)
By mechanic: Battles / army **9d** (86) · Vehicles / riding **8d** (69) · RNG / gacha / luck **8d** (54) · Fashion / makeup **8d** (11)
By genre: Social **28d** (34) · Obby & Platformer **9d** (150) · Shopping **9d** (9) · Survival **8d** (244)

**📏 Stickiness weights**
weekday hold 52% · playtime per player 21% · players kept vs best week 20% · session length 7% — learned from 3,174 game-weeks

📥 Past histories downloaded: **5,813** games (6,299 tried)