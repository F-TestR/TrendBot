# Model check

_Model check · 2026-12-19_

**🧠 Algorithm mirror**
🧠 **Algorithm mirror: what Roblox is rewarding right now**
_Learned from which games Roblox promoted (chart entries, 50%+ growth) in the following week, after allowing for size, momentum and age. Only signals that keep their direction when the model is refitted on resampled games are listed as findings._
🟥🟥🟥 favourite rate (-0.28)
🟥🟥🟥🟥 revenue per player (-0.36) — fast-growing games are full of new players who haven't paid yet, so this mostly means "is growing", not that Roblox punishes monetisation
▫️ Unclear this week (direction flips when resampled, or measured for too few games): session length, weekday hold vs a typical game, sessions per player per day, like ratio, playtime per player per day, new players reaching the next badge
• Model for *enters a Roblox chart within 7 days* (3,587 game-days): Honest test: accuracy **0.77** (likely between 0.73 and 0.82) · 0.5 = coin flip · top 10% picks came true **26%** of the time vs 6% for all · 1,858 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.77 vs 0.79 for boosted trees (trees better in 77% of resamples; they need 90%+ and a 0.01+ lead)
• Model for *players up 50%+ within 7 days* (4,322 game-days): Honest test: accuracy **0.89** (likely between 0.87 and 0.91) · 0.5 = coin flip · top 10% picks came true **70%** of the time vs 14% for all · 2,248 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Using **boosted trees**: 0.89 vs 0.88 for the simple model (trees better in 98% of resamples)
🧪 Live check, enters a Roblox chart within 7 days: predictions the bot actually made scored 0.74; their top 10% were promoted 24% of the time vs 7% overall (49,234 predictions).
🧪 Live check, players up 50%+ within 7 days: predictions the bot actually made scored 0.85; their top 10% were promoted 49% of the time vs 9% overall (57,893 predictions).
_Correlation from public data, not Roblox's actual model. The live check is the number to trust: it scores predictions made before the outcome existed._

**⭐ Trend Score**
🚀 **Trend Score** — chance a young game at least doubles and passes 5,000 players within 2 weeks · now using: **learned**
• Starting formula vs real outcomes: accuracy **0.74** (likely 0.73–0.76) · its top 10% took off 24% of the time vs 8.0% for all · 26,822 snapshots over 40 days
• Learned model — Honest test: accuracy **0.78** (likely between 0.75 and 0.80) · 0.5 = coin flip · top 10% picks came true **31%** of the time vs 9% for all · 14,732 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.78 vs 0.78 for boosted trees (trees better in 63% of resamples; they need 90%+ and a 0.01+ lead)
• Calibration check on 1,200 newer predictions (correction: none): said 61% → 44% took off (9) · said 34% → 32% took off (87) · said 16% → 20% took off (161) · said 3% → 7% took off (943)
• Scores as shown at the time (last 60 days, all scoring methods): 50+: 23% took off (1074) · 25–49: 25% took off (1620) · 10–24: 16% took off (3537) · under 10: 4% took off (20591)
• Scores made by the current method (since 2026-12-17) are checked once they're 14 days old

**💥 Explosion model + alert scorecard**
🧠 **Explosion model** (explode = 25.0K+ players within 21 days of first reaching 600)
• Trained on 1133 young games, 34 of which exploded (3%). Only 716 of them (17 explosions) were first noticed while the bot was watching — the rest come from downloaded history, which only contains games that survived, so the test below uses the watched ones only.
• Honest test: accuracy **0.73** (likely between 0.64 and 0.83) · 0.5 = coin flip · top 10% picks came true **8%** of the time vs 2% for all · 716 predictions, each made by a model trained only on outcomes already known at the time
• ⚙️ Simple model kept: 0.73 vs 0.73 for boosted trees (trees better in 52% of resamples; they need 90%+ and a 0.01+ lead)
• Drivers that hold up when resampled: same-mechanic games that exploded in the month before (+), players the day after (+), copies in the same mechanic in the 2 weeks before (−), growth from day 0 to day 1 (+), game age when noticed (−), noticed on a weekend (+)

🎯 **Scorecard: how often signals were followed by an explosion**
• 🆕 crossed 2K: **92/1251** (7%) · 718 still in their 21-day window (33 already exploded)
• abroad: **82/806** (10%) · 444 still in their 21-day window (23 already exploded)
• 🚀 surge: **92/782** (12%) · 501 still in their 21-day window (34 already exploded)
• model < 50%: **11/564** (2%) · 441 still in their 21-day window (6 already exploded)
• 🧬 copy wave: **50/549** (9%) · 463 still in their 21-day window (24 already exploded)
• 💥 breakout: **68/271** (25%) · 128 still in their 21-day window (22 already exploded)
• 👀 early warning: **11/171** (6%) · 68 still in their 21-day window
• chart: **70/134** (52%) · 75 still in their 21-day window (33 already exploded)
• longterm: **7/88** (8%) · 33 still in their 21-day window (2 already exploded)
• studio: **5/58** (9%) · 43 still in their 21-day window (3 already exploded)
• 🔥 heat: **12/38** (32%) · 19 still in their 21-day window (2 already exploded)
• 🎯 prediction: **1/9** (11%) · 5 still in their 21-day window
• update: **5/8** (62%) · 1 still in their 21-day window (1 already exploded)
• model ≥ 50%: **2/8** (25%) · 6 still in their 21-day window
_Only signals whose 21 days are up are scored, so early wins don't flatter the rate._

**🧮 Combined alert chance**
🧮 **Combined alert chance** — one chance per game of reaching 25,000+ players within 21 days, learned from which alerts fired for it together
• Learned from 5,676 finished game-days (1,788 games, 517 explosions)
• Honest test: accuracy **0.72** (likely between 0.67 and 0.77) · 0.5 = coin flip · top 10% picks came true **32%** of the time vs 7% for all · 2,258 predictions, each made by a model trained only on outcomes already known at the time
• Old rule (each alert type's rate, assumed independent) on the same predictions: **0.71**; the learned chance is better in 54% of resamples
• **Not used**: the queue keeps the old rule until the learned chance beats it in 90%+ of resamples by 0.01+ and scores 0.60+
• Calibration check on 904 newer predictions (correction: none): said 67% → 67% exploded (21) · said 36% → 47% exploded (36) · said 15% → 13% exploded (175) · said 4% → 3% exploded (672)
• Pairs of alerts seen together (30+ times): chart entry + copy wave **71%** (66) · chart entry + crossed 2K **70%** (54) · chart entry + abroad **62%** (89) · chart entry + surge **61%** (180) · chart entry + breakout **61%** (102) · heat + surge **49%** (57)

**🌱 Theme model**
🌱 **Theme model** (a small theme "breaks out" when, after 21+ calm days, 3+ of its games under 45 days old pass 2.0K players within 21 days; established themes with more than 2 hits aren't candidates)
• Trained on 15,764 calm theme-days from 2,291 themes; 335 (2.1%) were followed by a breakout.
• Honest test: accuracy **0.73** (likely between 0.66 and 0.80) · 0.5 = coin flip · top 10% picks came true **12%** of the time vs 3% for all · 2,000 predictions, each made by a model trained only on outcomes already known at the time
• ⚙️ Simple model kept: 0.73 vs 0.71 for boosted trees (trees better in 18% of resamples; they need 90%+ and a 0.01+ lead)
• Biggest drivers: number of games (+), new games this week (+), new games this week vs last week (−), players across the theme (+), theme growth over 7 days (+)

🔬 **Which indicators actually work** (0 theme breakouts tracked so far)
• No finished firings yet: 🧬 copy burst, 🐣 tiny-game burst, 🏢 3+ studios at once, ✏️ games renaming to it, 📈 theme doubled in a week, 📊 in the algorithm charts, 📺 Roblox YouTube buzz, 🎮 rising on Steam, 📚 Wikipedia spike, 🔥 YouTube trending, 🟣 Twitch top games, 🗓️ in season, 🔮 upcoming release/event, 🎬 YouTube Shorts buzz

**📈 Forecasts**
📈 Peak forecasts (made on day 5): typically off by **124%**; 46% within 2× of the real peak (514 games — only rises the bot watched from their start are checked)
   ↳ not proven enough to quote numbers (needs 30+ games with 60% within 2×): the bot says "big rise ahead / more growth / near its peak" instead
🧭 Breakout-start signal: followed by 2× players within 2 weeks **10%** of the time vs 14% for any young game (157 firings) · **alerts paused** until it beats that by 1.3× over 20+ firings
⏳ A typical hit keeps half its peak players for **7 days** (2637 games that peaked while the bot was watching; 2101 have dropped below half so far)
By weekday hold in the weeks BEFORE the peak: average weekday hold **11d** (382) · holds weekday players well **9d** (468) · holds them poorly **4d** (116)
By mechanic: Battles / army **8d** (100) · Vehicles / riding **8d** (86) · Sports **8d** (60) · Obby / parkour **8d** (55)
By genre: Social **30d** (37) · Obby & Platformer **9d** (167) · Roleplay & Avatar Sim **9d** (123) · Shopping **9d** (9)

**📏 Stickiness weights**
weekday hold 51% · players kept vs best week 23% · playtime per player 21% · session length 5% — learned from 6,446 game-weeks

📥 Past histories downloaded: **6,733** games (7,313 tried)