# Model check

_Model check · 2026-11-30_

**🧠 Algorithm mirror**
🧠 **Algorithm mirror: what Roblox is rewarding right now**
_Learned from which games Roblox promoted (chart entries, 50%+ growth) in the following week, after allowing for size, momentum and age. Only signals that keep their direction when the model is refitted on resampled games are listed as findings._
🟩🟩🟩🟩 session length (+0.26)
🟥🟥🟥🟥 favourite rate (-0.25)
🟥🟥🟥🟥 revenue per player (-0.28) — fast-growing games are full of new players who haven't paid yet, so this mostly means "is growing", not that Roblox punishes monetisation
▫️ Unclear this week (direction flips when resampled, or measured for too few games): playtime per player per day, new players reaching the next badge, like ratio, sessions per player per day, weekday hold vs a typical game
• Model for *enters a Roblox chart within 7 days* (4,019 game-days): Honest test: accuracy **0.79** (likely between 0.74 and 0.83) · 0.5 = coin flip · top 10% picks came true **17%** of the time vs 4% for all · 2,097 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Using **boosted trees**: 0.79 vs 0.71 for the simple model (trees better in 100% of resamples)
• Model for *players up 50%+ within 7 days* (4,750 game-days): Honest test: accuracy **0.86** (likely between 0.83 and 0.89) · 0.5 = coin flip · top 10% picks came true **53%** of the time vs 10% for all · 2,511 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.86 vs 0.86 for boosted trees (trees better in 39% of resamples; they need 90%+ and a 0.01+ lead)
🧪 Live check, enters a Roblox chart within 7 days: predictions the bot actually made scored 0.70; their top 10% were promoted 18% of the time vs 6% overall (55,383 predictions).
🧪 Live check, players up 50%+ within 7 days: predictions the bot actually made scored 0.82; their top 10% were promoted 41% of the time vs 8% overall (64,774 predictions).
_Correlation from public data, not Roblox's actual model. The live check is the number to trust: it scores predictions made before the outcome existed._

**⭐ Trend Score**
🚀 **Trend Score** — chance a young game at least doubles and passes 5,000 players within 2 weeks · now using: **learned**
• Starting formula vs real outcomes: accuracy **0.78** (likely 0.76–0.80) · its top 10% took off 22% of the time vs 7.2% for all · 13,531 snapshots over 22 days
• Learned model — Honest test: accuracy **0.80** (likely between 0.75 and 0.84) · 0.5 = coin flip · top 10% picks came true **23%** of the time vs 6% for all · 2,098 predictions, each made by a model trained only on outcomes already known at the time
  ⚙️ Simple model kept: 0.80 vs 0.80 for boosted trees (trees better in 60% of resamples; they need 90%+ and a 0.01+ lead)
• Scores as shown at the time: 50+: 23% took off (998) · 25–49: 22% took off (1028) · 10–24: 13% took off (1662) · under 10: 3% took off (9843)

**💥 Explosion model + alert scorecard**
🧠 **Explosion model** (explode = 25.0K+ players within 21 days of first reaching 600)
• Trained on 716 young games, 23 of which exploded (3%). Only 301 of them (6 explosions) were first noticed while the bot was watching — the rest come from downloaded history, which only contains games that survived, so the test below uses the watched ones only.
• Honest test: too few explosions in the test window to score (6 of 301; needs 10+). Treat this model's picks as unproven.
• **Not used yet**: its picks stay off the board and out of alerts until it passes that test.
• Drivers that hold up when resampled: same-mechanic games that exploded in the month before (+), copies in the same mechanic in the 2 weeks before (−), players the day after (+), game age when noticed (−), (no hourly data) (+), growth from day 0 to day 1 (+)

🎯 **Scorecard: how often signals were followed by an explosion**
• 🆕 crossed 2K: **51/614** (8%) · 712 still in their 21-day window (35 already exploded)
• abroad: **45/384** (12%) · 470 still in their 21-day window (34 already exploded)
• 🚀 surge: **50/338** (15%) · 502 still in their 21-day window (37 already exploded)
• 🧬 copy wave: **17/159** (11%) · 429 still in their 21-day window (30 already exploded)
• 💥 breakout: **39/158** (25%) · 128 still in their 21-day window (29 already exploded)
• model < 50%: **0/139** (0%) · 458 still in their 21-day window (9 already exploded)
• 👀 early warning: **6/103** (6%) · 72 still in their 21-day window (4 already exploded)
• chart: **33/66** (50%) · 74 still in their 21-day window (36 already exploded)
• longterm: **3/45** (7%) · 43 still in their 21-day window (3 already exploded)
• 🔥 heat: **6/16** (38%) · 22 still in their 21-day window (5 already exploded)
• studio: **2/11** (18%) · 48 still in their 21-day window (2 already exploded)
• 🎯 prediction: **1/9** (11%)
• update: **5/8** (62%)
• model ≥ 50%: **2/7** (29%) · 2 still in their 21-day window
_Only signals whose 21 days are up are scored, so early wins don't flatter the rate._

**🌱 Theme model**
🌱 **Theme model** (a small theme "breaks out" when, after 21+ calm days, 3+ of its games under 45 days old pass 2.0K players within 21 days; established themes with more than 2 hits aren't candidates)
• Trained on 6,054 calm theme-days from 1,595 themes; 137 (2.3%) were followed by a breakout.
• Honest test: not possible yet — it needs enough history to train only on outcomes that were already known (21-day outcomes).
• Biggest drivers: number of games (+), theme growth over 7 days (+), players across the theme (+), new games this week vs last week (−), YouTube Shorts mentions (+)

🔬 **Which indicators actually work** (0 theme breakouts tracked so far)
• No finished firings yet: 🧬 copy burst, 🐣 tiny-game burst, 🏢 3+ studios at once, ✏️ games renaming to it, 📈 theme doubled in a week, 📊 in the algorithm charts, 📺 Roblox YouTube buzz, 🎮 rising on Steam, 📚 Wikipedia spike, 🔥 YouTube trending, 🟣 Twitch top games, 🗓️ in season, 🔮 upcoming release/event, 🎬 YouTube Shorts buzz

**📈 Forecasts**
📈 Peak forecasts (made on day 5): typically off by **141%**; 44% within 2× of the real peak (270 games — only rises the bot watched from their start are checked)
   ↳ not proven enough to quote numbers (needs 30+ games with 60% within 2×): the bot says "big rise ahead / more growth / near its peak" instead
🧭 Breakout-start signal: followed by 2× players within 2 weeks **10%** of the time vs 13% for any young game (123 firings) · **alerts paused** until it beats that by 1.3× over 20+ firings
⏳ A typical hit keeps half its peak players for **8 days** (1773 games that peaked while the bot was watching; 1217 have dropped below half so far)
By weekday hold in the weeks BEFORE the peak: average weekday hold **13d** (238) · holds weekday players well **10d** (320) · holds them poorly **3d** (72)
By mechanic: Battles / army **9d** (67) · Disasters / survival **9d** (28) · Vehicles / riding **8d** (59) · Sports **8d** (44)
By genre: Social **31d** (27) · Action **10d** (138) · Shooter **10d** (61) · Obby & Platformer **9d** (123)

**📏 Stickiness weights**
weekday hold 56% · playtime per player 23% · players kept vs best week 13% · session length 8% — learned from 1,588 game-weeks

📥 Past histories downloaded: **5,399** games (5,861 tried)