# Model check

_Model check · 2026-12-14_

**🧠 Algorithm mirror**
🧠 **Algorithm mirror: what Roblox is rewarding right now**
_Learned from which games Roblox promoted (chart entries, 50%+ growth) in the following week, after allowing for size, momentum and age. Only signals that keep their direction when the model is refitted on resampled games are listed as findings._
🟥🟥🟥🟥 favourite rate (-0.28)
🟥🟥🟥🟥 revenue per player (-0.31) — fast-growing games are full of new players who haven't paid yet, so this mostly means "is growing", not that Roblox punishes monetisation
▫️ Unclear this week (direction flips when resampled, or measured for too few games): playtime per player per day, like ratio, weekday hold vs a typical game, session length, sessions per player per day, new players reaching the next badge
• Model for *enters a Roblox chart within 7 days* (3,695 game-days): Honest test: accuracy **0.80** (likely between 0.76 and 0.83) · 0.5 = coin flip · top 10% picks came true **24%** of the time vs 6% for all · 1,918 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Using **boosted trees**: 0.80 vs 0.75 for the simple model (trees better in 98% of resamples)
• Model for *players up 50%+ within 7 days* (4,530 game-days): Honest test: accuracy **0.89** (likely between 0.88 and 0.91) · 0.5 = coin flip · top 10% picks came true **64%** of the time vs 12% for all · 2,417 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Using **boosted trees**: 0.89 vs 0.87 for the simple model (trees better in 100% of resamples)
🧪 Live check, enters a Roblox chart within 7 days: predictions the bot actually made scored 0.74; their top 10% were promoted 23% of the time vs 7% overall (49,296 predictions).
🧪 Live check, players up 50%+ within 7 days: predictions the bot actually made scored 0.86; their top 10% were promoted 49% of the time vs 9% overall (58,030 predictions).
_Correlation from public data, not Roblox's actual model. The live check is the number to trust: it scores predictions made before the outcome existed._

**⭐ Trend Score**
🚀 **Trend Score** — chance a young game at least doubles and passes 5,000 players within 2 weeks · now using: **learned**
• Starting formula vs real outcomes: accuracy **0.77** (likely 0.75–0.79) · its top 10% took off 24% of the time vs 7.6% for all · 22,734 snapshots over 36 days
• Learned model — Honest test: accuracy **0.81** (likely between 0.78 and 0.84) · 0.5 = coin flip · top 10% picks came true **30%** of the time vs 8% for all · 11,301 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.81 vs 0.81 for boosted trees (trees better in 53% of resamples; they need 90%+ and a 0.01+ lead)
• Scores as shown at the time: 50+: 23% took off (1047) · 25–49: 24% took off (1392) · 10–24: 16% took off (3018) · under 10: 4% took off (17277)

**💥 Explosion model + alert scorecard**
🧠 **Explosion model** (explode = 25.0K+ players within 21 days of first reaching 600)
• Trained on 1040 young games, 32 of which exploded (3%). Only 623 of them (15 explosions) were first noticed while the bot was watching — the rest come from downloaded history, which only contains games that survived, so the test below uses the watched ones only.
• Honest test: accuracy **0.73** (likely between 0.61 and 0.82) · 0.5 = coin flip · top 10% picks came true **6%** of the time vs 2% for all · 623 predictions, each made by a model trained only on outcomes already known at the time
• ⚙️ Simple model kept: 0.73 vs 0.69 for boosted trees (trees better in 24% of resamples; they need 90%+ and a 0.01+ lead)
• Drivers that hold up when resampled: same-mechanic games that exploded in the month before (+), players the day after (+), growth from day 0 to day 1 (+), copies in the same mechanic in the 2 weeks before (−), game age when noticed (−), still climbing late on day 1 (+)

🎯 **Scorecard: how often signals were followed by an explosion**
• 🆕 crossed 2K: **79/1119** (7%) · 639 still in their 21-day window (36 already exploded)
• 🚀 surge: **79/694** (11%) · 442 still in their 21-day window (37 already exploded)
• abroad: **70/694** (10%) · 419 still in their 21-day window (28 already exploded)
• model < 50%: **8/471** (2%) · 400 still in their 21-day window (7 already exploded)
• 🧬 copy wave: **40/465** (9%) · 407 still in their 21-day window (29 already exploded)
• 💥 breakout: **63/255** (25%) · 95 still in their 21-day window (19 already exploded)
• 👀 early warning: **10/162** (6%) · 49 still in their 21-day window (1 already exploded)
• chart: **58/115** (50%) · 67 still in their 21-day window (36 already exploded)
• longterm: **6/74** (8%) · 39 still in their 21-day window (2 already exploded)
• studio: **3/50** (6%) · 39 still in their 21-day window (4 already exploded)
• 🔥 heat: **11/33** (33%) · 16 still in their 21-day window (2 already exploded)
• 🎯 prediction: **1/9** (11%) · 4 still in their 21-day window
• update: **5/8** (62%) · 1 still in their 21-day window (1 already exploded)
• model ≥ 50%: **2/8** (25%) · 5 still in their 21-day window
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
⏳ A typical hit keeps half its peak players for **7 days** (2495 games that peaked while the bot was watching; 2014 have dropped below half so far)
By weekday hold in the weeks BEFORE the peak: average weekday hold **10d** (356) · holds weekday players well **8d** (434) · holds them poorly **4d** (101)
By mechanic: Battles / army **8d** (95) · Vehicles / riding **8d** (82) · Sports **8d** (58) · Fashion / makeup **8d** (11)
By genre: Social **28d** (37) · Action **9d** (203) · Obby & Platformer **9d** (160) · Shopping **9d** (9)

**📏 Stickiness weights**
weekday hold 49% · players kept vs best week 25% · playtime per player 19% · session length 6% — learned from 4,751 game-weeks

📥 Past histories downloaded: **6,381** games (6,916 tried)