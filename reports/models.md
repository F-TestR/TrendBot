# Model check

_Model check · 2026-12-25_

**🧠 Algorithm mirror**
🧠 **Algorithm mirror: what Roblox is rewarding right now**
_Learned from which games Roblox promoted (chart entries, 50%+ growth) in the following week, after allowing for size, momentum and age. Only signals that keep their direction when the model is refitted on resampled games are listed as findings._
🟥🟥🟥🟥 revenue per player (-0.33) — fast-growing games are full of new players who haven't paid yet, so this mostly means "is growing", not that Roblox punishes monetisation
▫️ Unclear this week (direction flips when resampled, or measured for too few games): like ratio, session length, weekday hold vs a typical game, sessions per player per day, new players reaching the next badge, playtime per player per day, favourite rate
• Model for *enters a Roblox chart within 7 days* (3,547 game-days): Honest test: accuracy **0.75** (likely between 0.71 and 0.79) · 0.5 = coin flip · top 10% picks came true **22%** of the time vs 6% for all · 1,987 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.75 vs 0.77 for boosted trees (trees better in 80% of resamples; they need 90%+ and a 0.01+ lead)
• Model for *players up 50%+ within 7 days* (4,251 game-days): Honest test: accuracy **0.85** (likely between 0.82 and 0.87) · 0.5 = coin flip · top 10% picks came true **65%** of the time vs 14% for all · 2,342 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.85 vs 0.85 for boosted trees (trees better in 52% of resamples; they need 90%+ and a 0.01+ lead)
🧪 Live check, enters a Roblox chart within 7 days: predictions the bot actually made scored 0.76; their top 10% were promoted 27% of the time vs 8% overall (48,079 predictions).
🧪 Live check, players up 50%+ within 7 days: predictions the bot actually made scored 0.84; their top 10% were promoted 51% of the time vs 10% overall (56,692 predictions).
_Correlation from public data, not Roblox's actual model. The live check is the number to trust: it scores predictions made before the outcome existed._

**⭐ Trend Score**
🚀 **Trend Score** — chance a young game at least doubles and passes 5,000 players within 2 weeks · now using: **learned**
• Starting formula vs real outcomes: accuracy **0.74** (likely 0.72–0.75) · its top 10% took off 24% of the time vs 8.4% for all · 31,125 snapshots over 46 days
• Learned model — Honest test: accuracy **0.78** (likely between 0.76 and 0.80) · 0.5 = coin flip · top 10% picks came true **32%** of the time vs 9% for all · 18,999 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.78 vs 0.78 for boosted trees (trees better in 44% of resamples; they need 90%+ and a 0.01+ lead)
• Calibration check on 1,200 newer predictions (correction: S-curve): said 60% → 57% took off (7) · said 33% → 41% took off (96) · said 16% → 30% took off (281) · said 5% → 10% took off (816)
• Scores as shown at the time (last 60 days, all scoring methods): 50+: 24% took off (1109) · 25–49: 27% took off (1934) · 10–24: 18% took off (4318) · under 10: 5% took off (23764)
• Scores made by the current method (since 2026-12-17) are checked once they're 14 days old

**💥 Explosion model + alert scorecard**
🧠 **Explosion model** (explode = 25.0K+ players within 21 days of first reaching 600)
• Trained on 1243 young games, 37 of which exploded (3%). Only 826 of them (20 explosions) were first noticed while the bot was watching — the rest come from downloaded history, which only contains games that survived, so the test below uses the watched ones only.
• Honest test: accuracy **0.72** (likely between 0.65 and 0.81) · 0.5 = coin flip · top 10% picks came true **6%** of the time vs 2% for all · 826 predictions, each made by a model trained only on outcomes already known at the time
• ⚙️ Simple model kept: 0.72 vs 0.71 for boosted trees (trees better in 39% of resamples; they need 90%+ and a 0.01+ lead)
• Drivers that hold up when resampled: same-mechanic games that exploded in the month before (+), players the day after (+), copies in the same mechanic in the 2 weeks before (−), growth from day 0 to day 1 (+), visits gained on day 1 (−), game age when noticed (−)

🎯 **Scorecard: how often signals were followed by an explosion**
• 🆕 crossed 2K: **105/1406** (7%) · 814 still in their 21-day window (37 already exploded)
• abroad: **89/915** (10%) · 471 still in their 21-day window (34 already exploded)
• 🚀 surge: **104/887** (12%) · 577 still in their 21-day window (40 already exploded)
• 🧬 copy wave: **56/627** (9%) · 554 still in their 21-day window (27 already exploded)
• model < 50%: **13/613** (2%) · 439 still in their 21-day window (8 already exploded)
• 💥 breakout: **74/288** (26%) · 183 still in their 21-day window (33 already exploded)
• 👀 early warning: **11/179** (6%) · 74 still in their 21-day window (3 already exploded)
• chart: **79/154** (51%) · 74 still in their 21-day window (36 already exploded)
• longterm: **9/98** (9%) · 27 still in their 21-day window (1 already exploded)
• studio: **6/66** (9%) · 53 still in their 21-day window (3 already exploded)
• 🔥 heat: **12/38** (32%) · 23 still in their 21-day window (4 already exploded)
• update: **6/9** (67%)
• 🎯 prediction: **1/9** (11%) · 7 still in their 21-day window
• model ≥ 50%: **2/9** (22%) · 8 still in their 21-day window
_Only signals whose 21 days are up are scored, so early wins don't flatter the rate._

**🧮 Combined alert chance**
🧮 **Combined alert chance** — one chance per game of reaching 25,000+ players within 21 days, learned from which alerts fired for it together
• Learned from 6,436 finished game-days (1,987 games, 582 explosions)
• Honest test: accuracy **0.73** (likely between 0.69 and 0.77) · 0.5 = coin flip · top 10% picks came true **36%** of the time vs 8% for all · 3,018 predictions, each made by a model trained only on outcomes already known at the time
• Old rule (each alert type's rate, assumed independent) on the same predictions: **0.72**; the learned chance is better in 66% of resamples
• **Not used**: the queue keeps the old rule until the learned chance beats it in 90%+ of resamples by 0.01+ and scores 0.60+
• Calibration check on 1,208 newer predictions (correction: none): said 62% → 70% exploded (23) · said 35% → 37% exploded (76) · said 15% → 11% exploded (282) · said 4% → 3% exploded (827)
• Pairs of alerts seen together (30+ times): chart entry + crossed 2K **72%** (60) · chart entry + copy wave **68%** (76) · chart entry + abroad **61%** (95) · chart entry + breakout **61%** (105) · chart entry + surge **60%** (205) · heat + surge **47%** (60)

**🌱 Theme model**
🌱 **Theme model** (a small theme "breaks out" when, after 21+ calm days, 3+ of its games under 45 days old pass 2.0K players within 21 days; established themes with more than 2 hits aren't candidates)
• Trained on 18,739 calm theme-days from 2,422 themes; 460 (2.5%) were followed by a breakout.
• Honest test: accuracy **0.73** (likely between 0.68 and 0.78) · 0.5 = coin flip · top 10% picks came true **14%** of the time vs 4% for all · 4,975 predictions, each made by a model trained only on outcomes already known at the time
• ⚙️ Simple model kept: 0.73 vs 0.72 for boosted trees (trees better in 23% of resamples; they need 90%+ and a 0.01+ lead)
• Biggest drivers: number of games (+), new games this week vs last week (−), Roblox YouTube mentions (+), players across the theme (+), new games this week (+)

🔬 **Which indicators actually work** (0 theme breakouts tracked so far)
• Too few firings to judge (under 8): 📊 in the algorithm charts (0/1), 📚 Wikipedia spike (0/1)
• No finished firings yet: 🧬 copy burst, 🐣 tiny-game burst, 🏢 3+ studios at once, ✏️ games renaming to it, 📈 theme doubled in a week, 📺 Roblox YouTube buzz, 🎮 rising on Steam, 🔥 YouTube trending, 🟣 Twitch top games, 🗓️ in season, 🔮 upcoming release/event, 🎬 YouTube Shorts buzz

**📈 Forecasts**
📈 Peak forecasts (made on day 5): typically off by **123%**; 44% within 2× of the real peak (578 games — only rises the bot watched from their start are checked)
   ↳ not proven enough to quote numbers (needs 30+ games with 60% within 2×): the bot says "big rise ahead / more growth / near its peak" instead
🧭 Breakout-start signal: followed by 2× players within 2 weeks **9%** of the time vs 16% for any young game (166 firings) · **alerts paused** until it beats that by 1.3× over 20+ firings
⏳ A typical hit keeps half its peak players for **7 days** (2686 games that peaked while the bot was watching; 2139 have dropped below half so far)
By weekday hold in the weeks BEFORE the peak: average weekday hold **10d** (359) · holds weekday players well **9d** (468) · holds them poorly **6d** (128)
By mechanic: Sports **9d** (62) · Battles / army **8d** (96) · Vehicles / riding **8d** (90) · Roleplay / life **7d** (100)
By genre: Social **30d** (25) · Shopping **23d** (8) · Entertainment **15d** (11) · Action **9d** (217)

**📏 Stickiness weights**
weekday hold 53% · players kept vs best week 22% · playtime per player 21% · session length 4% — learned from 8,152 game-weeks

📥 Past histories downloaded: **6,818** games (7,687 tried)