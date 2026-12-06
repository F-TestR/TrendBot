# Model check

_Model check · 2026-12-06_

**🧠 Algorithm mirror**
🧠 **Algorithm mirror: what Roblox is rewarding right now**
_Learned from which games Roblox promoted (chart entries, 50%+ growth) in the following week, after allowing for size, momentum and age. Only signals that keep their direction when the model is refitted on resampled games are listed as findings._
🟩🟩🟩 session length (+0.17)
🟥🟥🟥 favourite rate (-0.17)
🟥🟥🟥🟥 revenue per player (-0.23) — fast-growing games are full of new players who haven't paid yet, so this mostly means "is growing", not that Roblox punishes monetisation
▫️ Unclear this week (direction flips when resampled, or measured for too few games): playtime per player per day, like ratio, new players reaching the next badge, weekday hold vs a typical game, sessions per player per day
• Model for *enters a Roblox chart within 7 days* (3,930 game-days): Honest test: accuracy **0.75** (likely between 0.70 and 0.80) · 0.5 = coin flip · top 10% picks came true **17%** of the time vs 5% for all · 2,117 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Using **boosted trees**: 0.75 vs 0.67 for the simple model (trees better in 100% of resamples)
• Model for *players up 50%+ within 7 days* (4,701 game-days): Honest test: accuracy **0.86** (likely between 0.83 and 0.89) · 0.5 = coin flip · top 10% picks came true **57%** of the time vs 11% for all · 2,579 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.86 vs 0.86 for boosted trees (trees better in 54% of resamples; they need 90%+ and a 0.01+ lead)
🧪 Live check, enters a Roblox chart within 7 days: predictions the bot actually made scored 0.72; their top 10% were promoted 20% of the time vs 7% overall (53,730 predictions).
🧪 Live check, players up 50%+ within 7 days: predictions the bot actually made scored 0.84; their top 10% were promoted 44% of the time vs 8% overall (63,065 predictions).
_Correlation from public data, not Roblox's actual model. The live check is the number to trust: it scores predictions made before the outcome existed._

**⭐ Trend Score**
🚀 **Trend Score** — chance a young game at least doubles and passes 5,000 players within 2 weeks · now using: **learned**
• Starting formula vs real outcomes: accuracy **0.78** (likely 0.76–0.79) · its top 10% took off 24% of the time vs 7.7% for all · 17,791 snapshots over 28 days
• Learned model — Honest test: accuracy **0.81** (likely between 0.78 and 0.83) · 0.5 = coin flip · top 10% picks came true **31%** of the time vs 8% for all · 6,358 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.81 vs 0.80 for boosted trees (trees better in 30% of resamples; they need 90%+ and a 0.01+ lead)
• Scores as shown at the time: 50+: 23% took off (1027) · 25–49: 23% took off (1244) · 10–24: 15% took off (2391) · under 10: 4% took off (13129)

**💥 Explosion model + alert scorecard**
🧠 **Explosion model** (explode = 25.0K+ players within 21 days of first reaching 600)
• Trained on 891 young games, 24 of which exploded (3%). Only 474 of them (7 explosions) were first noticed while the bot was watching — the rest come from downloaded history, which only contains games that survived, so the test below uses the watched ones only.
• Honest test: too few explosions in the test window to score (7 of 474; needs 10+). Treat this model's picks as unproven.
• **Not used yet**: its picks stay off the board and out of alerts until it passes that test.
• Drivers that hold up when resampled: same-mechanic games that exploded in the month before (+), copies in the same mechanic in the 2 weeks before (−), players the day after (+), game age when noticed (−), still climbing late on day 1 (+), growth from day 0 to day 1 (+)

🎯 **Scorecard: how often signals were followed by an explosion**
• 🆕 crossed 2K: **64/868** (7%) · 680 still in their 21-day window (36 already exploded)
• abroad: **60/526** (11%) · 447 still in their 21-day window (29 already exploded)
• 🚀 surge: **64/522** (12%) · 467 still in their 21-day window (37 already exploded)
• model < 50%: **2/292** (1%) · 397 still in their 21-day window (8 already exploded)
• 🧬 copy wave: **29/275** (11%) · 415 still in their 21-day window (27 already exploded)
• 💥 breakout: **52/208** (25%) · 104 still in their 21-day window (23 already exploded)
• 👀 early warning: **6/133** (5%) · 52 still in their 21-day window (5 already exploded)
• chart: **50/93** (54%) · 70 still in their 21-day window (31 already exploded)
• longterm: **4/56** (7%) · 42 still in their 21-day window (4 already exploded)
• studio: **2/28** (7%) · 43 still in their 21-day window (3 already exploded)
• 🔥 heat: **8/26** (31%) · 14 still in their 21-day window (5 already exploded)
• 🎯 prediction: **1/9** (11%)
• update: **5/8** (62%) · 1 still in their 21-day window (1 already exploded)
• model ≥ 50%: **2/7** (29%) · 3 still in their 21-day window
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
⏳ A typical hit keeps half its peak players for **7 days** (2069 games that peaked while the bot was watching; 1680 have dropped below half so far)
By weekday hold in the weeks BEFORE the peak: average weekday hold **10d** (286) · holds weekday players well **9d** (381) · holds them poorly **3d** (79)
By mechanic: Battles / army **8d** (82) · Fashion / makeup **8d** (11) · Roleplay / life **7d** (78) · Vehicles / riding **7d** (66)
By genre: Social **30d** (29) · Obby & Platformer **9d** (140) · Action **8d** (159) · Party & Casual **8d** (108)

**📏 Stickiness weights**
weekday hold 52% · playtime per player 21% · players kept vs best week 20% · session length 7% — learned from 3,174 game-weeks

📥 Past histories downloaded: **5,697** games (6,167 tried)