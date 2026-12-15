# Model check

_Model check · 2026-12-15_

**🧠 Algorithm mirror**
🧠 **Algorithm mirror: what Roblox is rewarding right now**
_Learned from which games Roblox promoted (chart entries, 50%+ growth) in the following week, after allowing for size, momentum and age. Only signals that keep their direction when the model is refitted on resampled games are listed as findings._
🟥🟥🟥🟥 favourite rate (-0.28)
▫️ Unclear this week (direction flips when resampled, or measured for too few games): like ratio, session length, playtime per player per day, new players reaching the next badge, sessions per player per day, weekday hold vs a typical game, revenue per player
• Model for *enters a Roblox chart within 7 days* (3,757 game-days): Honest test: accuracy **0.77** (likely between 0.73 and 0.82) · 0.5 = coin flip · top 10% picks came true **26%** of the time vs 7% for all · 1,941 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Using **boosted trees**: 0.77 vs 0.73 for the simple model (trees better in 96% of resamples)
• Model for *players up 50%+ within 7 days* (4,594 game-days): Honest test: accuracy **0.89** (likely between 0.87 and 0.91) · 0.5 = coin flip · top 10% picks came true **69%** of the time vs 14% for all · 2,443 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Using **boosted trees**: 0.89 vs 0.87 for the simple model (trees better in 98% of resamples)
🧪 Live check, enters a Roblox chart within 7 days: predictions the bot actually made scored 0.74; their top 10% were promoted 24% of the time vs 7% overall (49,259 predictions).
🧪 Live check, players up 50%+ within 7 days: predictions the bot actually made scored 0.86; their top 10% were promoted 49% of the time vs 9% overall (57,935 predictions).
_Correlation from public data, not Roblox's actual model. The live check is the number to trust: it scores predictions made before the outcome existed._

**⭐ Trend Score**
🚀 **Trend Score** — chance a young game at least doubles and passes 5,000 players within 2 weeks · now using: **learned**
• Starting formula vs real outcomes: accuracy **0.77** (likely 0.75–0.79) · its top 10% took off 24% of the time vs 7.6% for all · 22,876 snapshots over 36 days
• Learned model — Honest test: accuracy **0.81** (likely between 0.78 and 0.84) · 0.5 = coin flip · top 10% picks came true **30%** of the time vs 8% for all · 11,339 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.81 vs 0.81 for boosted trees (trees better in 44% of resamples; they need 90%+ and a 0.01+ lead)
• Scores as shown at the time: 50+: 23% took off (1047) · 25–49: 24% took off (1395) · 10–24: 16% took off (3022) · under 10: 4% took off (17412)

**💥 Explosion model + alert scorecard**
🧠 **Explosion model** (explode = 25.0K+ players within 21 days of first reaching 600)
• Trained on 1053 young games, 32 of which exploded (3%). Only 636 of them (15 explosions) were first noticed while the bot was watching — the rest come from downloaded history, which only contains games that survived, so the test below uses the watched ones only.
• Honest test: accuracy **0.74** (likely between 0.63 and 0.84) · 0.5 = coin flip · top 10% picks came true **6%** of the time vs 2% for all · 636 predictions, each made by a model trained only on outcomes already known at the time
• ⚙️ Simple model kept: 0.74 vs 0.71 for boosted trees (trees better in 28% of resamples; they need 90%+ and a 0.01+ lead)
• Drivers that hold up when resampled: same-mechanic games that exploded in the month before (+), players the day after (+), growth from day 0 to day 1 (+), copies in the same mechanic in the 2 weeks before (−), game age when noticed (−), still climbing late on day 1 (+)

🎯 **Scorecard: how often signals were followed by an explosion**
• 🆕 crossed 2K: **82/1134** (7%) · 666 still in their 21-day window (35 already exploded)
• abroad: **74/713** (10%) · 440 still in their 21-day window (26 already exploded)
• 🚀 surge: **81/703** (12%) · 469 still in their 21-day window (37 already exploded)
• model < 50%: **10/496** (2%) · 406 still in their 21-day window (5 already exploded)
• 🧬 copy wave: **42/480** (9%) · 429 still in their 21-day window (28 already exploded)
• 💥 breakout: **63/256** (25%) · 97 still in their 21-day window (21 already exploded)
• 👀 early warning: **10/163** (6%) · 53 still in their 21-day window (1 already exploded)
• chart: **59/119** (50%) · 72 still in their 21-day window (37 already exploded)
• longterm: **6/74** (8%) · 39 still in their 21-day window (2 already exploded)
• studio: **5/52** (10%) · 44 still in their 21-day window (2 already exploded)
• 🔥 heat: **11/33** (33%) · 20 still in their 21-day window (3 already exploded)
• 🎯 prediction: **1/9** (11%) · 5 still in their 21-day window
• update: **5/8** (62%) · 1 still in their 21-day window (1 already exploded)
• model ≥ 50%: **2/8** (25%) · 6 still in their 21-day window
_Only signals whose 21 days are up are scored, so early wins don't flatter the rate._

**🌱 Theme model**
🌱 **Theme model** (a small theme "breaks out" when, after 21+ calm days, 3+ of its games under 45 days old pass 2.0K players within 21 days; established themes with more than 2 hits aren't candidates)
• Trained on 13,764 calm theme-days from 2,182 themes; 277 (2.0%) were followed by a breakout.
• Honest test: not possible yet — it needs enough history to train only on outcomes that were already known (21-day outcomes).
• Biggest drivers: number of games (+), players across the theme (+), new games this week (+), new games this week vs last week (−), theme growth over 7 days (+)

🔬 **Which indicators actually work** (0 theme breakouts tracked so far)
• No finished firings yet: 🧬 copy burst, 🐣 tiny-game burst, 🏢 3+ studios at once, ✏️ games renaming to it, 📈 theme doubled in a week, 📊 in the algorithm charts, 📺 Roblox YouTube buzz, 🎮 rising on Steam, 📚 Wikipedia spike, 🔥 YouTube trending, 🟣 Twitch top games, 🗓️ in season, 🔮 upcoming release/event, 🎬 YouTube Shorts buzz

**📈 Forecasts**
📈 Peak forecasts (made on day 5): typically off by **151%**; 45% within 2× of the real peak (403 games — only rises the bot watched from their start are checked)
   ↳ not proven enough to quote numbers (needs 30+ games with 60% within 2×): the bot says "big rise ahead / more growth / near its peak" instead
🧭 Breakout-start signal: followed by 2× players within 2 weeks **9%** of the time vs 14% for any young game (145 firings) · **alerts paused** until it beats that by 1.3× over 20+ firings
⏳ A typical hit keeps half its peak players for **7 days** (2490 games that peaked while the bot was watching; 2033 have dropped below half so far)
By weekday hold in the weeks BEFORE the peak: average weekday hold **10d** (358) · holds weekday players well **8d** (431) · holds them poorly **5d** (104)
By mechanic: Battles / army **8d** (94) · Vehicles / riding **8d** (83) · Sports **8d** (57) · Fashion / makeup **8d** (11)
By genre: Social **28d** (37) · Action **9d** (202) · Obby & Platformer **9d** (155) · RPG **8d** (76)

**📏 Stickiness weights**
weekday hold 49% · players kept vs best week 25% · playtime per player 19% · session length 6% — learned from 4,751 game-weeks

📥 Past histories downloaded: **6,489** games (7,043 tried)