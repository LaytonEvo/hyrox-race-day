# AI search presence plan: Price of Sport

Status: draft, 30 November 2026. Canonical host: `https://www.priceofsport.com`.
Goal: get Price of Sport cited by ChatGPT search, Perplexity, Google AI Overviews / AI Mode, Microsoft Copilot and Claude for questions such as *"how much does Haaland earn a week"*, *"highest paid Premier League manager"* and *"which Premier League player is the best value for money"*.

Each recommendation is marked with how strong the evidence is:
- **[Doc]**: the platform's own documentation says so.
- **[Study]**: published third-party research.
- **[Judgement]**: reasonable practice that no platform has confirmed.

---

## 0. What we found

### 0.1 Who AI answers cite now (Ahrefs Brand Radar)

Access on this plan:
- **Google AI Overviews and AI Mode:** available.
- **ChatGPT and Perplexity:** not available. The API returned `Missing addon: Brand Radar ["Chatgpt"]` and the same for Perplexity.
- **Claude:** only covered by custom prompts, which need a configured report. None exists for this brand, and I did not create one.

The data used Ahrefs' built-in prompt set, filtered to wage, salary and highest-paid questions about football. It is a small, noisy sample (it also caught generic "football coach salary" job questions), so treat it as direction, not measurement.

| Signal | What AI answers cited |
|---|---|
| Football-salary specialists, UK (AIO + AI Mode, `gb`) | salarysport.com (11 responses), footystats.org (7), capology.com (6), reddit.com (5), bbc.com (3), theguardian.com, givemesport.com, footballleagueworld.co.uk (2 each) |
| Same filter, all countries | forbes.com, goal.com, si.com, transfermarkt, en.wikipedia.org, sports.yahoo.com, espn.com, reddit.com, plus a lot of Instagram, YouTube, Facebook and TikTok |
| Most-cited page types | **Club salary tables** (capology `/club/tottenham/salaries/` 6, `/club/arsenal/salaries/` 4), Spotrac and SalarySport **team payroll pages**, FootyStats **league salary pages**, Forbes' **"highest-paid" list** |

What this means for us:
- AI answers to wage questions cite **one table per club or league, with a year in the title** ("2026-2027 Arsenal FC Salaries and Contracts").
- We already have that format in `/premier-league/clubs/<slug>/` and `/premier-league/wages/`.
- Our angle (pay per minute, per goal, per point) is something none of the cited sites offer. That gives an AI a reason to cite us *as well as* Capology or SalarySport.
- Reddit and YouTube show up as cited sources even for factual salary questions.

### 0.2 Gaps in the codebase (read-only review)

1. **The app's numbers are invisible without JavaScript.** `/premier-league/` (`index.html`) is a single page. Its hash views (`#players`, `#value`, `#managers`, `#xi`…) are all built in the browser from `data.json`. The served HTML has no player figures and no JSON-LD. Hash fragments are never sent to the server, so crawlers see a single URL with no data.
2. **There is no crawlable page for "best value".** The value score exists only in `#value`, so the question *"which Premier League player is the best value"* has no page that could answer it.
3. **Sourcing is thin.**
   - In `wages.csv`, 83 of 162 player rows have the source `Reported estimate`, which names no outlet.
   - Another 21 rows say `FBref/Capology … (unverified)`.
   - In `managers.csv`, 2 managers have "salary not yet reported".
   - AI systems and journalists cite pages that name their sources; this is our biggest trust gap.
4. **Structured data is limited to FAQPage and BreadcrumbList.** There is no Organization, WebSite, Dataset, Person/SportsTeam, ItemList or `dateModified`.
5. **`SITE_URL` must be set to the www domain.** `site_pages.py` defaults `SITE_URL` to the Railway host. The current `site/robots.txt` and `sitemap.xml` still point there. Set `SITE_URL=https://www.priceofsport.com` and `CANONICAL_HOST=www.priceofsport.com` in Railway before launch.
6. **`/about/` is still being built** (`render_about()` in `site_pages.py`, in progress); section 6 lists what it should contain. There is no `/llms.txt` yet.

---

## 1. Crawler access policy (robots.txt)

**Recommendation:** allow every search and answer bot, and allow the training bots too.

Why allow training bots:
- The site exists to be quoted.
- The numbers are reported estimates, not proprietary data.
- Being in training data helps answers that don't search the web ("Price of Sport says…").
- This is a business choice, not a technical requirement. If you'd rather opt out of training, disallow only the bots in the "Training" rows below. Search visibility does not depend on them.

| Platform | Bot that decides search/answer visibility | Training bot | User-triggered fetcher | Evidence |
|---|---|---|---|---|
| OpenAI / ChatGPT search | `OAI-SearchBot`. Blocking it removes you from ChatGPT search answers; changes take about 24 hours | `GPTBot` | `ChatGPT-User`. Robots.txt "may not apply" | [Doc] [OpenAI crawlers](https://developers.openai.com/api/docs/bots) |
| Perplexity | `PerplexityBot`, which surfaces and links results and is "not used to crawl content for AI foundation models" | none declared | `Perplexity-User`, which "generally ignores robots.txt" | [Doc] [Perplexity crawlers](https://docs.perplexity.ai/docs/resources/perplexity-crawlers.md), [Perplexity robots FAQ](https://intercom.help/perplexity-ai/en/articles/10354969-how-does-perplexity-follow-robots-txt) |
| Anthropic / Claude | `Claude-SearchBot`. Blocking it "may reduce your visibility… in Claude-powered search answers" | `ClaudeBot` | `Claude-User` | [Doc] [Anthropic crawlers](https://support.claude.com/en/articles/8896518) |
| Google AIO / AI Mode | `Googlebot`. There is no separate AI bot; eligibility = indexed and snippet-eligible | `Google-Extended`, which affects Gemini training and grounding but **not** Search or AI Overviews | n/a | [Doc] [AI features and your website](https://developers.google.com/search/docs/appearance/ai-features); [Study] [Search Engine Land on Google-Extended](https://searchengineland.com/google-extended-does-not-stop-google-search-generative-experience-from-using-your-sites-content-433058) |
| Microsoft Copilot | `Bingbot`. There is no separate Copilot crawler | n/a | n/a | [Doc] Bing Webmaster Guidelines, as reported by [SEJ](https://www.searchenginejournal.com/bing-adds-geo-to-official-guidelines-expands-ai-abuse-definitions/568442/) |

Proposed `robots.txt`:
- It is generated at the end of `site_pages.render()`.
- The explicit groups are redundant with `*`. They stay so that a future blanket rule can't silently block them.
- Do not use `nosnippet` or a small `max-snippet` anywhere, because Google needs snippet eligibility for AI features.

```
User-agent: *
Allow: /

User-agent: Googlebot
User-agent: Bingbot
User-agent: OAI-SearchBot
User-agent: ChatGPT-User
User-agent: PerplexityBot
User-agent: Perplexity-User
User-agent: Claude-SearchBot
User-agent: Claude-User
Allow: /

# Training: allowed by choice (see plan section 1)
User-agent: GPTBot
User-agent: ClaudeBot
User-agent: Google-Extended
User-agent: Applebot-Extended
User-agent: CCBot
Allow: /

Sitemap: https://www.priceofsport.com/sitemap.xml
```

Also:
- Check that Railway or any CDN or WAF in front of the site isn't bot-blocking or challenging these agents. Google lists hosting and CDN blocks as a common failure. [Doc]
- Confirm in the server logs that each bot gets a 200.

---

## 2. Make the key numbers available without JavaScript

[Study] Vercel and MERJ measured that GPTBot, ClaudeBot and PerplexityBot fetch HTML but **do not execute JavaScript**. Googlebot does render, and Gemini and AIO benefit from that ([Vercel, "The rise of the AI crawler"](https://vercel.com/blog/the-rise-of-the-ai-crawler)). The vendors have not confirmed this, so check it in our own logs. Either way, anything that exists only in `#players`, `#value` etc. should be assumed invisible to ChatGPT, Perplexity and Claude.

Concrete fixes, in priority order:

1. **Server-render a static summary inside `/premier-league/index.html`.**
   - At build time, `site_pages.py` already has the data. Inject it into the app's HTML:
     - a top-20 wages table;
     - a top-10 best-value table;
     - a top-10 £-per-minute table;
     - the managers table.
   - Each table gets a dated one-sentence lede ("After gameweek 11 of 2026/27, Erling Haaland is the Premier League's highest-paid player on a reported £525,000 a week").
   - Put the tables in a `<section data-ssr>` inside the home view, with links to the full static pages.
   - The JS can hide or replace it on load. Crawlers and no-JS users keep it.
   - Do **not** use `<noscript>` as the only container. Some parsers skip it. [Judgement]
2. **Give every important hash view a real URL with a static page.**
   - Hash fragments are not separate URLs to any crawler.
   - Map them like this (most already exist):
     - `#players` → `/premier-league/wages/`
     - `#managers` → `/premier-league/manager-salaries/`
     - `#xi` → `/premier-league/team-of-the-week/`
     - `#divide` → `/premier-league/north-south-divide/`
     - `#clubs` → `/premier-league/clubs/`
   - **New pages needed:**
     - `/premier-league/best-value/` (value score ranking, answers the "best value" question);
     - `/premier-league/cost-per-goal/` (price per action leaderboards);
     - `/premier-league/paid-to-watch/` (bench pay).
   - In the app nav, link to these real URLs as well as, or instead of, the hashes, so crawlers find them via internal links.
3. **Put a plain-HTML link list of all static pages in the app shell's footer.** This covers clubs, wages, managers, best value and about, so the app page passes crawl paths on.
4. **Keep `data.json` crawlable and linked** from `/about/` as the open dataset (see Dataset schema below). Don't make it the primary thing we want cited. Engines cite HTML pages, not JSON. [Judgement]
5. **Games** (daily, draft, guess-the-wage…) can stay JavaScript-only. Each needs a crawlable intro paragraph, but they are not citation targets.

How to test: `curl -A "GPTBot" https://www.priceofsport.com/premier-league/ | grep -c "£"`. It should return the key figures.

---

## 3. Structured data to add

[Doc] Google says AI features need no special schema, and that structured data must match the visible text ([AI optimisation guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)). Schema still helps entity disambiguation, classic rich results and other engines' parsers. Add it for consistency, not because it unlocks anything. [Judgement]

| Where | Add |
|---|---|
| Every page | `WebPage` with `datePublished`, **`dateModified`** (the build date from `data.json.built_at`), `isPartOf` → `WebSite`, `publisher` → `Organization` |
| `/` | `Organization` (name "Price of Sport", url, logo, `sameAs` → the official social profiles once they exist) and `WebSite` |
| Player pages | `mainEntity`: `Person` (`name`, `memberOf` → `SportsTeam`, `sameAs` → the player's Wikipedia and Wikidata URLs, so engines resolve the right "Haaland"). The wage can't be expressed well in schema, so leave it in text, FAQ and tables. |
| Club pages | `SportsTeam` (`name`, `sport: "Soccer"`, `memberOf` Premier League, `sameAs` Wikipedia/Wikidata) plus an `ItemList` of player pages in wage order |
| `/premier-league/wages/`, `/best-value/`, `/manager-salaries/`, `/team-of-the-week/` | `ItemList` (ordered, `ListItem.url` → each player or manager page) |
| `/about/` (and `data.json`) | `Dataset`: name, description, `creator`, `license`, `temporalCoverage` "2026/2027", `dateModified`, `isBasedOn` (FPL API, and the wage sources by name), `distribution` → `DataDownload` (`https://www.priceofsport.com/premier-league/data.json`, `application/json`) |
| All | Keep FAQPage and BreadcrumbList. Note: Google no longer shows FAQ rich results for most sites, but the Q&A text still helps answer extraction. [Judgement] |

Authorship: there is no need to name a person. Use the `Organization` as `author` and `publisher`, and explain the editorial process on `/about/`.

---

## 4. Answer-first, citation-friendly content

[Study] The GEO paper (Aggarwal et al., KDD 2024) found that adding **statistics, quotations and cited sources** raised visibility in generative answers by up to about 40%, and by up to 37% on Perplexity ([arXiv 2311.09735](https://arxiv.org/abs/2311.09735)). The player and club templates already open with a one-paragraph answer. Tighten them:

- **First sentence = the full answer, in a form that works alone when lifted out of the page.** Include:
  - the name;
  - the number with its unit;
  - the time period;
  - the source;
  - the date.

  For example: "Erling Haaland earns a reported £525,000 a week (£27.3m a year) at Manchester City in 2026/27, according to [named source]. After gameweek 11 that is £X for every Premier League minute he has played."
- **Name the wage source in the answer paragraph**, not only in the footer. An AI that quotes us should be able to say "according to Price of Sport, citing Spotrac".
- **Put the date in the visible text** ("Updated 30 November 2026 after gameweek 11"). Use a real `<time datetime>` element.
- **Phrase H2s and FAQs as the questions people ask.** These are the target queries:
  - "How much does X earn a week?"
  - "Who is the highest-paid Premier League manager?"
  - "Who is the best value player in the Premier League?"
  - "How much does X earn per goal?"
- **Each key ranking page should open with a top-3 sentence**, for example "The highest-paid Premier League manager in 2026/27 is Mikel Arteta at Arsenal, on a reported £15m a year including bonuses, followed by…"
- **Put tables in real `<table>` markup** with `<caption>` and units in the headers. Avoid number images or canvas-only charts.
- **Use consistent units:** £ per week, before tax. Always say "reported" or "estimated". This is accurate, and it protects us.
- **Write original "per minute" and "per goal" statements.** No other site has them, and they are what makes us worth citing on top of Capology.

---

## 5. Freshness signals

- **`dateModified` in JSON-LD and the visible "Updated…" line** come from `built_at`. Change them only when the numbers actually change; bumping the date every 6-hour refresh is pointless. [Judgement]
- **The sitemap `lastmod` must reflect real content change.** It currently stamps today on every URL. Better: per-page hash of the rendered numbers, and only bump `lastmod` when the hash changes. [Doc] Bing and Google both use lastmod only when it's trustworthy.
- **Ping IndexNow after each build that changes pages.** This reaches Bing/Copilot and other IndexNow engines. [Doc] Bing lists IndexNow, sitemaps, internal links and external links as its discovery signals ([SEJ summary of the Bing guidelines](https://www.searchenginejournal.com/bing-adds-geo-to-official-guidelines-expands-ai-abuse-definitions/568442/)). Whether IndexNow affects *citation selection* is unconfirmed.
- **Put the season and gameweek in titles and H1s**, as already done ("2026/27"). Cited competitors use "2026-2027" in their titles.
- **Publish a short "what changed" log** on `/about/` (wages updated, new signings). It shows the data is maintained.

---

## 6. `/about/` methodology page outline

Aim: a page an editor, a Wikipedia contributor or an LLM can rely on.

1. **One-paragraph summary.** What Price of Sport is, which leagues it covers, when it was last updated (`<time>`).
2. **Where the numbers come from.**
   - Wages: reported estimates, gross, before tax, excluding bonuses unless stated. List every outlet used (Spotrac, Capology, SalarySport, Football Whispers, bet365 News, SalaryLeaks…) with links.
   - The count of players per source.
   - A plain statement that clubs don't publish wages.
3. **Stats.** The official Fantasy Premier League API: what we pull, how often (every 6 hours), and what counts (league minutes only; no cups or Europe).
4. **The maths.** Move in the README formulas: paid so far, £ per minute, idle pay, rating, value score, price per action, manager £ per point, North v South definition. Include one worked example (Haaland).
5. **Limitations.**
   - Wages are estimates.
   - Mid-season transfers.
   - Managers with no reported salary.
   - Clubs ranked only once at least 4 players have a wage.
6. **Corrections policy.** How to report an error, how quickly we fix it, and a public change log.
7. **Data access.**
   - Link to `data.json`.
   - The licence (suggest CC BY 4.0 with attribution "Price of Sport"). This encourages citations.
   - A preferred citation format.
8. **Who runs it.** An organisation-level description only; no personal details needed. Add a contact email at the domain.
9. **Independence.** No affiliation with the Premier League, FPL or clubs. Note any betting or affiliate links if added later.

**Fix the sourcing gap before launch (#1 trust issue):** replace the 83 `Reported estimate` rows with named sources, or mark them clearly as "Price of Sport estimate" with a stated method.

---

## 7. Off-site signals

[Study] Several vendor studies rank Reddit, Wikipedia and YouTube among the most-cited domains across AI assistants (Ahrefs, Semrush, Peec; methods differ, see [Ahrefs](https://ahrefs.com/blog/top-10-most-cited-domains-ai-assistants), [Semrush](https://www.semrush.com/blog/most-cited-domains-ai/)). Our Brand Radar pull showed the same for wage questions. Being mentioned *on* those sites matters as much as our own pages. [Judgement]

- **Reddit** (r/PremierLeague, r/soccer, r/FantasyPL, club subs):
  - Post data-led findings, not links: "Every Premier League player ranked by £ per minute played — the most expensive is…"
  - Follow each sub's self-promotion rules.
  - Answer existing "how much does X earn" threads with the figure and source.
  - FPL subs are a natural fit because our stats come from FPL.
- **Wikipedia:** don't add our own links (conflict of interest). Wikipedia cites secondary sources such as newspapers, so earn press coverage first; editors may then cite those articles. Make `/about/` and the dataset citable (stable URLs, licence, dates).
- **Press angles** (UK sport and money desks, regional papers, football podcasts):
  - "Paid to watch": the wages paid to players who haven't played a league minute this season.
  - North v South pay divide.
  - The manager £ per point table: who's costing their club most per point after a sacking.
  - Weekly "Overpaid XI" and "Value XI" every gameweek, a recurring hook for social media and newsletters.
  - Haaland "earns a meal deal every N seconds"-style figures for tabloids and social media.
  - Regional angle: each club page gives a story for its local paper.
- **YouTube/TikTok/Instagram:** short clips of the weekly XI and the "per second" figures. These platforms show up heavily as cited sources in AIO and AI Mode for footballer questions.
- **FPL community:** newsletters, podcasts and tool directories.
- **Golf launch:** repeat the playbook (prize money per shot or per hole) on a `/golf/` section with its own `llms.txt` (v2 allows llms.txt files that cover only one section of the site).

---

## 8. Measuring AI visibility

**Ahrefs Brand Radar.** Needs a report: free to list, but creating one is a configuration decision for you. I did not create one.
- **Setup:**
  - Brand "Price of Sport", target `priceofsport.com` (subdomains).
  - Competitors: capology.com, salarysport.com, spotrac.com, footystats.org, salaryleaks.com.
  - Country GB.
- **Data sources:** AIO and AI Mode are on the plan now. ChatGPT, Perplexity and Copilot need the Brand Radar add-on. Claude works only with custom prompts.
- **Custom prompts to track** (custom-prompt queries cost no API units):
  1. How much does Erling Haaland earn a week?
  2. How much does Haaland earn per minute played?
  3. Who is the highest paid Premier League player 2026/27?
  4. Who is the highest paid Premier League manager?
  5. Which Premier League player is the best value for money?
  6. Premier League wages by club 2026/27
  7. How much do Arsenal players earn? (rotate clubs)
  8. Which Premier League club pays the most per minute played?
  9. How much does Mohamed Salah earn a week?
  10. Which Premier League players are paid the most and play the least?
- **Metrics:**
  - Citations of priceofsport.com (`cited_domain` filter).
  - Brand mentions.
  - Share of voice vs the competitors.
  - Which of our URLs are cited (`brand-radar-cited-pages` with `tracked_urls`).

**Free first-party tools:**
- **Bing Webmaster Tools, AI Performance report:** Copilot and Bing citations by grounding query and page ([Bing blog](https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview)). Verify the site on launch day.
- **Google Search Console:** AI Overview and AI Mode traffic is included in the Performance totals. Also check the generative-AI inclusion setting is **on**. Google's guide says sites must be included there to be eligible ([Google blog on new controls](https://blog.google/products-and-platforms/products/search/new-opportunities-control-and-insights-for-website-owners/)).
- **Server logs:**
  - Count hits by OAI-SearchBot, PerplexityBot, Claude-SearchBot, Bingbot and Googlebot, and their user-triggered fetchers, per URL.
  - User-triggered fetches (`ChatGPT-User`, `Perplexity-User`, `Claude-User`) are the closest proxy for "an answer just used our page".
- **Referral analytics:** sessions from chatgpt.com, perplexity.ai, copilot.microsoft.com, claude.ai and gemini.google.com.

**Manual check:** fortnightly, logged out, UK. Run the 10 prompts in ChatGPT (search on), Perplexity, Google (AIO and AI Mode), Copilot and Claude (web search on). Record cited or not, the URL cited, and whether the figure is correct. Keep a simple sheet; it's the only way to cover Claude and ChatGPT without the add-on.

---

## 9. Prioritised top-10 actions

| # | Action | Why | Effort |
|---|---|---|---|
| 1 | Set `SITE_URL=https://www.priceofsport.com` and `CANONICAL_HOST`, and regenerate the sitemap and robots | Sitemap and robots currently point at the Railway host | XS |
| 2 | Ship the explicit AI-bot `robots.txt` (section 1); check the CDN/WAF lets them through | No access, no citations [Doc] | XS |
| 3 | Server-render summary tables and dated lede sentences into `/premier-league/` and add static `/premier-league/best-value/` (+ cost-per-goal, paid-to-watch) | Non-Google AI crawlers don't run JS [Study]; "best value" has no answer page today | M |
| 4 | Replace the 83 `Reported estimate` wage rows with named sources (or a declared method) and show the source in each answer sentence | Sourced statistics get cited more [Study]; trust | M |
| 5 | Publish `/about/` methodology (section 6) with Dataset schema and a CC BY licence | Transparency; a citable source | S |
| 6 | Add `dateModified`, Organization/WebSite, Person/SportsTeam with Wikipedia/Wikidata `sameAs`, and ItemList | Entity clarity and freshness [Judgement] | S |
| 7 | Verify Google Search Console (AI inclusion on) and Bing Webmaster Tools (AI Performance); submit the sitemap; add IndexNow pings on content change | Discovery for Copilot and Google; measurement [Doc] | S |
| 8 | Create the Brand Radar report and 10 custom prompts; start the fortnightly manual log | A baseline before any off-site push | S |
| 9 | Launch off-site: weekly Overpaid/Value XI posts (Reddit FPL subs, social media), one press pitch (Paid to watch / North v South) | Reddit, YouTube and press dominate AI citations [Study] | ongoing |
| 10 | Publish `/llms.txt` (draft in `docs/llms.txt.draft`) | Cheap. Google says it does **not** use it ([Search Engine Land](https://searchengineland.com/google-says-normal-seo-works-for-ranking-in-ai-overviews-and-llms-txt-wont-be-used-459422)), and no vendor has confirmed using it; useful for agents and tools that do read it | XS |

### Evidence notes

- I could not fetch any of the vendor pages directly: the session's network allowlist blocked developers.google.com, platform.openai.com, docs.perplexity.ai and llmstxt.org. The claims above come from search results quoting those pages.
- Re-check the exact user-agent strings and wording on the live pages before deploying.
- The llms.txt spec is now **v2 (August 2026)**: it covers subpath files, `.md` twins and `rel="describedby"` discovery ([llmstxt.org](https://llmstxt.org/), [changes](https://llmstxt.org/changes)).
