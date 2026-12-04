# Price of Sport (priceofsport.com)

Formerly Pay Per Minute. Football (Premier League) first; golf planned next.

How much every Premier League footballer is paid per minute they actually play.

- `index.html` – the site (static, no build step). Open via any static server or GitHub Pages at `/pay-per-minute/`.
- `wages.csv` – weekly gross wages, one row per player. `team` is the FPL short club code (ARS, MCI…) and `player` is the FPL `web_name` exactly as FPL spells it. **These are reported estimates – correct or extend them freely.**
- `build.py` – pulls live minutes, goals, assists and BPS from the Fantasy Premier League API, joins them to `wages.csv` and writes `data.json`. Any wage row it can't match is listed in `unmatched_wages`.
- `.github/workflows/pay-per-minute.yml` – reruns `build.py` daily and whenever `wages.csv` changes.

## The maths

- Paid so far = weekly wage ÷ 7 × days since the season's first FPL deadline
- £ per minute = paid so far ÷ league minutes
- Idle pay = paid so far × share of available league minutes (gameweeks × 90) the player didn't play
- Rating = BPS per 90 compared with every PL player in the same position with 270+ minutes, on a 4–10 scale (6.5 = average)
- Value score (0–100) = average of the rating percentile and the cheapness percentile (inverse of £ per minute) among tracked players with 270+ minutes
- Price per action = paid so far ÷ goals, assists, own goals, goals+assists, xGI, tackles, recoveries or FPL defensive contributions (270+ minutes, at least one action)
- Team breakdown = a club's tracked players: paid so far ÷ goals, assists, goals+assists and minutes
- Units: prices can be shown in meal deals, pints, sausage rolls, Freddos, match tickets, replica shirts, season tickets, UK average salaries or houses – edit `UNITS` in index.html
- Actions are position-aware: goals/assists/xGI/tackles/recoveries/defensive actions are outfield-only; saves, penalty saves and goals conceded are keeper-only; clean sheets are GK+DEF; own goals apply to everyone
- Every page has a position filter (All/GK/DEF/MID/FWD) that stays set across pages
- Team of the week (4-3-3, per gameweek): match rating = gameweek BPS vs same-position players with 60+ minutes; Value XI = best value, Overpaid XI = worst, Paid to watch XI = best-paid tracked players with 0 minutes
- Managers: managers.csv (team, manager, annual salary, start/end dates for mid-season changes, source). Points and records come from the FPL fixtures feed, counted only during each manager's spell; £ per point = paid so far ÷ points
- North v South: North = North + Midlands clubs (Severn–Wash line), South = London, south coast, Ipswich; plus region table and 7 derbies
- Games: /imposter/ (three players within ~25%, one 2.2x+ off; weekly or £/min mode), /draft/ (wage-cap draft: XI under a £500k/£1m/£2m weekly cap, scored on season ratings v the exact best XI via knapsack DP; ?xi= share links), /game/ (Higher or lower), /guess-the-wage/ (slider guess, 100 pts per player, log-scale scoring), /what-costs-more/ (football cost v real-world price), /daily/ (five-round daily challenge, same for everyone each UK day; picks are ranked by a hash of the date so data refreshes don't change the puzzle; results and streaks stay in the player's browser)
- Crawlable pages: site_pages.py renders /players/, /clubs/, /premier-league-wages/, /team-of-the-week/ (+ /gameweek-N/), /north-south-divide/, /premier-league-manager-salaries/, sitemap.xml
- Clubs are ranked only once at least 4 of their players have a wage in `wages.csv`.

## Ideas for next

Full squads for all 20 clubs; cup and European minutes; £ per goal leaderboard; season-by-season history; other leagues.

## Site structure (rendered into site/ by site_pages.py)

- `/` brand home, `/about/` methodology, `/favicon.svg`, `/og/...png` share cards (og.py, Pillow + fonts/ under the SIL OFL)
- `/premier-league/` the app (index.html) with hash views; `/premier-league/data.json`
- `/premier-league/players/<slug>/`, `/clubs/<slug>/`, `/wages/`, `/manager-salaries/`, `/team-of-the-week/` (+ `/gameweek-N/`), `/north-south-divide/`
- Games: `/premier-league/daily/`, `/daily-season/` (the season simulator with one draw a day, same source file), `/season-simulator/` (`season.html`: sign an XI from shortlists, simulate 38 games; aims are the title on the lowest wage bill or relegation on the highest; one January transfer gamble; anonymous leaderboard via `season_sim.py`, which re-plays each submitted season on the server (`GET /api/season/leaderboard`, `POST /api/season/score`) and must be kept in step with the simulation in `season.html`; scores are stored on a Railway volume if one is attached, otherwise in `var/` and lost on each deploy), `/draft/`, `/guess-the-wage/`, `/imposter/`, `/higher-or-lower/`, `/what-costs-more/`
- Old flat URLs (/players/..., /game/, /premier-league-wages/ ...) 301 to the new ones (server.py). The non-canonical host form redirects to CANONICAL_HOST.
- Railway variables: SITE_URL=https://www.priceofsport.com, CANONICAL_HOST=www.priceofsport.com
- Sitemap dates are real: player and club pages use the club's last finished match, gameweek pages the day that gameweek ended (site_pages.page_dates).
- IndexNow: after each refresh on the live domain, server.py tells Bing and other IndexNow engines which pages changed. The key file is /cf7abdfe87c1a4da0e89a01596b80a73.txt.
- docs/seo-plan.md and docs/ai-search-plan.md hold the SEO and AI-search plans; docs/llms.txt.draft is a draft llms.txt.
