# PROGRESS.md

> The handoff between sessions. Claude reads this at the start and updates it at the end.
> Keep it current, not historical. Trim old "Done" items once they're in git history. Aim for under ~1 page.

**Last updated:** 2026-12-03 - Wage audit turn 1: 4 corrections, 16 players added, report in docs/wage-audit-2026-12.md.

## Current focus
Complete and correct Premier League data, then growth features. "Done" for the data task means every player who has played a league minute this season has a sourced wage (or is listed in the audit report as having no reliable source), and every existing wage has been checked and corrected where needed.

## In progress
- [ ] **All players in, every wage checked** (Next up #1). Turn 1 is done (2026-12-03); see `pay-per-minute/docs/wage-audit-2026-12.md`:
  - 48 flagged rows re-checked. 4 corrected (Foden £280k, Mount £150k, Van de Ven £240k, Simms £25k), 5 better-sourced, 23 left as "unsure" with their notes.
  - 16 fringe players added and 2 who've left removed. Now 325 players.
  - Still to do (turn 2): research fringe players 45-94 from the "Still missing" list in the audit report (50 never searched), in 2 or 3 batches of about 20 with at most 4 agents. Then do a light second-source check on the top 40 earners that weren't flagged. Then update the report and close this task. The 68 regulars searched twice already: only retry if a club-wide 2026/27 list (The National, bet365 News) turns up.
- [ ] **Search Console "Redirect error" (7 bare-domain URLs crawled on 30 Nov, mid-migration)**. Fixed server-side (`451c0d5`, `d4d1548`): every bare-domain or old URL now reaches its page in one hop. Waiting on Layton to click "Validate fix". Nothing more to do unless the errors come back.

## Next up (in priority order, one session each)
1. **All players in, every wage checked** (may take 2 or 3 turns because of the search cap; note progress here between turns):
   - *Coverage*: run `python3 build.py`, then list every FPL player with 1+ league minutes missing from `wages.csv` (68 regulars with 180+ minutes, plus fringe players). Research in batches of about 20 players, at most 4 agents per turn. Add a row only when a named source gives a medium or high confidence figure, or two sources agree within about 15%. Map agents' full names back to FPL `web_name`.
   - *Audit of the existing 311 rows*: flag likely errors with a script first. These include annual figures entered as weekly, wages far off the club's pattern (e.g. under £10k or over £300k), loan players (whose parent club's wage is used), players transferred since the source date, `left_league` and `unmatched_wages` from `build.py`, duplicate players and missing `source_url`. Re-research the flagged rows, and do a light second-source check on the rest, starting with the highest earners.
   - *Output*: an updated `wages.csv`; `pay-per-minute/docs/wage-audit-2026-12.md` listing every change (old, new, source, why) and every player still missing with the reason; rebuild, check `build.py` reports 0 unmatched, render, and spot-check pages; commit, push, and fast-forward main.
2. **Corrections form**: a "spotted a wrong wage?" link or form on player pages and `/about/` (which still says "coming soon"). Decide where submissions go first (see Open questions).
3. **Team of the season page**: season Value XI and Overpaid XI from `data["history"]` (per-gameweek minutes and points) at `/premier-league/team-of-the-season/2026-27/`, with nav, sitemap and share card. Must be live by April.
4. **Take-home pay page**: a rough UK tax estimate on headline wages ("Haaland keeps about £X of every minute"), with clear assumptions. Football side, `site_pages.py`.
5. **Commute calculator**: an interactive page where you enter your salary and see it in Haaland seconds or McIlroy shots. Uses `/premier-league/data.json` and the golf data.
6. **"Would you rather" social cards**: square images (`og.py`, like `og.social`) pairing a football and a golf figure. Generate weekly.
7. **Review Search Console performance** (late December): which pages get impressions, then tune titles and internal links. Needs Layton's screenshots or access.
8. **Spare domains**: `www.priceofsport.co.uk` has a TLS error; move it to Cloudflare like the main domain if it's worth keeping.
9. **Ryder Cup 2027 piece** (Adare Manor, September 2027): no prize money, so £0 per shot. Build in summer 2027.

## Done (recent)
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
- Not doing: WSL and Championship (golf came instead), the cross-sport imposter game (wasn't fun), touches data (none available).

## Known issues / blockers
- Scheduled tasks run on their own: a **wage check** every two months on the 5th (next 5 Jan 2027) and a **golf majors update** every Monday from April to July (first 5 Apr 2027). Both open PRs for Layton to merge.
- Golf season money lists lack events and rounds played (pgatour.com and ESPN are blocked here), so "per event" only shows where known.
- Cold deploy renders in about 55s (308 receipts plus share cards). Fine within Railway's health check, but watch it if pages grow a lot.

## Open questions for Layton
- Corrections form: where should submissions go? A free form service (e.g. Formspree, Tally), a GitHub issue link, or email?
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
