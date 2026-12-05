# Model check

_Model check · 2026-12-05_

**🧠 Algorithm mirror**
🧠 **Algorithm mirror: what Roblox is rewarding right now**
_Learned from which games Roblox promoted (chart entries, 50%+ growth) in the following week, after allowing for size, momentum and age. Only signals that keep their direction when the model is refitted on resampled games are listed as findings._
🟩🟩🟩 session length (+0.22)
🟥🟥🟥 revenue per player (-0.20) — fast-growing games are full of new players who haven't paid yet, so this mostly means "is growing", not that Roblox punishes monetisation
🟥🟥🟥🟥 favourite rate (-0.30)
▫️ Unclear this week (direction flips when resampled, or measured for too few games): new players reaching the next badge, like ratio, playtime per player per day, sessions per player per day, weekday hold vs a typical game
• Model for *enters a Roblox chart within 7 days* (3,882 game-days): Honest test: accuracy **0.78** (likely between 0.74 and 0.82) · 0.5 = coin flip · top 10% picks came true **17%** of the time vs 5% for all · 2,078 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Using **boosted trees**: 0.78 vs 0.74 for the simple model (trees better in 97% of resamples)
• Model for *players up 50%+ within 7 days* (4,667 game-days): Honest test: accuracy **0.89** (likely between 0.87 and 0.91) · 0.5 = coin flip · top 10% picks came true **62%** of the time vs 11% for all · 2,531 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.89 vs 0.89 for boosted trees (trees better in 65% of resamples; they need 90%+ and a 0.01+ lead)
🧪 Live check, enters a Roblox chart within 7 days: predictions the bot actually made scored 0.72; their top 10% were promoted 20% of the time vs 7% overall (54,080 predictions).
🧪 Live check, players up 50%+ within 7 days: predictions the bot actually made scored 0.84; their top 10% were promoted 44% of the time vs 8% overall (63,420 predictions).
_Correlation from public data, not Roblox's actual model. The live check is the number to trust: it scores predictions made before the outcome existed._

**⭐ Trend Score**
🚀 **Trend Score** — chance a young game at least doubles and passes 5,000 players within 2 weeks · now using: **learned**
• Starting formula vs real outcomes: accuracy **0.78** (likely 0.76–0.80) · its top 10% took off 24% of the time vs 7.8% for all · 17,097 snapshots over 27 days
• Learned model — Honest test: accuracy **0.81** (likely between 0.78 and 0.84) · 0.5 = coin flip · top 10% picks came true **32%** of the time vs 9% for all · 5,664 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.81 vs 0.80 for boosted trees (trees better in 10% of resamples; they need 90%+ and a 0.01+ lead)
• Scores as shown at the time: 50+: 23% took off (1025) · 25–49: 23% took off (1213) · 10–24: 15% took off (2302) · under 10: 4% took off (12557)

**💥 Explosion model + alert scorecard**
🧠 **Explosion model** (explode = 25.0K+ players within 21 days of first reaching 600)
• Trained on 838 young games, 24 of which exploded (3%). Only 423 of them (7 explosions) were first noticed while the bot was watching — the rest come from downloaded history, which only contains games that survived, so the test below uses the watched ones only.
• Honest test: too few explosions in the test window to score (7 of 423; needs 10+). Treat this model's picks as unproven.
• **Not used yet**: its picks stay off the board and out of alerts until it passes that test.
• Drivers that hold up when resampled: same-mechanic games that exploded in the month before (+), copies in the same mechanic in the 2 weeks before (−), players the day after (+), game age when noticed (−), growth from day 0 to day 1 (+), still climbing late on day 1 (+)

🎯 **Scorecard: how often signals were followed by an explosion**
• 🆕 crossed 2K: **63/787** (8%) · 715 still in their 21-day window (35 already exploded)
• abroad: **57/507** (11%) · 452 still in their 21-day window (30 already exploded)
• 🚀 surge: **62/477** (13%) · 483 still in their 21-day window (37 already exploded)
• model < 50%: **2/259** (1%) · 399 still in their 21-day window (8 already exploded)
• 🧬 copy wave: **27/246** (11%) · 417 still in their 21-day window (27 already exploded)
• 💥 breakout: **50/186** (27%) · 120 still in their 21-day window (23 already exploded)
• 👀 early warning: **6/129** (5%) · 54 still in their 21-day window (5 already exploded)
• chart: **48/91** (53%) · 69 still in their 21-day window (31 already exploded)
• longterm: **4/56** (7%) · 42 still in their 21-day window (4 already exploded)
• studio: **2/26** (8%) · 44 still in their 21-day window (2 already exploded)
• 🔥 heat: **8/25** (32%) · 15 still in their 21-day window (4 already exploded)
• 🎯 prediction: **1/9** (11%)
• update: **5/8** (62%) · 1 still in their 21-day window (1 already exploded)
• model ≥ 50%: **2/7** (29%) · 2 still in their 21-day window
_Only signals whose 21 days are up are scored, so early wins don't flatter the rate._

**🌱 Theme model**
🌱 **Theme model** (a small theme "breaks out" when, after 21+ calm days, 3+ of its games under 45 days old pass 2.0K players within 21 days; established themes with more than 2 hits aren't candidates)
• Trained on 8,478 calm theme-days from 1,855 themes; 185 (2.2%) were followed by a breakout.
• Honest test: not possible yet — it needs enough history to train only on outcomes that were already known (21-day outcomes).
• Biggest drivers: number of games (+), theme growth over 7 days (+), players across the theme (+), new games this week vs last week (−), YouTube Shorts mentions rising (+)

🔬 **Which indicators actually work** (0 theme breakouts tracked so far)
• No finished firings yet: 🧬 copy burst, 🐣 tiny-game burst, 🏢 3+ studios at once, ✏️ games renaming to it, 📈 theme doubled in a week, 📊 in the algorithm charts, 📺 Roblox YouTube buzz, 🎮 rising on Steam, 📚 Wikipedia spike, 🔥 YouTube trending, 🟣 Twitch top games, 🗓️ in season, 🔮 upcoming release/event, 🎬 YouTube Shorts buzz

**📈 Forecasts**
📈 Peak forecasts (made on day 5): typically off by **141%**; 44% within 2× of the real peak (270 games — only rises the bot watched from their start are checked)
   ↳ not proven enough to quote numbers (needs 30+ games with 60% within 2×): the bot says "big rise ahead / more growth / near its peak" instead
🧭 Breakout-start signal: followed by 2× players within 2 weeks **10%** of the time vs 13% for any young game (123 firings) · **alerts paused** until it beats that by 1.3× over 20+ firings
⏳ A typical hit keeps half its peak players for **7 days** (2063 games that peaked while the bot was watching; 1664 have dropped below half so far)
By weekday hold in the weeks BEFORE the peak: average weekday hold **10d** (287) · holds weekday players well **9d** (385) · holds them poorly **3d** (79)
By mechanic: Battles / army **8d** (82) · Fashion / makeup **8d** (11) · Roleplay / life **7d** (78) · Vehicles / riding **7d** (66)
By genre: Social **28d** (29) · Action **8d** (158) · Obby & Platformer **8d** (138) · Party & Casual **8d** (108)

**📏 Stickiness weights**
weekday hold 52% · playtime per player 21% · players kept vs best week 20% · session length 7% — learned from 3,174 game-weeks

📥 Past histories downloaded: **5,614** games (6,071 tried)