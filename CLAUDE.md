# CLAUDE.md

> Loaded automatically at the start of every Claude Code session.
> Keep this file SHORT (under ~1 page). Stable facts only. Moving status goes in PROGRESS.md.

## Session start
1. Read `PROGRESS.md` before doing anything else.
2. Run `git log --oneline -15` to see recent work.
3. Confirm the task for this session in one line, then start.

## Session end
When the task is done, or the conversation is getting long:
1. Update `PROGRESS.md` (Done / In progress / Next / Decisions / Known issues).
2. Commit with a clear message.
3. Tell me it's safe to `/clear`.

## Project
- **What it is:** Price of Sport (priceofsport.com): what Premier League footballers earn per minute played, per goal and per point, and what golfers earn per shot at the majors. Data pages, SEO pages and free money games.
- **Business:** <confirm: Layton's own project, separate from Evolution Golf>
- **Live URL:** https://www.priceofsport.com (www is canonical)
- **Repo:** LaytonEvo/hyrox-race-day. The site lives in `pay-per-minute/`. The repo root is a *separate* app (Hyrox race-day training plan, served by GitHub Pages from `main`): don't touch it.

## Stack
- Python 3 standard library only (http.server, urllib) plus Pillow for images. No framework, no database.
- Data: FPL API (live minutes and stats), `wages.csv` (researched wages with sources), Wikipedia (golf majors).
- Hosting: Railway project `pay-per-minute`, service `web`. It deploys from branch `claude/great-thompson-s0t9jj` (root dir `/pay-per-minute`, `railway.json`). DNS and caching: Cloudflare (SSL mode Full). Spare domains forward via GoDaddy.
- IDs: Railway project `11d6627a-9502-4e3a-a0ff-d54f52aad5fe`, service `5e186c23-2f47-4783-b07a-011a5a298c2f`. Scheduled tasks: wage check `trig_01BqFbe7EWs2kD8McqemPHrS`, golf majors `trig_014QmudjRGerEM3JfysEWdj3`, January transfers daily `trig_013GiySKiVHWH1vRWV1bH8tE` (2-31 Jan 2027) and deadline day `trig_018U9NEV6iwnNhYragu1yrRG` (2 Feb 2027), Reddit digest `trig_018nG7wLCVwob7C8Xxd5YsYp` (Mon and Thu; reads only the "price of sport" Gmail label).
- Integrations: Google Search Console (readable through the Windsor connector: `searchconsole`, account `sc-domain:priceofsport.com`, about 2 days behind) and Bing Webmaster Tools (sitemap); IndexNow pings from `server.py`; Cloudflare Web Analytics; GitHub Action for the nightly data refresh.

## Commands
```bash
cd pay-per-minute
pip install -r requirements.txt                        # Pillow
python3 build.py                                       # FPL + wages.csv -> data.json
python3 -c "import site_pages; site_pages.render()"    # render every page into site/ (~25-55s)
PORT=8080 python3 server.py                            # build, render, serve; refreshes every 6h
python3 golf_data.py 2026                              # rebuild golf/majors.json from Wikipedia
# test: no test suite. Render, run server.py, then check pages with curl or Playwright (Chromium is preinstalled)
# deploy: push to claude/great-thompson-s0t9jj (Railway auto-deploys), then fast-forward main to it
```

## Structure (all in `pay-per-minute/`)
- `build.py`: joins FPL data to `wages.csv` and writes `data.json`. `server.py`: serving, redirects, the 6-hourly refresh, IndexNow.
- `site_pages.py`: every football page, nav, sitemap, llms.txt, feed.xml and the sign-up box. `golf_pages.py`: golf pages. `og.py`: share cards, receipts and weekly award cards.
- `index.html`, `game.html`, `daily.html`, `draft.html`, `guess.html`, `imposter.html`, `costs-more.html`: hand-written app and game pages, branded at render by `brand_static()`.
- Data: `wages.csv` (team, player, weekly_gbp, source, source_url, contract_until), `managers.csv`, `player_notes.json` (sourced contract write-ups), `transfers.csv` (January 2027 window deals, one sourced row per confirmed deal), `golf/` (majors.json, season_2026.csv, liv_fees.csv, birdies_<year>.csv).
- `archive/`: frozen season snapshots (team of the season), written automatically after gameweek 38. Don't edit by hand.
- `site/` is build output (gitignored). `docs/` holds the SEO and AI-search plans.

## Conventions
- British English, plain copy. Wages are always "reported" estimates, with a named source and a link.
- `wages.csv`: `team` is the FPL short code and `player` is the FPL `web_name` exactly. Only add or change a wage when a named source gives it with medium or high confidence. Otherwise keep the figure and explain it in `source`.
- Never use SalaryLeaks (its terms forbid it). Never guess a figure.
- Titles of about 60 characters or fewer (`with_brand()` adds "| Price of Sport" only when it fits).
- Commit trailer and branch rules as in the session's git instructions. Fast-forwarding `main` from the deploy branch after each batch was agreed on 1 Dec 2026.

## Never
- Never edit production env vars or secrets (Railway variables, Cloudflare). Tell me what needs changing.
- Never commit `.env` files or API keys.
- Never touch the Hyrox app files at the repo root.
- Never merge the scheduled tasks' pull requests: I approve them.

## Gotchas (learned the hard way)
- Running `server.py` or `build.py` locally rewrites `data.json`. Run `git checkout -- pay-per-minute/data.json` before committing, unless the data change is intended.
- Pushes often clash with the nightly "Refresh pay-per-minute data" commit. Fetch and merge, and keep ours for `data.json` (`git checkout --ours`).
- Railway only redeploys on watched paths: `*.py`, `*.html`, `*.csv`, `railway.json`, `requirements.txt`, `player_notes.json`, `golf/*.json`. `data.json` is not watched, on purpose.
- Scheduled GitHub workflows only run from `main`. The workflow checks out and pushes the deploy branch.
- This cloud environment can't reach Capology, Spotrac, ESPN, BBC, Sky or bet365. Wikipedia and FPL work (Wikipedia rate-limits; `golf_data.py` retries). Research agents share about 200 web searches per turn, so use batches of about 20 players.
- The module is `site_pages.py`, not `site.py` (that clashes with Python's stdlib). Raw source HTML carries a noindex marker that `brand_static()` strips.

## Where to look
- Env vars: `pay-per-minute/.env.example`
- Methodology and URL map: `pay-per-minute/README.md`. SEO plans: `pay-per-minute/docs/`
- Current status and next steps: `PROGRESS.md`
