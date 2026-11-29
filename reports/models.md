# Model check

_Model check · 2026-11-29_

**🧠 Algorithm mirror**
🧠 **Algorithm mirror: what Roblox is rewarding right now**
_Learned from which games Roblox promoted (chart entries, 50%+ growth) in the following week, after allowing for size, momentum and age. Only signals that keep their direction when the model is refitted on resampled games are listed as findings._
🟥🟥🟥🟥 revenue per player (-0.25) — fast-growing games are full of new players who haven't paid yet, so this mostly means "is growing", not that Roblox punishes monetisation
🟥🟥🟥🟥 favourite rate (-0.27)
▫️ Unclear this week (direction flips when resampled, or measured for too few games): like ratio, session length, sessions per player per day, playtime per player per day, new players reaching the next badge, weekday hold vs a typical game
• Model for *enters a Roblox chart within 7 days* (4,030 game-days): Honest test: accuracy **0.75** (likely between 0.69 and 0.80) · 0.5 = coin flip · top 10% picks came true **15%** of the time vs 5% for all · 2,130 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.75 vs 0.77 for boosted trees (trees better in 76% of resamples; they need 90%+ and a 0.01+ lead)
• Model for *players up 50%+ within 7 days* (4,734 game-days): Honest test: accuracy **0.86** (likely between 0.84 and 0.89) · 0.5 = coin flip · top 10% picks came true **57%** of the time vs 11% for all · 2,540 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.86 vs 0.87 for boosted trees (trees better in 80% of resamples; they need 90%+ and a 0.01+ lead)
🧪 Live check, enters a Roblox chart within 7 days: predictions the bot actually made scored 0.70; their top 10% were promoted 18% of the time vs 6% overall (56,335 predictions).
🧪 Live check, players up 50%+ within 7 days: predictions the bot actually made scored 0.82; their top 10% were promoted 39% of the time vs 8% overall (65,707 predictions).
_Correlation from public data, not Roblox's actual model. The live check is the number to trust: it scores predictions made before the outcome existed._

**⭐ Trend Score**
🚀 **Trend Score** — chance a young game at least doubles and passes 5,000 players within 2 weeks · now using: **learned**
• Starting formula vs real outcomes: accuracy **0.78** (likely 0.75–0.80) · its top 10% took off 22% of the time vs 7.2% for all · 12,829 snapshots over 21 days
• Learned model — Honest test: accuracy **0.81** (likely between 0.75 and 0.85) · 0.5 = coin flip · top 10% picks came true **22%** of the time vs 6% for all · 1,396 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.81 vs 0.81 for boosted trees (trees better in 59% of resamples; they need 90%+ and a 0.01+ lead)
• Scores as shown at the time: 50+: 23% took off (991) · 25–49: 22% took off (991) · 10–24: 13% took off (1507) · under 10: 3% took off (9340)

**💥 Explosion model + alert scorecard**
🧠 **Explosion model** (explode = 25.0K+ players within 21 days of first reaching 600)
• Trained on 706 young games, 23 of which exploded (3%). Only 291 of them (6 explosions) were first noticed while the bot was watching — the rest come from downloaded history, which only contains games that survived, so the test below uses the watched ones only.
• Honest test: too few explosions in the test window to score (6 of 291; needs 10+). Treat this model's picks as unproven.
• **Not used yet**: its picks stay off the board and out of alerts until it passes that test.
• Drivers that hold up when resampled: same-mechanic games that exploded in the month before (+), copies in the same mechanic in the 2 weeks before (−), players the day after (+), game age when noticed (−), visits gained on day 1 (−), (no hourly data) (+)

🎯 **Scorecard: how often signals were followed by an explosion**
• 🆕 crossed 2K: **48/591** (8%) · 721 still in their 21-day window (37 already exploded)
• abroad: **41/361** (11%) · 474 still in their 21-day window (38 already exploded)
• 🚀 surge: **47/320** (15%) · 507 still in their 21-day window (39 already exploded)
• 💥 breakout: **38/153** (25%) · 131 still in their 21-day window (29 already exploded)
• 🧬 copy wave: **16/147** (11%) · 429 still in their 21-day window (31 already exploded)
• model < 50%: **0/124** (0%) · 467 still in their 21-day window (9 already exploded)
• 👀 early warning: **6/97** (6%) · 76 still in their 21-day window (4 already exploded)
• chart: **30/60** (50%) · 74 still in their 21-day window (39 already exploded)
• longterm: **3/45** (7%) · 43 still in their 21-day window (3 already exploded)
• 🔥 heat: **6/15** (40%) · 23 still in their 21-day window (5 already exploded)
• studio: **2/9** (22%) · 49 still in their 21-day window (2 already exploded)
• 🎯 prediction: **0/8** (0%) · 1 still in their 21-day window (1 already exploded)
• update: **4/7** (57%) · 1 still in their 21-day window (1 already exploded)
• model ≥ 50%: **1/6** (17%) · 2 still in their 21-day window (1 already exploded)
_Only signals whose 21 days are up are scored, so early wins don't flatter the rate._

**🌱 Theme model**
🌱 **Theme model** (a small theme "breaks out" when, after 21+ calm days, 3+ of its games under 45 days old pass 2.0K players within 21 days; established themes with more than 2 hits aren't candidates)
• Trained on 5,032 calm theme-days from 1,492 themes; 124 (2.5%) were followed by a breakout.
• Honest test: not possible yet — it needs enough history to train only on outcomes that were already known (21-day outcomes).
• Biggest drivers: number of games (+), theme growth over 7 days (+), players across the theme (+), new games this week vs last week (−), YouTube Shorts mentions (+)

🔬 **Which indicators actually work** (0 theme breakouts tracked so far)
• Too few firings to judge (under 8): 📊 in the algorithm charts (0/1)
• No finished firings yet: 🧬 copy burst, 🐣 tiny-game burst, 🏢 3+ studios at once, ✏️ games renaming to it, 📈 theme doubled in a week, 📺 Roblox YouTube buzz, 🎮 rising on Steam, 📚 Wikipedia spike, 🔥 YouTube trending, 🟣 Twitch top games, 🗓️ in season, 🔮 upcoming release/event, 🎬 YouTube Shorts buzz

**📈 Forecasts**
📈 Peak forecasts (made on day 5): typically off by **153%**; 44% within 2× of the real peak (197 games — only rises the bot watched from their start are checked)
   ↳ not proven enough to quote numbers (needs 30+ games with 60% within 2×): the bot says "big rise ahead / more growth / near its peak" instead
🧭 Breakout-start signal: followed by 2× players within 2 weeks **8%** of the time vs 13% for any young game (122 firings) · **alerts paused** until it beats that by 1.3× over 20+ firings
⏳ A typical hit keeps half its peak players for **8 days** (1742 games that peaked while the bot was watching; 1207 have dropped below half so far)
By weekday hold in the weeks BEFORE the peak: average weekday hold **13d** (234) · holds weekday players well **10d** (305) · holds them poorly **3d** (72)
By mechanic: Battles / army **9d** (67) · Vehicles / riding **8d** (59) · Sports **8d** (45) · Disasters / survival **8d** (27)
By genre: Social **31d** (27) · Action **10d** (135) · Shooter **10d** (58) · Obby & Platformer **9d** (121)

**📏 Stickiness weights**
weekday hold 56% · playtime per player 23% · players kept vs best week 13% · session length 8% — learned from 1,588 game-weeks

📥 Past histories downloaded: **5,361** games (5,796 tried)