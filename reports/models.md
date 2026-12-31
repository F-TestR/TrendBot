# Model check

_Model check · 2026-12-31_

**🧠 Algorithm mirror**
🧠 **Algorithm mirror: what Roblox is rewarding right now**
_Learned from which games Roblox promoted (chart entries, 50%+ growth) in the following week, after allowing for size, momentum and age. Only signals that keep their direction when the model is refitted on resampled games are listed as findings._
🟩🟩 session length (+0.12)
🟥🟥🟥🟥 revenue per player (-0.27) — fast-growing games are full of new players who haven't paid yet, so this mostly means "is growing", not that Roblox punishes monetisation
▫️ Unclear this week (direction flips when resampled, or measured for too few games): new players reaching the next badge, like ratio, sessions per player per day, playtime per player per day, weekday hold vs a typical game, favourite rate
• Model for *enters a Roblox chart within 7 days* (3,753 game-days): Honest test: accuracy **0.80** (likely between 0.76 and 0.84) · 0.5 = coin flip · top 10% picks came true **25%** of the time vs 5% for all · 2,165 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Using **boosted trees**: 0.80 vs 0.70 for the simple model (trees better in 100% of resamples)
• Model for *players up 50%+ within 7 days* (4,575 game-days): Honest test: accuracy **0.83** (likely between 0.80 and 0.86) · 0.5 = coin flip · top 10% picks came true **65%** of the time vs 15% for all · 2,641 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.83 vs 0.83 for boosted trees (trees better in 54% of resamples; they need 90%+ and a 0.01+ lead)
🧪 Live check, enters a Roblox chart within 7 days: predictions the bot actually made scored 0.76; their top 10% were promoted 28% of the time vs 8% overall (47,618 predictions).
🧪 Live check, players up 50%+ within 7 days: predictions the bot actually made scored 0.82; their top 10% were promoted 50% of the time vs 11% overall (56,206 predictions).
_Correlation from public data, not Roblox's actual model. The live check is the number to trust: it scores predictions made before the outcome existed._

**⭐ Trend Score**
🚀 **Trend Score** — chance a young game at least doubles and passes 5,000 players within 2 weeks · now using: **learned**
• Starting formula vs real outcomes: accuracy **0.74** (likely 0.73–0.75) · its top 10% took off 24% of the time vs 8.6% for all · 35,027 snapshots over 52 days
• Learned model — Honest test: accuracy **0.78** (likely between 0.75 and 0.79) · 0.5 = coin flip · top 10% picks came true **32%** of the time vs 9% for all · 22,901 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.78 vs 0.78 for boosted trees (trees better in 58% of resamples; they need 90%+ and a 0.01+ lead)
• Calibration check on 1,200 newer predictions (correction: stepwise): said 34% → 32% took off (173) · said 15% → 16% took off (272) · said 4% → 4% took off (755)
• Scores as shown at the time (last 60 days, all scoring methods): 50+: 24% took off (821) · 25–49: 29% took off (1862) · 10–24: 18% took off (4976) · under 10: 5% took off (23843)
• Since the current method began (2026-12-17): 25–49: 40% took off (58) · 10–24: 11% took off (308) · under 10: 3% took off (277)

**💥 Explosion model + alert scorecard**
🧠 **Explosion model** (explode = 25.0K+ players within 21 days of first reaching 600)
• Trained on 1394 young games, 40 of which exploded (3%). Only 977 of them (23 explosions) were first noticed while the bot was watching — the rest come from downloaded history, which only contains games that survived, so the test below uses the watched ones only.
• Honest test: accuracy **0.69** (likely between 0.58 and 0.78) · 0.5 = coin flip · top 10% picks came true **7%** of the time vs 2% for all · 977 predictions, each made by a model trained only on outcomes already known at the time
• ⚙️ Simple model kept: 0.69 vs 0.67 for boosted trees (trees better in 32% of resamples; they need 90%+ and a 0.01+ lead)
• Drivers that hold up when resampled: same-mechanic games that exploded in the month before (+), players the day after (+), growth from day 0 to day 1 (+), visits gained on day 1 (−), still climbing late on day 1 (+), game age when noticed (−)

🎯 **Scorecard: how often signals were followed by an explosion**
• 🆕 crossed 2K: **122/1609** (8%) · 967 still in their 21-day window (48 already exploded)
• abroad: **104/1043** (10%) · 490 still in their 21-day window (41 already exploded)
• 🚀 surge: **122/1042** (12%) · 635 still in their 21-day window (49 already exploded)
• 🧬 copy wave: **72/764** (9%) · 608 still in their 21-day window (26 already exploded)
• model < 50%: **17/740** (2%) · 321 still in their 21-day window (6 already exploded)
• 💥 breakout: **83/318** (26%) · 232 still in their 21-day window (51 already exploded)
• 👀 early warning: **11/197** (6%) · 75 still in their 21-day window (5 already exploded)
• chart: **94/175** (54%) · 69 still in their 21-day window (34 already exploded)
• longterm: **9/98** (9%) · 34 still in their 21-day window (1 already exploded)
• studio: **7/77** (9%) · 73 still in their 21-day window (2 already exploded)
• 🔥 heat: **13/44** (30%) · 22 still in their 21-day window (5 already exploded)
• 🎯 prediction: **1/12** (8%) · 4 still in their 21-day window
• model ≥ 50%: **2/12** (17%) · 5 still in their 21-day window
• update: **6/9** (67%)
_Only signals whose 21 days are up are scored, so early wins don't flatter the rate._

**🧮 Combined alert chance**
🧮 **Combined alert chance** — one chance per game of reaching 25,000+ players within 21 days, learned from which alerts fired for it together
• Learned from 7,614 finished game-days (2,275 games, 700 explosions)
• Honest test: accuracy **0.76** (likely between 0.72 and 0.80) · 0.5 = coin flip · top 10% picks came true **42%** of the time vs 8% for all · 4,196 predictions, each made by a model trained only on outcomes already known at the time
• Old rule (each alert type's rate, assumed independent) on the same predictions: **0.72**; the learned chance is better in 92% of resamples
• **In use**: it ranks the alert queue and each card shows its chance
• Calibration check on 1,679 newer predictions (correction: none): said 68% → 71% exploded (48) · said 34% → 44% exploded (94) · said 15% → 14% exploded (359) · said 4% → 3% exploded (1,178)
• Pairs of alerts seen together (30+ times): chart entry + crossed 2K **72%** (72) · chart entry + copy wave **71%** (104) · chart entry + breakout **63%** (123) · chart entry + surge **61%** (251) · chart entry + abroad **60%** (106) · heat + surge **46%** (67)

**🌱 Theme model**
🌱 **Theme model** (a small theme "breaks out" when, after 21+ calm days, 3+ of its games under 45 days old pass 2.0K players within 21 days; established themes with more than 2 hits aren't candidates)
• Trained on 21,648 calm theme-days from 2,555 themes; 578 (2.7%) were followed by a breakout.
• Honest test: accuracy **0.75** (likely between 0.72 and 0.79) · 0.5 = coin flip · top 10% picks came true **15%** of the time vs 4% for all · 7,884 predictions, each made by a model trained only on outcomes already known at the time
• ⚙️ Simple model kept: 0.75 vs 0.72 for boosted trees (trees better in 2% of resamples; they need 90%+ and a 0.01+ lead)
• Biggest drivers: number of games (+), players across the theme (+), new games this week vs last week (−), new games this week (+), Roblox YouTube mentions (+)

🔬 **Which indicators actually work** (0 theme breakouts tracked so far)
• Too few firings to judge (under 8): 📊 in the algorithm charts (0/1), 📚 Wikipedia spike (0/1)
• No finished firings yet: 🧬 copy burst, 🐣 tiny-game burst, 🏢 3+ studios at once, ✏️ games renaming to it, 📈 theme doubled in a week, 📺 Roblox YouTube buzz, 🎮 rising on Steam, 🔥 YouTube trending, 🟣 Twitch top games, 🗓️ in season, 🔮 upcoming release/event, 🎬 YouTube Shorts buzz

**📈 Forecasts**
📈 Peak forecasts (made on day 5): typically off by **120%**; 45% within 2× of the real peak (669 games — only rises the bot watched from their start are checked)
   ↳ not proven enough to quote numbers (needs 30+ games with 60% within 2×): the bot says "big rise ahead / more growth / near its peak" instead
🧭 Breakout-start signal: followed by 2× players within 2 weeks **11%** of the time vs 17% for any young game (137 firings) · **alerts paused** until it beats that by 1.3× over 20+ firings
⏳ A typical hit keeps half its peak players for **7 days** (3057 games that peaked while the bot was watching; 2351 have dropped below half so far)
By weekday hold in the weeks BEFORE the peak: average weekday hold **11d** (438) · holds weekday players well **9d** (526) · holds them poorly **5d** (161)
By mechanic: Battles / army **8d** (111) · Tycoon / sell stuff **8d** (107) · Vehicles / riding **8d** (99) · Sports **8d** (72)
By genre: Social **30d** (28) · Entertainment **15d** (16) · Action **9d** (241) · Obby & Platformer **9d** (176)

**📏 Stickiness weights**
weekday hold 53% · players kept vs best week 22% · playtime per player 21% · session length 4% — learned from 8,152 game-weeks

📥 Past histories downloaded: **6,818** games (8,277 tried)