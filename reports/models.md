# Model check

_Model check · 2026-12-03_

**🧠 Algorithm mirror**
🧠 **Algorithm mirror: what Roblox is rewarding right now**
_Learned from which games Roblox promoted (chart entries, 50%+ growth) in the following week, after allowing for size, momentum and age. Only signals that keep their direction when the model is refitted on resampled games are listed as findings._
🟩🟩 like ratio (+0.15)
🟥🟥 favourite rate (-0.21)
🟥🟥🟥🟥 revenue per player (-0.35) — fast-growing games are full of new players who haven't paid yet, so this mostly means "is growing", not that Roblox punishes monetisation
▫️ Unclear this week (direction flips when resampled, or measured for too few games): playtime per player per day, weekday hold vs a typical game, sessions per player per day, session length, new players reaching the next badge
• Model for *enters a Roblox chart within 7 days* (4,023 game-days): Honest test: accuracy **0.79** (likely between 0.74 and 0.82) · 0.5 = coin flip · top 10% picks came true **22%** of the time vs 5% for all · 2,150 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Using **boosted trees**: 0.79 vs 0.75 for the simple model (trees better in 97% of resamples)
• Model for *players up 50%+ within 7 days* (4,770 game-days): Honest test: accuracy **0.90** (likely between 0.88 and 0.92) · 0.5 = coin flip · top 10% picks came true **67%** of the time vs 12% for all · 2,564 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.90 vs 0.89 for boosted trees (trees better in 16% of resamples; they need 90%+ and a 0.01+ lead)
🧪 Live check, enters a Roblox chart within 7 days: predictions the bot actually made scored 0.71; their top 10% were promoted 19% of the time vs 6% overall (54,838 predictions).
🧪 Live check, players up 50%+ within 7 days: predictions the bot actually made scored 0.83; their top 10% were promoted 43% of the time vs 8% overall (64,228 predictions).
_Correlation from public data, not Roblox's actual model. The live check is the number to trust: it scores predictions made before the outcome existed._

**⭐ Trend Score**
🚀 **Trend Score** — chance a young game at least doubles and passes 5,000 players within 2 weeks · now using: **learned**
• Starting formula vs real outcomes: accuracy **0.78** (likely 0.76–0.80) · its top 10% took off 24% of the time vs 7.6% for all · 15,686 snapshots over 25 days
• Learned model — Honest test: accuracy **0.81** (likely between 0.78 and 0.85) · 0.5 = coin flip · top 10% picks came true **30%** of the time vs 8% for all · 4,253 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.81 vs 0.81 for boosted trees (trees better in 26% of resamples; they need 90%+ and a 0.01+ lead)
• Scores as shown at the time: 50+: 23% took off (1010) · 25–49: 23% took off (1150) · 10–24: 15% took off (2083) · under 10: 3% took off (11443)

**💥 Explosion model + alert scorecard**
🧠 **Explosion model** (explode = 25.0K+ players within 21 days of first reaching 600)
• Trained on 776 young games, 24 of which exploded (3%). Only 361 of them (7 explosions) were first noticed while the bot was watching — the rest come from downloaded history, which only contains games that survived, so the test below uses the watched ones only.
• Honest test: too few explosions in the test window to score (7 of 361; needs 10+). Treat this model's picks as unproven.
• **Not used yet**: its picks stay off the board and out of alerts until it passes that test.
• Drivers that hold up when resampled: same-mechanic games that exploded in the month before (+), copies in the same mechanic in the 2 weeks before (−), players the day after (+), growth from day 0 to day 1 (+), game age when noticed (−), still climbing late on day 1 (+)

🎯 **Scorecard: how often signals were followed by an explosion**
• 🆕 crossed 2K: **55/709** (8%) · 697 still in their 21-day window (33 already exploded)
• abroad: **53/455** (12%) · 460 still in their 21-day window (28 already exploded)
• 🚀 surge: **56/420** (13%) · 467 still in their 21-day window (33 already exploded)
• 🧬 copy wave: **21/200** (10%) · 427 still in their 21-day window (28 already exploded)
• model < 50%: **2/190** (1%) · 423 still in their 21-day window (7 already exploded)
• 💥 breakout: **46/171** (27%) · 117 still in their 21-day window (22 already exploded)
• 👀 early warning: **6/122** (5%) · 57 still in their 21-day window (4 already exploded)
• chart: **41/82** (50%) · 72 still in their 21-day window (30 already exploded)
• longterm: **3/50** (6%) · 48 still in their 21-day window (3 already exploded)
• 🔥 heat: **7/21** (33%) · 17 still in their 21-day window (4 already exploded)
• studio: **2/19** (11%) · 47 still in their 21-day window (2 already exploded)
• 🎯 prediction: **1/9** (11%)
• update: **5/8** (62%) · 1 still in their 21-day window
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
⏳ A typical hit keeps half its peak players for **8 days** (1967 games that peaked while the bot was watching; 1458 have dropped below half so far)
By weekday hold in the weeks BEFORE the peak: average weekday hold **12d** (280) · holds weekday players well **10d** (368) · holds them poorly **4d** (78)
By mechanic: Battles / army **8d** (79) · Vehicles / riding **8d** (66) · RNG / gacha / luck **8d** (48) · Sports **8d** (45)
By genre: Social **31d** (30) · Action **9d** (151) · Obby & Platformer **9d** (140) · Party & Casual **9d** (108)

**📏 Stickiness weights**
weekday hold 56% · playtime per player 23% · players kept vs best week 13% · session length 8% — learned from 1,588 game-weeks

📥 Past histories downloaded: **5,476** games (5,930 tried)