# PROGRESS.md

> The handoff between sessions. Claude reads this at the start and updates it at the end.
> Keep it current, not historical. Trim old "Done" items once they're in git history. Aim for under ~1 page.

**Last updated:** 2026-12-11 - Search click-through fixes: player titles and answers rewritten, contract dates added, JS link and favicon fixes.

## Current focus
Complete and correct Premier League data, then growth features. "Done" for the data task means every player who has played a league minute this season has a sourced wage (or is listed in the audit report as having no reliable source), and every existing wage has been checked and corrected where needed.

## In progress
- [x] **Whole-squad wages, Capology pass** (8 Dec 2026): Layton saved all 20 Capology club pages (2026-27, weekly gross fixed). Applied: 158 wages changed to Capology's current figure, 175 confirmed and relabelled, 47 added, 7 departed rows removed. Now **534 players**, `build.py` 0 unmatched. Kept against Capology: Rice £300k and Tonali £275k (newer press reports), Grealish £300k (Capology's split adds to the same). Full table in the "Capology club pages" section of `pay-per-minute/docs/wage-audit-2026-12.md`. Optional: Layton spot-checks the biggest moves there (Suzuki £15k to £110k, Doku £280k, Berge £120k, Van de Ven down to £130k). The leftover "doubtful rows" from earlier turns are mostly settled by this pass. A cold render now takes about 78s for 750 pages.
- [ ] **All players in, every wage checked** (was Next up 1). Working record: `pay-per-minute/docs/wage-audit-2026-12.md`. **Deployed 4 Dec 2026** (merged into `claude/great-thompson-s0t9jj` and main, together with a parallel session's turn 1, commit `7a6d64a`; see the "Merged" section of the audit doc). An independent verification pass on 4 Dec re-checked 108 figures: 7 fixed (Isak, A.Becker, Marmoush, Thiago, Gelhardt, Kevin; Touré removed), 26 still doubtful and listed in the audit doc. 401 rows.
  - *Done (3 Dec, turns 1 to 3)*: all 162 missing players researched: 87 added, 69 held back with reasons, 6 have left the league (398 rows, `build.py` 0 unmatched, 610 pages render). All 311 original rows checked against current Capology/Spotrac/Salarysport club lists: 194 confirmed, 78 corrected, 11 relabelled, 11 proposed changes not applied, 28 doubtful but kept. Palmer's note in `player_notes.json` updated to match.
  - *Caveat*: every audit figure was read from search snippets (capology.com, spotrac.com, fbref.com and bet365 News cannot be fetched here). Layton to spot-check the biggest changes on the pages themselves: Rogers £280k, Caicedo £250k, Palmer £220k, João Pedro £200k, A.Becker £250k, Foden £300k, Mount £150k.
  - *7 Dec check*: `build.py` shows 0 unmatched and 4 rows for players who have since left (Sánchez CHE, loan to Como; Beto EVE, to Fiorentina; Millar HUL, loan to Birmingham; Woltemade NEW, loan to Juventus). The build skips them automatically; delete their rows in the next wage session.
  - *Left over (optional follow-up session)*: the 11 unapplied proposals and 28 doubtful rows (Van de Ven, Szoboszlai, Gakpo, Wirtz, Henderson (CRY), Maguire, Suzuki, Doku, Hall, Roefs and others: new contracts, or list figures that may include bonuses); second pass on the 69 held-back players; add Dowman (ARS) after his professional deal starts on 31 Dec 2026.
  - *Method notes*: Capology and Spotrac 2026/27 lists were revised upward in autumn 2026 (Chelsea and Forest most), so July/August snapshots (The National, bet365 News, Football Whispers) run low. Capology player profiles go stale after transfers; club pages are current. Salarysport is erratic: never add or change on it alone. A web search limited to spotrac.com for "2026-27 <club> payroll <player names> weekly" returns per-player figures in snippets.
- [ ] **Season simulator game** (`pay-per-minute/season.html`, `/premier-league/season-simulator/`). Built and **deployed 4 Dec 2026** (`50e7d19`); live play-through checked. Waiting on Layton's feedback from playing it. Sign an XI from shortlists of five (two reshuffles), simulate 38 games against the other 19 clubs' most-used elevens. Two aims: win the league on the lowest wage bill, get relegated on the highest. Daily draw (same shortlists for everyone) or random; records saved in the browser; share link replays the season. Inspired by 38-0.app's genre only: own name, look, draft mechanic and data. Deployed 4 Dec (`8671e6d`): the **daily season** at `/premier-league/daily-season/` (same `season.html`, rendered by `daily_season()` in `site_pages.py`; one draw a day, one go per aim, its own "today" leaderboard; free play is always a random draw). A Railway volume `leaderboard` (1 GB, `/data`) was attached to `web` on 4 Dec to keep scores across deploys. Added 4 Dec (deployed): a January transfer gamble (sell one, sign one of three at random; wage bill is the average of the two halves) and an anonymous leaderboard (all time and today's draw, per aim). `season_sim.py` is a Python copy of the browser simulation that re-plays every submitted season (1,500 test seasons matched exactly); change both together. Scores need a Railway volume attached to the `web` service to survive deploys (the code picks up `RAILWAY_VOLUME_MOUNT_PATH` by itself; no variables to set). Ideas not built: a third "survive on a shoestring" aim, a custom share card.
- [ ] **Search Console "Redirect error" (7 bare-domain URLs crawled on 30 Nov, mid-migration)**. Fixed server-side (`451c0d5`, `d4d1548`): every bare-domain or old URL now reaches its page in one hop. Waiting on Layton to click "Validate fix". Nothing more to do unless the errors come back.

## Next up (in priority order, one session each)
0. **Watch for recovery** (weekly, via Windsor Search Console): positions on player pages, compared with before the 14 Dec drop (position about 9, 4-7k impressions a day). Core-update drops are usually only reassessed at the next core update. Don't add more template pages (manager pages, club rankings) until positions recover.
1. **Write-ups for the next 50 most-searched players** (second 50 done 23 Dec; a third round only once Search Console shows which pages earn impressions again) (same method as 21 Dec: research agents in batches of about 17, every claim sourced, Capology's current figure stated where outlets differ; check against Layton's Capology export before changing any wage). Adds unique content where Google demoted the site.
2. **Wage fixes from the 21 Dec audit** (`docs/wage-audit-2026-12.md`): Maguire (reported pay cut to £100-120k), the Capology-vs-press gaps (Alisson, Bruno, Wirtz, Kerkez) and the ten figures with no press support (Bouaddi first). Add Max Dowman once his professional deal (from 31 Dec) has a sourced wage. The 5 Jan wage check may cover some of this; review its PR first.
4. **"Would you rather" social cards**: square images (`og.py`, like `og.social`) pairing a football and a golf figure. Only worth it once there's a social account to post them.
5. **Spare domains**: `www.priceofsport.co.uk` has a TLS error; move it to Cloudflare like the main domain if it's worth keeping.
6. **Ryder Cup 2027 piece** (Adare Manor, September 2027): no prize money, so £0 per shot. Build in summer 2027.

## Done (recent)
- 2026-12-23 Salary after tax at `/premier-league/salary-after-tax/`: rough take-home pay after 2026/27 UK income tax and employee NI (England rates, basic wage only), plus the employer NI clubs pay. Shows the top 50 earners, every club, a worked example and the assumptions, with GOV.UK sources. Every player page gets an "After tax" tile and a "salary after tax?" FAQ. Rates live in `TAX` in `site_pages.py`: **update them each April**.
- 2026-12-23 Write-ups for the next 49 most-searched players (102 in total), same checks as 21 Dec; follow-ups in `docs/wage-audit-2026-12.md` ("second 50"). Mbaye's stale contract date cleared.
- 2026-12-23 Corrections form live: Tally form https://tally.so/r/jex7W4 linked from /about/#corrections and every player page ("Report a wrong figure"). The link is the default in `site_pages.py` (`CORRECTIONS_URL`); an env var of that name overrides it. Submissions go to Layton's email; nothing changes until checked against a named source.
- 2026-12-23 January 2027 transfer tracker at `/premier-league/transfers/january-2027/` (`/premier-league/transfers` redirects there; in the Premier League menu, sitemap, llms.txt; share card). It's rendered from `transfers.csv` (empty until 1 Jan) and lists signings and departures with fee, reported wage, contract and sources, plus totals. Before any deals it shows the 124 tracked players whose contracts end in summer 2027. A daily scheduled task (2-31 Jan, 07:41 London) and a deadline-day run (2 Feb) research confirmed deals and open a PR from branch `transfers-january-2027`. **Layton merges those PRs.** Both tasks need the repo added on their task pages.
- 2026-12-21 Response to the December search drop. From 14 Dec every page fell from about position 9 to 30-90, with near-zero impressions. Search Console shows no manual action, and 531 pages are still indexed, so the site has been demoted, not removed. It lines up with Google's December 2026 spam update (8-9 Dec) and core update (done 18 Dec). No technical fault found. Fixes: (1) sourced contract write-ups for the 50 most-searched players (53 in total), with wage disagreements noted in `docs/wage-audit-2026-12.md`; (2) the About page now has "How every wage is checked", a corrections section (link via the `CORRECTIONS_URL` env var once the Tally form exists) and "Who runs Price of Sport"; (3) every player page links to the checks section.
- 2026-12-11 Team of the season freezes itself. Once gameweek 38 is finished, every refresh (`build.py` → `site_pages.freeze_season`) writes `pay-per-minute/archive/team-of-the-season-2026-27.json` (33 players, 2 managers, about 27 KB), and the nightly Action commits it. Once FPL rolls over to 2027/28, the site renders it at `/premier-league/team-of-the-season/2026-27/` (marked Final, in the sitemap, linked under "Past seasons"), with links to players and clubs who have since left turned into plain text. Tested by simulating GW38 and a 2027/28 rollover. **Check in late May 2027** that the archive file was committed after GW38.
- 2026-12-11 Team of the season live at /premier-league/team-of-the-season/: season-long Value XI and Overpaid XI (450+ league minutes), Paid to watch XI, best and worst value manager (5+ games, salary paid per point). It updates with every refresh, shows "Final" from gameweek 38, and is in the Premier League menu, the sitemap, llms.txt and has a share card. Frozen copy: see the next entry.
- 2026-12-11 Search click-through fixes, after Search Console showed 20,371 impressions but only 36 clicks (0.18%) in 10 days, at an average position of about 10 (only 41 impressions in the top 3; 90% of searches are "[player] salary / wages / per week"). Player titles are now "X salary 2026/27: £150,000 a week (£7.8m a year)" (no per-minute figure, which changed every refresh). The answer leads "X's salary is £Y per week (£Z a year) at Club, on a contract until Month Year". Descriptions lead with the weekly wage. There's a contract tile and FAQ (`contract_until` in `wages.csv`, from Capology; player notes win). JS link templates no longer read as URLs (Googlebot was 404ing on `/players/${p.s}/`). Folder URLs redirect. `favicon.ico` added.
- 2026-12-08 Salary and commute calculator at `/salary-calculator/` (in the Games menu and games hub): any of the 534 players, commute earnings, golf shots, shareable `?s=&c=&p=` links
- 2026-12-08 Capology club pages applied: 158 corrected, 47 added, 534 players
- 2026-12-04 Player coverage from 311 to 402 and first full audit of existing wages (78 corrected), deployed
- 2026-12-03 Redirects: one hop from any host or old URL; HEAD follows old-path redirects (`451c0d5`, `d4d1548`)
- 2026-12-03 Newsletter-ready: RSS feed and an optional sign-up box (`521676c`)
- 2026-12-03 Player coverage from 162 to 311, all sourced (`82209c2`, `b74ecc8`)
- 2026-12-01 Golf SEO tuned to search demand; multi-year majors; merged into `main` (`abf3e13`, `0fd4439`, `e4b33da`)
- 2026-12-01 Golf: Sunday birdies and cost per birdie (`ea679b3`, `f6f6a8d`)
- 2026-11-30 Paid to watch, caddie leaderboard, golf daily, weekly award cards, receipts, golf higher or lower, golfers v footballers (`7ed7c04`, `6e13367`)
- 2026-11-30 Golf section: majors, money lists, LIV fees, travel and kit costs (`4d67a34`, `bc0cf64`, `c684c1b`)
- 2026-11-30 Every wage re-sourced, SalaryLeaks removed (`fc9aaea`, `d47752b`); best value page, llms.txt (`eb9ce5d`)

## Decisions
- 2026-11-30 Canonical host is www; Cloudflare in front (SSL Full) - because GoDaddy couldn't CNAME the apex or keep paths.
- 2026-11-30 Wage data is curated by research with a named source per row; never SalaryLeaks; low-confidence figures are not published - because accuracy and licensing.
- 2026-11-30 Golf data is curated from published results (Wikipedia, citing the tournaments), not a live feed - because of licence risk. Full-field birdie counts need ESPN, which is blocked here, so they're only shown where published.
- 2026-11-30 Fun estimates (balls, gloves, caddie cut, travel, hotels, kit) are always labelled with their assumptions.
- 2026-12-01 Railway deploys from `claude/great-thompson-s0t9jj`; `main` is fast-forwarded to it after each batch.
- 2026-12-03 No Klaviyo for the newsletter (too expensive; the connected account is Evolution Golf's). Use Kit (free plan reported at 10,000 subscribers).
- 2026-12-03 Email sign-up parked until search traffic grows. The code is ready (`521676c`): set Railway `SIGNUP_ACTION` (Kit form action URL) and `SIGNUP_FIELD=email_address` to switch it on. The box stays hidden until then.
- 2026-12-08 Corrections go to a Tally form (free). It's a tip line: nothing a reader sends changes the site until it's checked against a named source. Required source-link field plus a CAPTCHA keep out junk. Layton is setting up the form (reminder set for 9 Dec).
- 2026-12-23 About page wording confirmed by Layton (independent, no club/league/agent/betting links, nobody pays to appear). No owner name on the site for now.
- 2026-12-23 Reddit: Layton posts as himself (no account access for Claude; Reddit blocks automated reading here). F5Bot emails him Reddit mentions of 5 wage phrases; his personal Gmail forwards them to the finance@evolutiongolf.co.uk inbox under the label "price of sport" (skips the inbox). The scheduled Reddit digest reads only that label on Mondays and Thursdays at 08:47 and pushes him 3-5 threads with figures from the live site. Gmail connector attached 23 Dec. r/PremierLeague wants comparisons in its Daily Discussion Thread and asks self-promoters to follow Reddit's guidelines, so build normal activity first.
- Not doing: WSL and Championship (golf came instead), the cross-sport imposter game (wasn't fun), touches data (none available).

## Known issues / blockers
- Scheduled tasks run on their own: a **wage check** every two months on the 5th (next 5 Jan 2027) and a **golf majors update** every Monday from April to July (first 5 Apr 2027). Both open PRs for Layton to merge.
- Golf season money lists lack events and rounds played (pgatour.com and ESPN are blocked here), so "per event" only shows where known.
- From this cloud environment capology.com, spotrac.com, thenationalnews.com, teamtalk.com, planetfootball.com and unitedinfocus.com do not resolve, and bet365 News and FBref return 403; only Salarysport pages fetch. The National's club salary lists would settle many held-back wages if the hosts were allowed in the environment's network settings.
- Cold deploy renders in about 55s (308 receipts plus share cards). Fine within Railway's health check, but watch it if pages grow a lot.

## Open questions for Layton
- Social accounts for posting the weekly award cards and receipts, if you want that automated.
- CLAUDE.md "Business" line: confirm whether Price of Sport sits under any of your businesses.

---

### Prompts to reuse

**Start of session:**
> Read CLAUDE.md and PROGRESS.md, check `git log --oneline -15`, then carry on with the top item in "In progress" (or "Next up" if that's empty). Confirm the task in one line before starting.

**End of session / context getting long:**
> Update PROGRESS.md: move finished work to Done with commit refs, update In progress with exactly where you got to, refresh Next up, and log any decisions or new issues. Then commit.

**Switching task mid-session:**
> Update PROGRESS.md and commit. I'm going to /clear and start the next task fresh.
