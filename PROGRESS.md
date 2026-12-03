# PROGRESS.md

> The handoff between sessions. Claude reads this at the start and updates it at the end.
> Keep it current, not historical. Trim old "Done" items once they're in git history. Aim for under ~1 page.

**Last updated:** 2026-12-03 - Handoff files added. Also this session: 311 players, newsletter-ready feed and sign-up box, one-hop redirects for Search Console.

## Current focus
Growing traffic and return visits for priceofsport.com: more indexable pages, an email list, and more shareable features. "Done" for this phase means the sign-up is live, Search Console is clean, the team of the season is ready before May, and the golf pages are ready for the 2027 Masters (8 to 11 April).

## In progress
- [ ] **Email sign-up**. The code is done (`521676c`): `/feed.xml` plus `signup_html()` in `pay-per-minute/site_pages.py`, shown on the home page, games hub, `/premier-league/daily/` and `/golf/daily/`. Waiting on Layton: he creates a free **Kit** account and form, then sends the form's action URL (`https://app.kit.com/forms/<id>/subscriptions`). Then Layton (not Claude) sets Railway variables `SIGNUP_ACTION=<url>` and `SIGNUP_FIELD=email_address`. Afterwards, check the box appears and a test sign-up lands in Kit, and set up RSS-to-email (or a weekly manual send) from `/feed.xml`.
- [ ] **Search Console "Redirect error" (7 bare-domain URLs crawled on 30 Nov, mid-migration)**. Fixed server-side (`451c0d5`, `d4d1548`): every bare-domain or old URL now reaches its page in one hop. Waiting on Layton to click "Validate fix". Nothing more to do unless the errors come back.

## Next up (in priority order, one session each)
1. **Corrections form**: a "spotted a wrong wage?" link or form on player pages and `/about/` (which still says "coming soon"). Decide where submissions go first (see Open questions).
2. **Team of the season page**: season Value XI and Overpaid XI from `data["history"]` (per-gameweek minutes and points) at `/premier-league/team-of-the-season/2026-27/`, with nav, sitemap and share card. Must be live by April.
3. **Take-home pay page**: a rough UK tax estimate on headline wages ("Haaland keeps about £X of every minute"), with clear assumptions. Football side, `site_pages.py`.
4. **Commute calculator**: an interactive page where you enter your salary and see it in Haaland seconds or McIlroy shots. Uses `/premier-league/data.json` and the golf data.
5. **"Would you rather" social cards**: square images (`og.py`, like `og.social`) pairing a football and a golf figure. Generate weekly.
6. **Ryder Cup 2027 piece** (Adare Manor, September 2027): no prize money, so £0 per shot. Build in summer 2027.
7. **Third pass on the 68 regulars with no wage**: run `build.py`, list FPL players with 180+ minutes missing from `wages.csv`, research in batches of about 20, and add only those where two sources agree. The two-monthly wage check also looks for them.
8. **Review Search Console performance** (late December): which pages get impressions, then tune titles and internal links. Needs Layton's screenshots or access.
9. **Spare domains**: `www.priceofsport.co.uk` has a TLS error; move it to Cloudflare like the main domain if it's worth keeping.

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
- Not doing: WSL and Championship (golf came instead), the cross-sport imposter game (wasn't fun), touches data (none available).

## Known issues / blockers
- Scheduled tasks run on their own: a **wage check** every two months on the 5th (next 5 Jan 2027) and a **golf majors update** every Monday from April to July (first 5 Apr 2027). Both open PRs for Layton to merge.
- 68 regular players still have no wage (no reliable source yet).
- Golf season money lists lack events and rounds played (pgatour.com and ESPN are blocked here), so "per event" only shows where known.
- Cold deploy renders in about 55s (308 receipts plus share cards). Fine within Railway's health check, but watch it if pages grow a lot.

## Open questions for Layton
- Kit form action URL for the sign-up (see In progress).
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
