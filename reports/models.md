# Model check

_Model check · 2026-12-11_

**🧠 Algorithm mirror**
🧠 **Algorithm mirror: what Roblox is rewarding right now**
_Learned from which games Roblox promoted (chart entries, 50%+ growth) in the following week, after allowing for size, momentum and age. Only signals that keep their direction when the model is refitted on resampled games are listed as findings._
🟩🟩 like ratio (+0.11)
🟥🟥🟥 favourite rate (-0.24)
🟥🟥🟥🟥 revenue per player (-0.30) — fast-growing games are full of new players who haven't paid yet, so this mostly means "is growing", not that Roblox punishes monetisation
▫️ Unclear this week (direction flips when resampled, or measured for too few games): playtime per player per day, session length, weekday hold vs a typical game, new players reaching the next badge, sessions per player per day
• Model for *enters a Roblox chart within 7 days* (3,738 game-days): Honest test: accuracy **0.81** (likely between 0.78 and 0.84) · 0.5 = coin flip · top 10% picks came true **26%** of the time vs 6% for all · 1,923 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Using **boosted trees**: 0.81 vs 0.76 for the simple model (trees better in 100% of resamples)
• Model for *players up 50%+ within 7 days* (4,588 game-days): Honest test: accuracy **0.89** (likely between 0.86 and 0.91) · 0.5 = coin flip · top 10% picks came true **67%** of the time vs 12% for all · 2,426 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Using **boosted trees**: 0.89 vs 0.87 for the simple model (trees better in 96% of resamples)
🧪 Live check, enters a Roblox chart within 7 days: predictions the bot actually made scored 0.74; their top 10% were promoted 22% of the time vs 7% overall (49,658 predictions).
🧪 Live check, players up 50%+ within 7 days: predictions the bot actually made scored 0.86; their top 10% were promoted 48% of the time vs 9% overall (58,474 predictions).
_Correlation from public data, not Roblox's actual model. The live check is the number to trust: it scores predictions made before the outcome existed._

**⭐ Trend Score**
🚀 **Trend Score** — chance a young game at least doubles and passes 5,000 players within 2 weeks · now using: **learned**
• Starting formula vs real outcomes: accuracy **0.77** (likely 0.76–0.79) · its top 10% took off 24% of the time vs 7.8% for all · 21,097 snapshots over 33 days
• Learned model — Honest test: accuracy **0.81** (likely between 0.78 and 0.84) · 0.5 = coin flip · top 10% picks came true **31%** of the time vs 8% for all · 9,664 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.81 vs 0.81 for boosted trees (trees better in 62% of resamples; they need 90%+ and a 0.01+ lead)
• Scores as shown at the time: 50+: 23% took off (1042) · 25–49: 24% took off (1338) · 10–24: 16% took off (2812) · under 10: 4% took off (15905)

**💥 Explosion model + alert scorecard**
🧠 **Explosion model** (explode = 25.0K+ players within 21 days of first reaching 600)
• Trained on 981 young games, 29 of which exploded (3%). Only 564 of them (12 explosions) were first noticed while the bot was watching — the rest come from downloaded history, which only contains games that survived, so the test below uses the watched ones only.
• Honest test: accuracy **0.76** (likely between 0.64 and 0.86) · 0.5 = coin flip · top 10% picks came true **7%** of the time vs 2% for all · 564 predictions, each made by a model trained only on outcomes already known at the time
• Drivers that hold up when resampled: same-mechanic games that exploded in the month before (+), copies in the same mechanic in the 2 weeks before (−), players the day after (+), growth from day 0 to day 1 (+), game age when noticed (−), still climbing late on day 1 (+)

🎯 **Scorecard: how often signals were followed by an explosion**
• 🆕 crossed 2K: **76/1031** (7%) · 623 still in their 21-day window (29 already exploded)
• abroad: **68/653** (10%) · 416 still in their 21-day window (23 already exploded)
• 🚀 surge: **75/631** (12%) · 442 still in their 21-day window (31 already exploded)
• model < 50%: **7/418** (2%) · 350 still in their 21-day window (4 already exploded)
• 🧬 copy wave: **37/410** (9%) · 386 still in their 21-day window (25 already exploded)
• 💥 breakout: **60/232** (26%) · 92 still in their 21-day window (18 already exploded)
• 👀 early warning: **10/153** (7%) · 47 still in their 21-day window (1 already exploded)
• chart: **56/106** (53%) · 72 still in their 21-day window (30 already exploded)
• longterm: **6/74** (8%) · 39 still in their 21-day window (2 already exploded)
• studio: **2/44** (5%) · 36 still in their 21-day window (3 already exploded)
• 🔥 heat: **11/33** (33%) · 13 still in their 21-day window (2 already exploded)
• 🎯 prediction: **1/9** (11%) · 3 still in their 21-day window
• update: **5/8** (62%) · 1 still in their 21-day window (1 already exploded)
• model ≥ 50%: **2/7** (29%) · 5 still in their 21-day window
_Only signals whose 21 days are up are scored, so early wins don't flatter the rate._

**🌱 Theme model**
🌱 **Theme model** (a small theme "breaks out" when, after 21+ calm days, 3+ of its games under 45 days old pass 2.0K players within 21 days; established themes with more than 2 hits aren't candidates)
• Trained on 11,802 calm theme-days from 2,114 themes; 241 (2.0%) were followed by a breakout.
• Honest test: not possible yet — it needs enough history to train only on outcomes that were already known (21-day outcomes).
• Biggest drivers: number of games (+), players across the theme (+), theme growth over 7 days (+), new games this week vs last week (−), in season (+)

🔬 **Which indicators actually work** (0 theme breakouts tracked so far)
• No finished firings yet: 🧬 copy burst, 🐣 tiny-game burst, 🏢 3+ studios at once, ✏️ games renaming to it, 📈 theme doubled in a week, 📊 in the algorithm charts, 📺 Roblox YouTube buzz, 🎮 rising on Steam, 📚 Wikipedia spike, 🔥 YouTube trending, 🟣 Twitch top games, 🗓️ in season, 🔮 upcoming release/event, 🎬 YouTube Shorts buzz

**📈 Forecasts**
📈 Peak forecasts (made on day 5): typically off by **128%**; 46% within 2× of the real peak (335 games — only rises the bot watched from their start are checked)
   ↳ not proven enough to quote numbers (needs 30+ games with 60% within 2×): the bot says "big rise ahead / more growth / near its peak" instead
🧭 Breakout-start signal: followed by 2× players within 2 weeks **10%** of the time vs 14% for any young game (125 firings) · **alerts paused** until it beats that by 1.3× over 20+ firings
⏳ A typical hit keeps half its peak players for **7 days** (2246 games that peaked while the bot was watching; 1823 have dropped below half so far)
By weekday hold in the weeks BEFORE the peak: average weekday hold **11d** (322) · holds weekday players well **9d** (398) · holds them poorly **4d** (86)
By mechanic: Battles / army **8d** (84) · Sports **8d** (54) · Fashion / makeup **8d** (10) · Roleplay / life **7d** (91)
By genre: Shopping **31d** (9) · Social **28d** (36) · Obby & Platformer **9d** (147) · RPG **9d** (63)

**📏 Stickiness weights**
weekday hold 50% · players kept vs best week 25% · playtime per player 19% · session length 6% — learned from 4,751 game-weeks

📥 Past histories downloaded: **5,970** games (6,470 tried)