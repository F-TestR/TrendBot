# Model check

_Model check · 2026-12-02_

**🧠 Algorithm mirror**
🧠 **Algorithm mirror: what Roblox is rewarding right now**
_Learned from which games Roblox promoted (chart entries, 50%+ growth) in the following week, after allowing for size, momentum and age. Only signals that keep their direction when the model is refitted on resampled games are listed as findings._
🟩 like ratio (+0.08)
🟥🟥🟥🟥 favourite rate (-0.26)
▫️ Unclear this week (direction flips when resampled, or measured for too few games): session length, playtime per player per day, sessions per player per day, new players reaching the next badge, weekday hold vs a typical game, revenue per player
• Model for *enters a Roblox chart within 7 days* (4,094 game-days): Honest test: accuracy **0.75** (likely between 0.70 and 0.80) · 0.5 = coin flip · top 10% picks came true **17%** of the time vs 5% for all · 2,132 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Using **boosted trees**: 0.75 vs 0.68 for the simple model (trees better in 100% of resamples)
• Model for *players up 50%+ within 7 days* (4,822 game-days): Honest test: accuracy **0.87** (likely between 0.84 and 0.89) · 0.5 = coin flip · top 10% picks came true **62%** of the time vs 12% for all · 2,538 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.87 vs 0.88 for boosted trees (trees better in 76% of resamples; they need 90%+ and a 0.01+ lead)
🧪 Live check, enters a Roblox chart within 7 days: predictions the bot actually made scored 0.71; their top 10% were promoted 19% of the time vs 6% overall (54,955 predictions).
🧪 Live check, players up 50%+ within 7 days: predictions the bot actually made scored 0.83; their top 10% were promoted 42% of the time vs 8% overall (64,357 predictions).
_Correlation from public data, not Roblox's actual model. The live check is the number to trust: it scores predictions made before the outcome existed._

**⭐ Trend Score**
🚀 **Trend Score** — chance a young game at least doubles and passes 5,000 players within 2 weeks · now using: **learned**
• Starting formula vs real outcomes: accuracy **0.78** (likely 0.76–0.80) · its top 10% took off 23% of the time vs 7.5% for all · 14,960 snapshots over 24 days
• Learned model — Honest test: accuracy **0.81** (likely between 0.78 and 0.84) · 0.5 = coin flip · top 10% picks came true **28%** of the time vs 8% for all · 3,527 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.81 vs 0.80 for boosted trees (trees better in 20% of resamples; they need 90%+ and a 0.01+ lead)
• Scores as shown at the time: 50+: 23% took off (1003) · 25–49: 22% took off (1096) · 10–24: 15% took off (1951) · under 10: 3% took off (10910)

**💥 Explosion model + alert scorecard**
🧠 **Explosion model** (explode = 25.0K+ players within 21 days of first reaching 600)
• Trained on 752 young games, 24 of which exploded (3%). Only 337 of them (7 explosions) were first noticed while the bot was watching — the rest come from downloaded history, which only contains games that survived, so the test below uses the watched ones only.
• Honest test: too few explosions in the test window to score (7 of 337; needs 10+). Treat this model's picks as unproven.
• **Not used yet**: its picks stay off the board and out of alerts until it passes that test.
• Drivers that hold up when resampled: same-mechanic games that exploded in the month before (+), copies in the same mechanic in the 2 weeks before (−), players the day after (+), game age when noticed (−), growth from day 0 to day 1 (+), still climbing late on day 1 (+)

🎯 **Scorecard: how often signals were followed by an explosion**
• 🆕 crossed 2K: **55/680** (8%) · 689 still in their 21-day window (31 already exploded)
• abroad: **52/440** (12%) · 455 still in their 21-day window (28 already exploded)
• 🚀 surge: **54/392** (14%) · 476 still in their 21-day window (33 already exploded)
• 🧬 copy wave: **20/181** (11%) · 434 still in their 21-day window (27 already exploded)
• model < 50%: **1/169** (1%) · 438 still in their 21-day window (8 already exploded)
• 💥 breakout: **45/167** (27%) · 119 still in their 21-day window (23 already exploded)
• 👀 early warning: **6/118** (5%) · 59 still in their 21-day window (4 already exploded)
• chart: **38/78** (49%) · 69 still in their 21-day window (31 already exploded)
• longterm: **3/50** (6%) · 38 still in their 21-day window (3 already exploded)
• 🔥 heat: **6/20** (30%) · 18 still in their 21-day window (5 already exploded)
• studio: **2/19** (11%) · 44 still in their 21-day window (2 already exploded)
• 🎯 prediction: **1/9** (11%)
• update: **5/8** (62%)
• model ≥ 50%: **2/7** (29%) · 2 still in their 21-day window
_Only signals whose 21 days are up are scored, so early wins don't flatter the rate._

**🌱 Theme model**
🌱 **Theme model** (a small theme "breaks out" when, after 21+ calm days, 3+ of its games under 45 days old pass 2.0K players within 21 days; established themes with more than 2 hits aren't candidates)
• Trained on 7,304 calm theme-days from 1,759 themes; 160 (2.2%) were followed by a breakout.
• Honest test: not possible yet — it needs enough history to train only on outcomes that were already known (21-day outcomes).
• Biggest drivers: number of games (+), theme growth over 7 days (+), players across the theme (+), new games this week vs last week (−), YouTube Shorts mentions rising (+)

🔬 **Which indicators actually work** (0 theme breakouts tracked so far)
• No finished firings yet: 🧬 copy burst, 🐣 tiny-game burst, 🏢 3+ studios at once, ✏️ games renaming to it, 📈 theme doubled in a week, 📊 in the algorithm charts, 📺 Roblox YouTube buzz, 🎮 rising on Steam, 📚 Wikipedia spike, 🔥 YouTube trending, 🟣 Twitch top games, 🗓️ in season, 🔮 upcoming release/event, 🎬 YouTube Shorts buzz

**📈 Forecasts**
📈 Peak forecasts (made on day 5): typically off by **141%**; 44% within 2× of the real peak (270 games — only rises the bot watched from their start are checked)
   ↳ not proven enough to quote numbers (needs 30+ games with 60% within 2×): the bot says "big rise ahead / more growth / near its peak" instead
🧭 Breakout-start signal: followed by 2× players within 2 weeks **10%** of the time vs 13% for any young game (123 firings) · **alerts paused** until it beats that by 1.3× over 20+ firings
⏳ A typical hit keeps half its peak players for **8 days** (1886 games that peaked while the bot was watching; 1290 have dropped below half so far)
By weekday hold in the weeks BEFORE the peak: average weekday hold **14d** (260) · holds weekday players well **11d** (352) · holds them poorly **4d** (74)
By mechanic: Battles / army **9d** (72) · Vehicles / riding **8d** (64) · Sports **8d** (45) · Roleplay / life **7d** (75)
By genre: Social **31d** (28) · Action **10d** (144) · Shooter **10d** (63) · Obby & Platformer **9d** (134)

**📏 Stickiness weights**
weekday hold 56% · playtime per player 23% · players kept vs best week 13% · session length 8% — learned from 1,588 game-weeks

📥 Past histories downloaded: **5,452** games (5,905 tried)