# Model check

_Model check · 2026-12-16_

**🧠 Algorithm mirror**
🧠 **Algorithm mirror: what Roblox is rewarding right now**
_Learned from which games Roblox promoted (chart entries, 50%+ growth) in the following week, after allowing for size, momentum and age. Only signals that keep their direction when the model is refitted on resampled games are listed as findings._
🟩 session length (+0.12)
🟥🟥🟥 favourite rate (-0.27)
🟥🟥🟥🟥 revenue per player (-0.32) — fast-growing games are full of new players who haven't paid yet, so this mostly means "is growing", not that Roblox punishes monetisation
▫️ Unclear this week (direction flips when resampled, or measured for too few games): playtime per player per day, like ratio, weekday hold vs a typical game, new players reaching the next badge, sessions per player per day
• Model for *enters a Roblox chart within 7 days* (3,704 game-days): Honest test: accuracy **0.70** (likely between 0.66 and 0.74) · 0.5 = coin flip · top 10% picks came true **21%** of the time vs 7% for all · 1,925 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.70 vs 0.71 for boosted trees (trees better in 74% of resamples; they need 90%+ and a 0.01+ lead)
• Model for *players up 50%+ within 7 days* (4,521 game-days): Honest test: accuracy **0.90** (likely between 0.88 and 0.92) · 0.5 = coin flip · top 10% picks came true **70%** of the time vs 14% for all · 2,386 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Using **boosted trees**: 0.90 vs 0.87 for the simple model (trees better in 100% of resamples)
🧪 Live check, enters a Roblox chart within 7 days: predictions the bot actually made scored 0.74; their top 10% were promoted 24% of the time vs 7% overall (49,339 predictions).
🧪 Live check, players up 50%+ within 7 days: predictions the bot actually made scored 0.85; their top 10% were promoted 49% of the time vs 9% overall (58,032 predictions).
_Correlation from public data, not Roblox's actual model. The live check is the number to trust: it scores predictions made before the outcome existed._

**⭐ Trend Score**
🚀 **Trend Score** — chance a young game at least doubles and passes 5,000 players within 2 weeks · now using: **learned**
• Starting formula vs real outcomes: accuracy **0.76** (likely 0.75–0.78) · its top 10% took off 24% of the time vs 7.7% for all · 23,847 snapshots over 37 days
• Learned model — Honest test: accuracy **0.80** (likely between 0.77 and 0.82) · 0.5 = coin flip · top 10% picks came true **30%** of the time vs 8% for all · 12,165 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.80 vs 0.80 for boosted trees (trees better in 85% of resamples; they need 90%+ and a 0.01+ lead)
• Scores as shown at the time: 50+: 23% took off (1052) · 25–49: 24% took off (1416) · 10–24: 16% took off (3125) · under 10: 4% took off (18254)

**💥 Explosion model + alert scorecard**
🧠 **Explosion model** (explode = 25.0K+ players within 21 days of first reaching 600)
• Trained on 1063 young games, 32 of which exploded (3%). Only 646 of them (15 explosions) were first noticed while the bot was watching — the rest come from downloaded history, which only contains games that survived, so the test below uses the watched ones only.
• Honest test: accuracy **0.74** (likely between 0.61 and 0.85) · 0.5 = coin flip · top 10% picks came true **6%** of the time vs 2% for all · 646 predictions, each made by a model trained only on outcomes already known at the time
• ⚙️ Simple model kept: 0.74 vs 0.72 for boosted trees (trees better in 32% of resamples; they need 90%+ and a 0.01+ lead)
• Drivers that hold up when resampled: same-mechanic games that exploded in the month before (+), players the day after (+), growth from day 0 to day 1 (+), copies in the same mechanic in the 2 weeks before (−), game age when noticed (−), still climbing late on day 1 (+)

🎯 **Scorecard: how often signals were followed by an explosion**
• 🆕 crossed 2K: **82/1150** (7%) · 685 still in their 21-day window (37 already exploded)
• abroad: **74/723** (10%) · 456 still in their 21-day window (27 already exploded)
• 🚀 surge: **81/711** (11%) · 482 still in their 21-day window (39 already exploded)
• model < 50%: **11/508** (2%) · 427 still in their 21-day window (4 already exploded)
• 🧬 copy wave: **43/498** (9%) · 439 still in their 21-day window (28 already exploded)
• 💥 breakout: **64/257** (25%) · 101 still in their 21-day window (21 already exploded)
• 👀 early warning: **10/164** (6%) · 57 still in their 21-day window (1 already exploded)
• chart: **60/120** (50%) · 73 still in their 21-day window (38 already exploded)
• longterm: **6/74** (8%) · 39 still in their 21-day window (3 already exploded)
• studio: **5/52** (10%) · 45 still in their 21-day window (3 already exploded)
• 🔥 heat: **11/33** (33%) · 20 still in their 21-day window (3 already exploded)
• 🎯 prediction: **1/9** (11%) · 5 still in their 21-day window
• update: **5/8** (62%) · 1 still in their 21-day window (1 already exploded)
• model ≥ 50%: **2/8** (25%) · 6 still in their 21-day window
_Only signals whose 21 days are up are scored, so early wins don't flatter the rate._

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
⏳ A typical hit keeps half its peak players for **7 days** (2495 games that peaked while the bot was watching; 2049 have dropped below half so far)
By weekday hold in the weeks BEFORE the peak: average weekday hold **11d** (366) · holds weekday players well **8d** (433) · holds them poorly **5d** (105)
By mechanic: Battles / army **8d** (90) · Vehicles / riding **8d** (83) · Sports **8d** (58) · Roleplay / life **7d** (99)
By genre: Social **28d** (34) · Action **9d** (203) · Shopping **9d** (9) · Obby & Platformer **8d** (154)

**📏 Stickiness weights**
weekday hold 49% · players kept vs best week 25% · playtime per player 19% · session length 6% — learned from 4,749 game-weeks

📥 Past histories downloaded: **6,555** games (7,106 tried)