# Price of Sport: SEO plan (launch, November 2026)

Site: https://www.priceofsport.com (www is canonical). Market: UK. Football (Premier League) first, golf next.

**About the numbers.** Volumes are Ahrefs UK (GB) monthly search estimates and KD is Ahrefs Keyword Difficulty (0-100). Both are model outputs, not counts. Low-volume figures (under 100) can be off by 2x or more, and player demand jumps around transfers and contract news. "TP" is traffic potential: the estimated traffic the #1 page gets from all the keywords it ranks for. Treat everything here as a way to rank priorities, not as a traffic forecast.

---

## 0. The short version

1. **Pages built from the data are the moat.** Almost every salary query has KD 0-10, and the current results are thin listicles and tabloid stories. ~160 player pages and 20 club pages, refreshed daily, can win the long tail.
2. **Club pages have more demand than most player pages.** "arsenal wages" (1,400) plus "arsenal salaries" (500) plus "arsenal wage bill" (600) is about 2,500 a month for one page. Man City, Chelsea and Liverpool are each about 1,600-1,700.
3. **The biggest gap is a "highest paid Premier League players" page.** That cluster is about 1,900/mo at KD 12-22, and the head term "highest paid footballer" is 5,900/mo at KD 24-30.
4. **Fix before launch:** canonicals and the sitemap currently point at the Railway host (`SITE_URL` default), the brand in titles and OG is still "Pay Per Minute", the app shell has no meta description or canonical, and the old root URLs need 301s.

---

## 1. Keyword map

### 1.1 By page type

| Page | Primary (GB vol / KD) | Secondary (vol / KD) |
|---|---|---|
| `/` brand home | brand "price of sport" (new brand, no volume yet) | footballer salary 300/26 · how much do footballers earn 60/0 · salary sport 500/16 (navigational to a competitor, so expect little) |
| `/premier-league/` app | premier league salaries 250/21 (TP 1,500) | premier league player salaries 30/27 (TP 2,100) · footballers wages 150/45 · football wages 100/38. Mostly brand/return traffic: the hash views cannot rank on their own (see 5.7) |
| `/premier-league/wages/` hub | premier league wages 350/19 (TP 2,100) | premier league salaries 250/21 · premier league wages table 150/22 · premier league wage bills 600/15 · premier league wage bill table 300/? · premier league wage bill 100/11 |
| `/premier-league/players/<slug>/` | `<player> salary` | `<player> wages` · `how much does <player> earn` · `<player> salary per week` · `<player> contract` |
| `/premier-league/clubs/<slug>/` | `<club> wages` | `<club> salaries` · `<club> wage bill` · `<club> highest paid player` |
| `/premier-league/manager-salaries/` | premier league manager salaries 300/4 | highest paid premier league managers 200/0 (TP 500) · highest paid manager in premier league 150/13 · arteta salary 700/2 · how much does arteta earn 100/4 |
| `/premier-league/team-of-the-week/` (+ `/gameweek-N/`) | premier league team of the week 400/0 | fpl team of the week 200/40 · premier league team of the season 1,000/2 (seasonal, May) |
| `/premier-league/north-south-divide/` | no measurable search demand ("north south divide football" 0) | a page for PR and links, not search. Pitch it to regional press |
| `/premier-league/higher-or-lower/` | football higher or lower 200/0 | higher or lower football 150/0 |
| `/premier-league/imposter/` | football imposter game 250/0 (TP 500) | — |
| `/premier-league/guess-the-wage/`, `/daily/`, `/draft/`, `/what-costs-more/` | premier league quiz 1,600/2 (TP 7,600), via a games hub | football quiz 25,000/23 (hard, broad) · football daily game 20 · football wordle 4,300/48 and guess the footballer 5,600/40 (different game formats, so don't target them directly) |
| `/about/` | brand and E-E-A-T, no target | "how are footballer wages calculated" type questions |

### 1.2 Player pages: where the demand is

Combined monthly GB volume across `salary`, `wages` and `how much does X earn` (figures marked * come from the earlier research):

| Player | salary | wages | other | Total | Note |
|---|---|---|---|---|---|
| Erling Haaland | 1,700/1* | 900/6 | how much does haaland earn 60 (TP 1,900) | **~2,660** | top priority |
| Bukayo Saka | 1,200/3* | 150/0 | how much does saka earn 30 | **~1,380** | |
| Declan Rice | 800/0* | 200/0 | | **~1,000** | |
| Cole Palmer | 350/0* | 250/0 | | **~600** | |
| Bruno Fernandes | 200/1 | 150/0 | how much… 30 | ~380 | |
| Marcus Rashford | 100/0 | 150/0 | | ~250 | |
| Mason Mount | 200/0 | 50/0 | | ~250 | |
| Rúben Dias | 200/0 | — | | ~200 | |
| Alexander Isak | 90/0 | 100/0 | | ~190 | |
| Phil Foden | 60/0 | 100/0 | | ~160 | |
| Jordan Pickford | 150/0 | — | | ~150 | |
| Gianluigi Donnarumma | 150/0 | — | | ~150 | |
| Reece James | 100/0 | 30/0 | | ~130 | |
| Virgil van Dijk | 80/0 | 50/0 | | ~130 | |
| Viktor Gyökeres | 70 | 60 | | ~130 | KD not yet measured |
| Eberechi Eze | 100/0 | 10 | | ~110 | |
| Grealish, Szoboszlai, Šeško, Odegaard, Doku, Wirtz | 20-60 each | | | 40-80 each | Grealish has TP 500 |
| Havertz, Mbeumo, Caicedo, Saliba, Cunha, De Ligt, Cherki, Maddison, Kudus, Gibbs-White | ≤40 | | | ≤60 each | long tail |

Takeaways:
- The **top 4 players add up to about 5,600/mo**, roughly two thirds of the player demand measured. Hand-polish these four pages (see 3.8).
- **"wages" matters as much as "salary"** (Haaland 900, Palmer 250, Rice 200). Use both words on every player page: "salary" in the title and H1, "wages" in the meta description, an H2 and an FAQ.
- **Salah**: salary 250/1 and wages 100/1, but he is not in `wages.csv`. If he has left the Premier League, keep his old URL as a "former Premier League player" page rather than a 404 (the same applies to anyone who leaves).
- KD is 0-6 almost everywhere, so **these pages can rank on the strength of the content alone**. Freshness (daily per-minute figures) is the edge over static listicles.

### 1.3 Club pages: demand for all 20 clubs

`wages` + `salaries` + `wage bill` (GB vol), in priority order:

| Club | wages | salaries | wage bill | highest paid player | ≈ Total |
|---|---|---|---|---|---|
| Arsenal | 1,400/5 | 500/5 | 600/13 | 150/0 | **2,650** |
| Manchester City | 1,000/3 | 400/4 | 300/7 | 60/5 | **1,760** |
| Liverpool | 900/13 | 400/14 | 400/12 | 20 | **1,720** |
| Chelsea | 900/7 | 300/6 | 400/8 | 60/4 | **1,660** |
| Manchester United | 500/8 ("man utd") | 150/18 | 200+150 | 10 | **1,010** |
| Aston Villa | 500/2 | 250/3 | 60 (TP 500) | 40 | 850 |
| Tottenham | 350/4 | 150/9 ("spurs") | 70/14 | 30 | 600 |
| Newcastle | 300/4 | 150/3 | 100/3 | 20 | 570 |
| Everton | 300/3 | 150/3 | 90/3 | 30 | 570 |
| Crystal Palace | 250/2 | 150/2 | 80/2 | — | 480 |
| Sunderland | 200/0 | 80/0 | 80/0 | 20 | 380 |
| Leeds United | 100/10 | 150/5 | 50/3 | 30 | 330 |
| Nottingham Forest | 150/1 | 100/0 | 50/0 | — | 300 |
| Hull City | 200/0 | 90/0 | — | — | 290 |
| Fulham | 150/2 | 80/1 | 50/2 | — | 280 |
| Brighton | 100/0 | 60/0 | 40/0 | — | 200 |
| Brentford | 100/2 | 80/0 | — | — | 180 |
| Coventry City | 100/0 (+ "coventry wages" 60) | — | — | — | 160 |
| Bournemouth | 90/2 | 60/2 | — | — | 150 |
| Ipswich Town | 60/0 | 70/0 | — | — | 130 |

Takeaways:
- **The 20 club pages together are about 14,000/mo**, more than all the player pages combined. They deserve as much care as the player pages.
- **"Wage bill" is a big intent** (Arsenal 600, Chelsea and Liverpool 400). Honesty caveat: our club totals cover only the **tracked players (4-14 per club)**, not the full squad. Either label it plainly ("wages of the N players we track") or add each club's full wage bill from its latest published accounts, with source and year. Don't call a partial sum the "wage bill".
- **Use the search wording in slugs and copy.** People search "man city", "man utd" and "spurs". Keep the official names in URLs (`manchester-city`) but put the short forms in the H1 kicker, the first paragraph and the FAQs.

---

## 2. Titles, meta descriptions, H1 and the answer paragraph

Rules: UK English, `£` and `k`, season written as `2026/27`. Titles should be about 60 characters or fewer (Google cuts by pixel width). Add "| Price of Sport" **only when the whole title still fits**. The number is the hook, so it goes first. Current titles run to 86 characters (for example the Haaland page), so the end, including the brand, is being cut off.

| Page | Title template (example) | Meta description template (≤155) |
|---|---|---|
| Home | `Price of Sport: what footballers are paid per minute` | `What Premier League players and managers really earn: per week, per minute played, per goal and per point. Updated daily. Golf coming soon.` |
| App | `Premier League pay per minute {season}: every player` | `Compare what every Premier League player is paid per minute, per goal and per point, by club and position. Live from FPL stats, updated daily.` |
| Wages hub | `Premier League wages {season}: every player's salary` (≈54) | `Premier League wages table for {season}: {N} players' reported salaries ranked, from {top} at {£k} a week, plus pay per minute and club wage bills.` |
| Player | `{Name} salary {season}: {£k} a week, {£ppm} per minute` (Haaland ≈62). If it is over 62, drop "per minute" and use `{£k}/wk` | `How much does {Name} earn? {Club}'s {pos} is paid a reported {£wk} a week ({£yr} a year): {£ppm} per minute played and {£pg} per goal this season.` |
| Club | `{Club} wages {season}: player salaries & wage bill` (Arsenal ≈50) | `{Club} wages {season}: every tracked player's weekly salary, who's the highest paid ({top}, {£k}/wk) and what the club pays per minute and per goal.` |
| Manager salaries | `Premier League manager salaries {season}: who earns most?` | `All 20 Premier League manager salaries for {season}, ranked. {Top} leads on {£m} a year. Plus cost per point and per win this season.` |
| Team of the week | `Premier League team of the week: GW{n} Value XI` | `Gameweek {n}'s Premier League team of the week, picked on match rating v wage: the best-value XI, the most overpaid XI and who was paid to sit out.` |
| North v South | `North v South: who pays more per minute? {season}` | as now, shortened |
| Higher or lower | `Football Higher or Lower: Premier League wages game` | `Is he paid more or less per minute than the last player? Play the Premier League higher or lower game. Free, no sign-up.` |
| Imposter | `Football Imposter Game: spot the overpaid player` | |
| Guess the wage | `Guess the Wage: Premier League salary quiz` | |
| Daily | `Daily Premier League quiz: the football money game` | |
| Draft | `Wage-cap draft: build a Premier League XI on a budget` | |
| What costs more | `What costs more? Footballer wages v real prices` | |
| About | `About Price of Sport: sources and methodology` | |

**H1 pattern.** Keep it short and keyword-led: `{Name} salary`, `{Club} wages {season}`, `Premier League wages {season}`, `Premier League manager salaries`.

**First paragraph (the "answer").** This is what Google lifts for featured snippets and AI Overviews. The template already has `p.answer`; keep it to one or two sentences, 40-60 words, and lead with the exact number:
- Player: "**{Name} earns a reported £525,000 a week** (about £27.3m a year) at Manchester City. That works out at **£7,498 for every Premier League minute** he has played in 2026/27, and £X per goal."
- Club: "**Arsenal pay their {N} tracked first-team players a combined £X a week.** Kai Havertz is the highest paid on £280k a week, and the club pays £Y per Premier League minute."
- Hub: "**The highest-paid Premier League player in 2026/27 is Erling Haaland on £525,000 a week.** The average across the {N} players we track is £Xk a week."

Always add a visible "Last updated {date}" line and say plainly that wages are reported estimates. Both help trust, and the date helps the page get re-crawled.

---

## 3. Content gaps: new pages worth building

In priority order. "Build" means a static page generated by `site_pages.py` from the existing data unless it says otherwise.

### 3.1 Highest paid Premier League players: `/premier-league/highest-paid-players/` (top priority)
Evidence: highest paid premier league players 1,100/20 (TP 1,800) · highest paid player in premier league 300/22 · highest paid premier league player 200/22 · highest paid footballer in premier league 150/12 · highest paid player in the premier league 100/22 · highest paid english footballer 150/4. **Cluster ≈1,900/mo.**
Brief: a ranked top 20 (`ItemList` schema) with weekly, yearly and per-minute pay and £ per goal. Open with the answer line (#1, with the figure), then the table, then a "biggest risers since last season" box, splits by position (highest paid goalkeeper, defender and so on, as H2s) and links to every player page.

### 3.2 Highest paid footballer (world, per week): `/highest-paid-footballers/`
Evidence: highest paid footballer 5,900/24-30 · who is the highest paid footballer 700/17 · highest paid footballer in the world 600/18 (TP 2,100) · highest paid footballer per week 500/27 · highest paid football player 500/22 · highest paid footballers 350/34.
Brief: the intent is global (Ronaldo, the Saudi Pro League, Mbappé), so a Premier League-only list won't satisfy it. Add a curated top 20 worldwide (a new `world_wages.csv` with sources), shown per week and per minute, with the top Premier League earners marked. **This needs new data and the KD is higher, so build it after launch (weeks 3-6).** It sits at the root because it is cross-league, like the brand.

### 3.3 Average Premier League salary: `/premier-league/average-salary/`
Evidence: average premier league salary 700/10 · average premier league player salary 150/0 · average footballer salary 150/0 · average premier league wage 100/9 (TP 1,600) · how much do premier league players earn 100/22 (TP 2,100) · how much do footballers earn 60/0. **Cluster ≈1,250/mo.**
Brief: mean and median weekly wage of the tracked players, broken down by club, position and age band. Compare with the UK average salary (£37k, already in `UNITS`) and show how long the median player takes to earn it. Caveat up front: tracked players lean towards the higher earners, so cite a published league-wide figure alongside ours.

### 3.4 Premier League wage bills: fold into the hub, and also build `/premier-league/wage-bills/`
Evidence: premier league wage bills 600/15 · wage bill table 300 · wage bill 100/11 · highest wage bill premier league 80, plus the club "wage bill" terms in 1.3 (about 2,500/mo across clubs).
Brief: one row per club, with the wage bill from the latest published accounts (year, source) and our tracked-player weekly total. Add a chart of **wages against league position** (this answers the "wages vs league position" idea; no measurable search volume, but strong for PR and links). Link every row to its club page.

### 3.5 Highest paid player at each club: build as **sections on the club pages, not a new page**
Evidence: arsenal highest paid player 150/0 (TP 450) · man city 60 (TP 800) · chelsea 60 (TP 300) · liverpool 20 (TP 400) · newcastle 20 · villa 40 · everton 30 · leeds 30 · spurs 30. The roundup phrase "highest paid player at each premier league club" shows 0.
Brief: on each club page add an H2 "Who is {Club}'s highest paid player?" with a one-line answer (already in the player-page FAQ; repeat it here). Optionally add one roundup table on the 3.1 page.

### 3.6 Managers: upgrade the existing page, then add manager profiles
Evidence: pep guardiola salary 3,200/4 · guardiola salary 200/0 · arteta salary 700/2 · how much does arteta earn 100/4 · highest paid football managers 600/0 · highest paid manager in the world 300/2 · highest paid managers 250/0 · highest paid premier league managers 200/0 · highest paid manager in premier league 150/13 · carrick 80 · xabi alonso 70 · maresca 30 · pochettino 30.
Brief: (a) re-title `/manager-salaries/` so it also targets "highest paid Premier League managers". (b) Add `/premier-league/managers/<slug>/` profile pages (salary, £ per point, £ per win), starting with Arteta. (c) Guardiola is no longer in `managers.csv`, but at 3,200/mo his name alone outweighs most player pages. A "highest paid football managers in the world" page (`/highest-paid-managers/`) with Guardiola listed (current role, source) would capture this. Needs new data, so it is medium priority.

### 3.7 Premier League prize money: `/premier-league/prize-money/`
Evidence: premier league prize money 1,700/10 · premier league net spend 350/29 · transfer spending 50 (TP 500).
Brief: merit payments by finishing position plus the TV and facility-fee split, using the latest published figures, with "£ per point" for each club joined to our points data. It fits the "Price of Sport" brand and is the natural bridge to golf prize money.

### 3.8 Hand-polish the top four player pages (Haaland, Saka, Rice, Palmer)
These four pages carry about 5,600/mo. Add 150-250 words of written context below the data: contract length and expiry, how the deal compares with his teammates, the history of his wage, and where the reported figure came from (links to the sources). Add a "how much does {name} earn a second, minute, day, year" box, which feeds "how much does haaland earn" (TP 1,900).

### 3.9 Games hub: `/premier-league/games/`
Evidence: premier league quiz 1,600/2 (**TP 7,600**) · football imposter game 250/0 · football higher or lower 200/0 + higher or lower football 150/0 · football quiz 25,000/23 (broad, long-term).
Brief: a hub titled "Premier League quiz games: guess the wage, higher or lower & more", with a card per game, a short how-to for each, and today's daily puzzle teaser. Give each game page 80-150 words of crawlable intro text plus FAQ. Right now they are almost all JavaScript.

### 3.10 Seasonal and adjacent pages (lower priority)
- **Premier League team of the season** (1,000/2, peaks in May): a Value XI and Overpaid XI for the season at `/premier-league/team-of-the-season/{season}/`. Cheap to build from the gameweek data, so have it live by April.
- **FPL price changes** (52,000/5 from earlier research; "fpl price changes today" 90/7): very large, but searchers mostly want *predictions*, and dedicated FPL tools own the results. A daily "who rose and fell, and their £ per minute" page from the FPL `cost_change_event` field is cheap and on-theme. Test it, but don't count on it.
- Championship wages (150/7) and highest paid championship player (350/2), plus highest paid women footballer (900/3): good next football expansions once there is data.
- **Golf (next vertical)**: masters prize money 4,600/6 · liv golf prize money 500/5 · golf prize money 300/9 · pga tour prize money 150/41 · open championship prize money 100/9 · liv golf salaries 20. Lead with tournament prize-money pages (`/golf/masters/prize-money/`) and their "per stroke" and "per round" angle, built before each major (the Masters is in April, so be live by March). LIV pages come second.

---

## 4. Internal linking plan

**Hub-and-spoke structure**
```
/ (brand home)
└── /premier-league/            (app)
    ├── /premier-league/wages/  (main hub: links to all 20 clubs + every player in the table)
    │   ├── /clubs/<club>/      (links to every tracked player at the club + the 19 other clubs)
    │   │   └── /players/<p>/   (links up to club + hub; across to 8 "paid like" players and teammates)
    ├── /highest-paid-players/, /average-salary/, /wage-bills/   (new hubs, link into players/clubs)
    ├── /manager-salaries/ → /managers/<m>/ (new) → their club page
    ├── /team-of-the-week/ → /gameweek-N/ → each XI player's page
    └── /games/ (new) → each game
```

**Rules**
1. **Breadcrumbs everywhere**, visible and in JSON-LD: `Home > Premier League > Wages > {Club} > {Player}`. Today's crumbs skip the "Premier League" level; add `/premier-league/`.
2. **Every player and club name in any table links to its static page.** That covers the hub, team of the week, managers (link to the club), north-south, and the new hubs. Today's game pages link nowhere useful.
3. **Games to stats pages**: on every game's results screen, link each player shown to `/premier-league/players/<slug>/` ("See Haaland's salary"). This turns game traffic into page views and passes internal links to the money pages. The daily challenge's share text should link to `/premier-league/daily/`.
4. **Player pages**: keep "Paid like {Name}" (8 links) and the club table; also add "Highest paid at {Club}" and "Next/previous in the wages table" links. Link the top four (Haaland, Saka, Rice, Palmer) from the home page.
5. **Home page**: link to the wages hub, the top 4 clubs, the top 4 players, highest-paid players, manager salaries, games and team of the week. A short "Golf: coming soon" block should **not** link to an empty `/golf/` page until that page has content.
6. **Footer** (sitewide): wages table, highest paid players, manager salaries, all 20 clubs (a compact list), games, about.
7. **The navigation currently points to hash views** (`/premier-league/#players` and so on). Keep them for users, but make sure each view also has a crawlable static equivalent linked somewhere in plain HTML (see 5.7).

**Anchor text**
- Use the target query, varied naturally: "Haaland's salary", "Erling Haaland wages", "how much Haaland earns". For clubs: "Arsenal wages", "Arsenal's wage bill", "Arsenal player salaries".
- Never use "click here" or "more". Don't repeat the exact same anchor 50 times on one page; in tables the player name alone is fine as the anchor.
- One link per target per block. Bare links in the body are fine; avoid footer keyword stuffing.

---

## 5. Technical launch checklist

### 5.1 Canonical host and environment (blocking)
- [ ] Set `SITE_URL=https://www.priceofsport.com` on Railway. The default in `site_pages.py` is `https://web-production-3f6f022b.up.railway.app`, so **canonicals, the sitemap and robots.txt currently point at the Railway host.**
- [ ] Set `CANONICAL_HOST=www.priceofsport.com`. `server.py` only 301s the apex and www. Extend it so **any other host (including `*.up.railway.app`) 301s to www**, but leave `/health` alone. Otherwise Google may index the Railway copy.
- [ ] HTTPS only; apex to www with one 301 (no chains); HSTS once stable.
- [ ] Rebrand: `og:site_name`, the `| Pay Per Minute` title suffix, the nav brand, the footer "Pay Per Minute home" link, and game `<title>`s (`· Pay Per Minute`) all need to say Price of Sport.
- [ ] The app shell (`index.html`) has only `<title>Pay Per Minute</title>`: no meta description, canonical or OG tags. Add them for `/` and `/premier-league/`.

### 5.2 Redirects from old paths (301, path-preserving)
| Old | New |
|---|---|
| `/players/<slug>/` | `/premier-league/players/<slug>/` |
| `/clubs/<slug>/` | `/premier-league/clubs/<slug>/` |
| `/premier-league-wages/` | `/premier-league/wages/` |
| `/premier-league-manager-salaries/` | `/premier-league/manager-salaries/` |
| `/team-of-the-week/` and `/team-of-the-week/gameweek-N/` | `/premier-league/team-of-the-week/…` |
| `/north-south-divide/` | `/premier-league/north-south-divide/` |
| `/game/` | `/premier-league/higher-or-lower/` |
| `/daily/`, `/draft/`, `/guess-the-wage/`, `/imposter/`, `/what-costs-more/` | `/premier-league/<same>/` |
| `/*.html` game files if they were ever linked (`/game.html`, `/costs-more.html`…) | their new page |
| `/pay-per-minute/…` (README mentions a GitHub Pages path; check whether it was ever live) | the matching new path |

- Handle redirects in `server.py` before static serving: a prefix map plus a regex for `gameweek-N`. Keep query strings (for example `/draft/?xi=` share links).
- **Old hash links** (`/#players`, `/#value`…) can't be redirected on the server because browsers don't send the fragment. Add a tiny script on the new home page: if `location.hash` is one of the app views, `location.replace('/premier-league/' + location.hash)`.
- Missing pages should return a real **404 status** with a helpful page (search box, wages hub link), not a 200.
- When a player leaves the Premier League, **keep his page** (it still gets searches) and mark it "former Premier League player", linking to his old club. Never change a slug once published.

### 5.3 Sitemap and robots
- [ ] The sitemap already lists the new paths. Add `/`, `/premier-league/`, `/about/`, the games and new pages. Use a real `lastmod` per page (the date its data changed), not the build date on every URL. If every page always says "today", Google learns to ignore it.
- [ ] Split into sitemap index → `players.xml`, `clubs.xml`, `pages.xml`, `gameweeks.xml` so Search Console reports indexing per section.
- [ ] robots.txt: `Allow: /`, `Sitemap: https://www.priceofsport.com/sitemap.xml`. Don't block `/data.json` (the app needs it to render), but it doesn't need to be in the sitemap.
- [ ] Gameweek pages: index the latest and the archive, but give each archived gameweek unique intro text (who topped it, the biggest flop). Otherwise 38 near-duplicate pages per season look thin.

### 5.4 Structured data (beyond FAQPage and BreadcrumbList)
- **Home**: `WebSite` (name "Price of Sport", url) and `Organization` (name, logo, `sameAs` social profiles).
- **Player**: `ProfilePage` whose `mainEntity` is a `Person` (name, `jobTitle` "Footballer", `affiliation`/`memberOf` → `SportsTeam`, `nationality`, `image` if licensed) plus `dateModified`.
- **Club**: `SportsTeam` (name, `sport` "Football", `memberOf` → `SportsOrganization` "Premier League", `athlete` → list of Person with links).
- **Ranked pages** (wages hub, highest paid, managers, team of the week): `ItemList` with `ListItem` → url of each player or club page.
- **Wages hub or /about/**: `Dataset` (name, description, `creator`, `temporalCoverage` "2026/2027", `variableMeasured`, licence, `distribution` CSV if you publish it). This gets you into Google Dataset Search and builds authority.
- **Games**: `WebApplication` (`applicationCategory` "GameApplication", `offers` price 0).
- Note: since 2023 Google shows FAQ rich results **only for authoritative government and health sites**. Keep the FAQ JSON-LD (it is harmless and helps AI answers), but don't expect FAQ snippets. Breadcrumb rich results still show.
- Validate with the Rich Results Test and the Schema Markup Validator before launch.

### 5.5 Open Graph and social images
- Pages currently use `twitter:card summary` with **no `og:image`**. Generate a 1200×630 PNG per player and club at build time (Pillow): the name, club colour (`CLUB_COLOURS`) and the big number ("£7,498 per minute"). Also make one for each hub and game, plus a default brand card.
- Switch to `twitter:card summary_large_image` and add `og:image`, `og:image:width/height`, `og:image:alt` and `og:locale en_GB`.
- The daily, imposter and draft share links should unfurl with a results image. Shared results are the main way these games spread.

### 5.6 Page speed (Core Web Vitals)
- Static pages are light (the Haaland page is about 44 KB of HTML with inline CSS). That's good.
- `SimpleHTTPRequestHandler` **does not gzip or Brotli-compress**, and the app loads a 200 KB `data.json` plus a 93 KB `index.html`. Put **Cloudflare (free) in front**: compression, HTTP/2 and HTTP/3, edge caching (respect the existing `max-age=300`), and automatic image optimisation for OG cards.
- Google Fonts: preload or self-host the one or two weights you use, with `font-display: swap`. Avoid layout shift on the big hero numbers by reserving space.
- `/premier-league/`: render the default table into the HTML at build time so LCP doesn't wait for `data.json`. That also helps crawlers (5.7).
- Long-cache any hashed static assets (`max-age=31536000, immutable`).

### 5.7 Hash-based app views
- Google ignores everything after `#`, so `/premier-league/#value` and `/premier-league/#managers` are **one URL** to Google. That is fine, as long as nothing important lives *only* in a hash view.
- Map each view to a crawlable static page and link it in plain HTML from the app:
  - `#players` → `/premier-league/wages/` · `#clubs` → club pages / `wage-bills` · `#managers` → `/manager-salaries/` · `#divide` → `/north-south-divide/` · `#xi` → `/team-of-the-week/`
  - `#value` and `#actions` have **no static page**. Consider `/premier-league/best-value-players/` and `/premier-league/cost-per-goal/`. These are not keyword-validated yet (check volume first); they are mainly shareable and linkable assets.
  - `#team`, `#bench`, `#you` are interactive and can stay hash-only.
- `/premier-league/` canonical = itself (no hash). Don't switch to `#!` or pushState routes unless each route gets server-rendered HTML.

### 5.8 Search Console and Bing setup (launch day)
1. **Google Search Console** → Add property → **Domain property** `priceofsport.com` (DNS TXT record at the registrar; this covers www, the apex, http and https). Optionally also add a URL-prefix property for `https://www.priceofsport.com/`, so you can inspect URLs quickly.
2. Submit `https://www.priceofsport.com/sitemap.xml` (the index).
3. URL Inspection → "Request indexing" for `/`, `/premier-league/`, `/premier-league/wages/`, the top 4 player pages and the top 4 club pages.
4. If the Railway host was ever indexed, add it as a URL-prefix property only to verify that the redirect is being picked up. Don't use the Removals tool on the main domain.
5. **Bing Webmaster Tools** → "Import from Google Search Console" (fastest), or verify by DNS. Submit the sitemap and turn on **IndexNow**: publish the key file at the root, and ping IndexNow from `server.py` after each refresh with the URLs whose data changed. Bing also powers DuckDuckGo, Ecosia and parts of ChatGPT search.
6. Set up GA4 or a privacy-friendly analytics tool, and annotate the launch date.
7. Weekly for the first 8 weeks: check Pages (indexed / "Crawled – currently not indexed"), Core Web Vitals and Enhancements (Breadcrumbs), plus queries for the top 20 pages.

---

## 6. Top 10 actions, in priority order

| # | Action | Why / evidence | Effort | Expected impact |
|---|---|---|---|---|
| 1 | Set `SITE_URL` / `CANONICAL_HOST`, 301 every non-www host (including Railway) to www, and rebrand titles and OG to Price of Sport | Canonicals and sitemap currently point at the Railway host, so new pages may never consolidate on the real domain | S | **Critical**: blocks everything else |
| 2 | 301 map for all old root paths, the home-page hash shim and a real 404 | Keeps any existing links and indexing; avoids soft 404s | S | High (protects existing equity) |
| 3 | Shorten title templates to about 60 characters; meta descriptions using both "salary" and "wages"; tighter answer paragraph | 86-character titles are truncated; "wages" carries 900/mo for Haaland alone | S | High: CTR on all ~180 pages |
| 4 | Upgrade the 20 club pages: "wage bill" and "highest paid player" H2s, short forms (Man Utd, Spurs), clearly labelled tracked-player total plus the official accounts figure | About 14,000/mo across clubs, KD 0-18 | M | **High**: largest page-type cluster |
| 5 | Build `/premier-league/highest-paid-players/` | ≈1,900/mo cluster, KD 12-22 | S | High |
| 6 | Search Console (domain property) + Bing (import + IndexNow) + sitemap index with real `lastmod` | Faster discovery of ~200 URLs, per-section indexing reports | S | High (speed to index) |
| 7 | Hand-polish Haaland, Saka, Rice and Palmer pages; per-page OG images | ~5,600/mo for four pages; images drive social CTR | M | Medium-high |
| 8 | Structured data: WebSite/Organization, Person/ProfilePage, SportsTeam, ItemList, Dataset | Entity clarity, Dataset Search, AI answers | M | Medium |
| 9 | `/premier-league/average-salary/` and `/wage-bills/` (with the wages-vs-league-position chart for PR) | ≈1,250 + ≈1,000/mo, KD ≤15; the chart earns links | M | Medium |
| 10 | Games hub targeting "premier league quiz", crawlable intros on game pages, game results linking to player pages; Cloudflare in front | 1,600/mo at KD 2 (TP 7,600); turns game traffic into salary page views; compression | M | Medium |

**Next (weeks 4-12):** manager profiles and a world managers page (Guardiola 3,200/mo), a world highest-paid footballers page (5,900/mo, needs non-Premier League data), Premier League prize money (1,700/mo), team of the season by April, and golf prize-money pages (Masters 4,600/mo) by March.

**Measuring success:** at 4 weeks, more than 90% of sitemap URLs indexed. At 8 weeks, top-10 positions for at least 10 "<player> salary" and "<club> wages" terms. At 12 weeks, the wages hub in the top 20 for "premier league wages". Track these in GSC and with an Ahrefs rank-tracker project once there is a baseline.

---
*Keyword data: Ahrefs Keywords Explorer, country GB, pulled 30 Nov 2026, plus figures from earlier research marked \*. Volumes are estimates. Blank KD means Ahrefs had no SERP data (usually very low volume).*
