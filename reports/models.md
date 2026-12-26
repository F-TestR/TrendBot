# Model check

_Model check · 2026-12-26_

**🧠 Algorithm mirror**
🧠 **Algorithm mirror: what Roblox is rewarding right now**
_Learned from which games Roblox promoted (chart entries, 50%+ growth) in the following week, after allowing for size, momentum and age. Only signals that keep their direction when the model is refitted on resampled games are listed as findings._
🟩🟩🟩🟩 weekday hold vs a typical game (+0.13) — games that keep a steady crowd all week rarely jump 50% in a week, so this mostly means "already settled", not that Roblox punishes retention
▫️ Unclear this week (direction flips when resampled, or measured for too few games): session length, like ratio, sessions per player per day, new players reaching the next badge, playtime per player per day, favourite rate, revenue per player
• Model for *enters a Roblox chart within 7 days* (3,632 game-days): Honest test: accuracy **0.75** (likely between 0.70 and 0.79) · 0.5 = coin flip · top 10% picks came true **20%** of the time vs 5% for all · 2,059 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.75 vs 0.77 for boosted trees (trees better in 80% of resamples; they need 90%+ and a 0.01+ lead)
• Model for *players up 50%+ within 7 days* (4,341 game-days): Honest test: accuracy **0.86** (likely between 0.84 and 0.88) · 0.5 = coin flip · top 10% picks came true **68%** of the time vs 16% for all · 2,419 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Using **boosted trees**: 0.86 vs 0.85 for the simple model (trees better in 94% of resamples)
🧪 Live check, enters a Roblox chart within 7 days: predictions the bot actually made scored 0.76; their top 10% were promoted 28% of the time vs 8% overall (47,999 predictions).
🧪 Live check, players up 50%+ within 7 days: predictions the bot actually made scored 0.84; their top 10% were promoted 51% of the time vs 10% overall (56,604 predictions).
_Correlation from public data, not Roblox's actual model. The live check is the number to trust: it scores predictions made before the outcome existed._

**⭐ Trend Score**
🚀 **Trend Score** — chance a young game at least doubles and passes 5,000 players within 2 weeks · now using: **learned**
• Starting formula vs real outcomes: accuracy **0.74** (likely 0.72–0.75) · its top 10% took off 24% of the time vs 8.4% for all · 31,774 snapshots over 47 days
• Learned model — Honest test: accuracy **0.78** (likely between 0.75 and 0.80) · 0.5 = coin flip · top 10% picks came true **32%** of the time vs 9% for all · 19,648 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.78 vs 0.78 for boosted trees (trees better in 67% of resamples; they need 90%+ and a 0.01+ lead)
• Calibration check on 1,200 newer predictions (correction: S-curve): said 53% → 50% took off (4) · said 33% → 47% took off (129) · said 15% → 19% took off (401) · said 7% → 5% took off (666)
• Scores as shown at the time (last 60 days, all scoring methods): 50+: 23% took off (1095) · 25–49: 27% took off (1949) · 10–24: 18% took off (4383) · under 10: 5% took off (23780)
• Scores made by the current method (since 2026-12-17) are checked once they're 14 days old

**💥 Explosion model + alert scorecard**
🧠 **Explosion model** (explode = 25.0K+ players within 21 days of first reaching 600)
• Trained on 1280 young games, 38 of which exploded (3%). Only 863 of them (21 explosions) were first noticed while the bot was watching — the rest come from downloaded history, which only contains games that survived, so the test below uses the watched ones only.
• Honest test: accuracy **0.70** (likely between 0.61 and 0.80) · 0.5 = coin flip · top 10% picks came true **7%** of the time vs 2% for all · 863 predictions, each made by a model trained only on outcomes already known at the time
• ⚙️ Simple model kept: 0.70 vs 0.69 for boosted trees (trees better in 34% of resamples; they need 90%+ and a 0.01+ lead)
• Drivers that hold up when resampled: same-mechanic games that exploded in the month before (+), players the day after (+), growth from day 0 to day 1 (+), game age when noticed (−), still climbing late on day 1 (+)

🎯 **Scorecard: how often signals were followed by an explosion**
• 🆕 crossed 2K: **110/1462** (8%) · 804 still in their 21-day window (34 already exploded)
• abroad: **92/950** (10%) · 458 still in their 21-day window (31 already exploded)
• 🚀 surge: **111/935** (12%) · 555 still in their 21-day window (35 already exploded)
• 🧬 copy wave: **58/644** (9%) · 564 still in their 21-day window (25 already exploded)
• model < 50%: **13/620** (2%) · 433 still in their 21-day window (8 already exploded)
• 💥 breakout: **77/296** (26%) · 182 still in their 21-day window (32 already exploded)
• 👀 early warning: **11/182** (6%) · 76 still in their 21-day window (3 already exploded)
• chart: **83/160** (52%) · 72 still in their 21-day window (33 already exploded)
• longterm: **9/98** (9%) · 27 still in their 21-day window (1 already exploded)
• studio: **7/68** (10%) · 55 still in their 21-day window (2 already exploded)
• 🔥 heat: **13/39** (33%) · 23 still in their 21-day window (3 already exploded)
• update: **6/9** (67%)
• 🎯 prediction: **1/9** (11%) · 7 still in their 21-day window
• model ≥ 50%: **2/9** (22%) · 8 still in their 21-day window
_Only signals whose 21 days are up are scored, so early wins don't flatter the rate._

**🧮 Combined alert chance**
🧮 **Combined alert chance** — one chance per game of reaching 25,000+ players within 21 days, learned from which alerts fired for it together
• Learned from 6,642 finished game-days (2,056 games, 607 explosions)
• Honest test: accuracy **0.73** (likely between 0.69 and 0.78) · 0.5 = coin flip · top 10% picks came true **35%** of the time vs 8% for all · 3,224 predictions, each made by a model trained only on outcomes already known at the time
• Old rule (each alert type's rate, assumed independent) on the same predictions: **0.72**; the learned chance is better in 66% of resamples
• **Not used**: the queue keeps the old rule until the learned chance beats it in 90%+ of resamples by 0.01+ and scores 0.60+
• Calibration check on 1,290 newer predictions (correction: none): said 62% → 67% exploded (30) · said 35% → 37% exploded (84) · said 15% → 13% exploded (301) · said 4% → 3% exploded (875)
• Pairs of alerts seen together (30+ times): chart entry + crossed 2K **71%** (63) · chart entry + copy wave **69%** (83) · chart entry + breakout **61%** (110) · chart entry + abroad **60%** (98) · chart entry + surge **59%** (216) · heat + surge **48%** (61)

**🌱 Theme model**
🌱 **Theme model** (a small theme "breaks out" when, after 21+ calm days, 3+ of its games under 45 days old pass 2.0K players within 21 days; established themes with more than 2 hits aren't candidates)
• Trained on 19,732 calm theme-days from 2,461 themes; 502 (2.5%) were followed by a breakout.
• Honest test: accuracy **0.75** (likely between 0.71 and 0.80) · 0.5 = coin flip · top 10% picks came true **15%** of the time vs 4% for all · 5,968 predictions, each made by a model trained only on outcomes already known at the time
• ⚙️ Simple model kept: 0.75 vs 0.72 for boosted trees (trees better in 5% of resamples; they need 90%+ and a 0.01+ lead)
• Biggest drivers: number of games (+), new games this week vs last week (−), Roblox YouTube mentions (+), players across the theme (+), new games this week (+)

🔬 **Which indicators actually work** (0 theme breakouts tracked so far)
• Too few firings to judge (under 8): 📊 in the algorithm charts (0/1), 📚 Wikipedia spike (0/1)
• No finished firings yet: 🧬 copy burst, 🐣 tiny-game burst, 🏢 3+ studios at once, ✏️ games renaming to it, 📈 theme doubled in a week, 📺 Roblox YouTube buzz, 🎮 rising on Steam, 🔥 YouTube trending, 🟣 Twitch top games, 🗓️ in season, 🔮 upcoming release/event, 🎬 YouTube Shorts buzz

**📈 Forecasts**
📈 Peak forecasts (made on day 5): typically off by **123%**; 44% within 2× of the real peak (578 games — only rises the bot watched from their start are checked)
   ↳ not proven enough to quote numbers (needs 30+ games with 60% within 2×): the bot says "big rise ahead / more growth / near its peak" instead
🧭 Breakout-start signal: followed by 2× players within 2 weeks **9%** of the time vs 16% for any young game (166 firings) · **alerts paused** until it beats that by 1.3× over 20+ firings
⏳ A typical hit keeps half its peak players for **7 days** (2864 games that peaked while the bot was watching; 2154 have dropped below half so far)
By weekday hold in the weeks BEFORE the peak: average weekday hold **10d** (384) · holds weekday players well **9d** (511) · holds them poorly **6d** (140)
By mechanic: Sports **10d** (66) · Battles / army **8d** (105) · Vehicles / riding **8d** (91) · Tower defense **8d** (38)
By genre: Social **31d** (28) · Shopping **23d** (8) · Entertainment **15d** (14) · Action **9d** (228)

**📏 Stickiness weights**
weekday hold 53% · players kept vs best week 22% · playtime per player 21% · session length 4% — learned from 8,152 game-weeks

📥 Past histories downloaded: **6,818** games (7,755 tried)