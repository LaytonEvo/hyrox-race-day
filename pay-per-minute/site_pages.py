#!/usr/bin/env python3
"""Render the crawlable pages of Price of Sport (priceofsport.com) from data.json.

Writes into site/ beside this file:
  index.html, data.json, game/            the interactive app (copied)
  premier-league-wages/                   league hub: every player's wage, ranked
  clubs/<club>/                           one page per club
  players/<player>/                       one page per tracked player
  sitemap.xml, robots.txt

Usage: python3 site_pages.py   (renders from the existing data.json)
SITE_URL sets the absolute address used in canonical links and the sitemap.
"""
import datetime, html, json, os, pathlib, re, shutil, statistics

import og

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "site"
# IndexNow key: public by design (it's served at /<key>.txt); it only proves we control the site when we ping Bing.
INDEXNOW_KEY = "cf7abdfe87c1a4da0e89a01596b80a73"
SITE_URL = os.environ.get("SITE_URL", "https://web-production-3f6f022b.up.railway.app").rstrip("/")

CLUB_NAMES = {
    "ARS": "Arsenal", "AVL": "Aston Villa", "BOU": "Bournemouth", "BRE": "Brentford", "BHA": "Brighton & Hove Albion",
    "CHE": "Chelsea", "COV": "Coventry City", "CRY": "Crystal Palace", "EVE": "Everton", "FUL": "Fulham",
    "HUL": "Hull City", "IPS": "Ipswich Town", "LEE": "Leeds United", "LIV": "Liverpool", "MCI": "Manchester City",
    "MUN": "Manchester United", "NEW": "Newcastle United", "NFO": "Nottingham Forest", "TOT": "Tottenham Hotspur",
    "SUN": "Sunderland",
}
CLUB_COLOURS = {
    "ARS": "#DB0007", "AVL": "#670E36", "BOU": "#B50E12", "BRE": "#C8102E", "BHA": "#0057B8", "CHE": "#034694",
    "COV": "#3BA6E1", "CRY": "#1B458F", "EVE": "#003399", "FUL": "#1A1A1A", "HUL": "#E67E00", "IPS": "#0044A9",
    "LEE": "#1D428A", "LIV": "#C8102E", "MCI": "#5B9FD6", "MUN": "#DA291C", "NEW": "#241F20", "NFO": "#DD0000",
    "TOT": "#132257", "SUN": "#EB172B",
}
GAMES = [("daily.html", "daily"), ("season.html", "season-simulator"), ("draft.html", "draft"), ("guess.html", "guess-the-wage"), ("imposter.html", "imposter"),
         ("game.html", "higher-or-lower"), ("costs-more.html", "what-costs-more")]
# Where readers send corrections: the Tally form (a CORRECTIONS_URL env var overrides it).
CORRECTIONS_URL = os.environ.get("CORRECTIONS_URL", "https://tally.so/r/jex7W4")
WAGE_REVIEW = "December 2026"  # month of the last full wage review; update after each two-monthly check

LEGACY_DIRS = ["players", "clubs", "premier-league-wages", "premier-league-manager-salaries", "team-of-the-week",
               "north-south-divide", "game", "daily", "draft", "guess-the-wage", "imposter", "what-costs-more"]
FAVICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#14213D"/>'
           '<path d="M14 30 31 13h18v18L32 48a4 4 0 0 1-5.7 0L14 35.7a4 4 0 0 1 0-5.7z" fill="#D62F28"/>'
           '<circle cx="41" cy="21" r="4" fill="#14213D"/>'
           '<text x="30" y="38" font-family="Arial, sans-serif" font-weight="700" font-size="16" fill="#fff" text-anchor="middle">£</text></svg>')
POS_WORD = {"GK": "goalkeeper", "DEF": "defender", "MID": "midfielder", "FWD": "forward"}
UNITS = [  # (one, many, price)
    ("Freddo", "Freddos", 0.30), ("meal deal", "meal deals", 4.0), ("pint", "pints", 5.0),
    ("Premier League match ticket", "match tickets", 50.0), ("replica shirt", "replica shirts", 85.0),
    ("season ticket", "season tickets", 800.0), ("average UK salary", "average UK salaries", 37000.0),
    ("average UK house", "average UK houses", 270000.0),
]
ACTIONS = [  # key, singular, plural, positions
    ("goals", "goal", "Goals", {"DEF", "MID", "FWD"}),
    ("assists", "assist", "Assists", {"DEF", "MID", "FWD"}),
    ("ga", "goal or assist", "Goals + assists", {"DEF", "MID", "FWD"}),
    ("tackles", "tackle", "Tackles", {"DEF", "MID", "FWD"}),
    ("recoveries", "ball recovery", "Recoveries", {"DEF", "MID", "FWD"}),
    ("defcon", "defensive action", "Defensive actions", {"DEF", "MID", "FWD"}),
    ("saves", "save", "Saves", {"GK"}),
    ("cs", "clean sheet", "Clean sheets", {"GK", "DEF"}),
    ("pen_saves", "penalty save", "Penalties saved", {"GK"}),
    ("gc", "goal conceded", "Goals conceded", {"GK"}),
    ("og", "own goal", "Own goals", {"GK", "DEF", "MID", "FWD"}),
]

e = lambda s: html.escape(str(s), quote=True)

# What people actually type: "man city wages", "spurs wages", "man utd wages".
SHORT_NAMES = {"MCI": "Man City", "MUN": "Man Utd", "TOT": "Spurs", "NEW": "Newcastle", "NFO": "Forest",
               "BHA": "Brighton", "AVL": "Villa", "CRY": "Palace", "LEE": "Leeds", "COV": "Coventry", "IPS": "Ipswich", "HUL": "Hull"}
BRAND = " | Price of Sport"
TITLE_MAX = 60  # Google cuts titles at roughly 60 characters


def with_brand(title):
    """Add the brand to a title only when the whole thing still fits, so the keywords at the front never get cut."""
    return title + BRAND if len(title + BRAND) <= TITLE_MAX else title


def slugify(text):
    import unicodedata
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-")


def gbp(v):
    return f"£{v:,.0f}"


def compact(v):
    if v >= 1e6:
        return f"£{v / 1e6:.2f}".rstrip("0").rstrip(".") + "m"
    if v >= 1e3:
        return f"£{int(v / 1e3 + 0.5):,}k"  # round half up, like the app
    return f"£{v:,.0f}"


def money(v):
    return f"£{v:,.0f}" if v >= 100 else f"£{v:,.2f}"


def duration(sec):
    if sec < 90:
        n = max(1, round(sec))
        return f"{n} second{'s' if n != 1 else ''}"
    if sec < 5400:
        return f"{round(sec / 60)} minutes"
    if sec < 172800:
        h = sec / 3600
        return f"{h:.1f} hours" if h < 10 else f"{round(h)} hours"
    return f"{sec / 86400:.1f} days"


def count(p, key):
    return p["goals"] + p["assists"] if key == "ga" else (p.get(key) or 0)


def ordinal(n):
    return f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"


def enrich(data):
    """Add the figures the app computes in the browser: pay so far, pay per minute, value score, ranks."""
    start = datetime.datetime.fromisoformat(data["season_start"].replace("Z", "+00:00"))
    built = datetime.datetime.fromisoformat(data["built_at"])
    days = max(0.0, (built - start).total_seconds() / 86400)
    players = data["players"]
    for p in players:
        p["earned"] = p["weekly"] / 7 * days
        p["ppm"] = p["earned"] / p["minutes"] if p["minutes"] else None
        p["club"] = CLUB_NAMES.get(p["team"], p["team"])
        p["club_slug"] = slugify(p["club"])
        p.setdefault("display", p["full_name"])
        p.setdefault("slug", slugify(p["display"]))
    pool = [p for p in players if p["minutes"] >= data["rating_min_minutes"] and p.get("rating") is not None]

    def pct(key):
        vals = sorted(p[key] for p in pool)
        def f(v):
            if len(vals) < 2:
                return 50
            below = sum(x < v for x in vals)
            same = sum(x == v for x in vals)
            return (below + (same - 1) / 2) / (len(vals) - 1) * 100
        return f
    r_pct, c_pct = pct("rating"), pct("ppm")
    for p in players:
        p["value"] = round((r_pct(p["rating"]) + (100 - c_pct(p["ppm"]))) / 2) if p in pool else None
    by_wage = sorted(players, key=lambda p: -p["weekly"])
    for i, p in enumerate(by_wage):
        p["league_rank"] = 1 + sum(q["weekly"] > p["weekly"] for q in players)
        p["club_rank"] = 1 + sum(q["weekly"] > p["weekly"] for q in players if q["team"] == p["team"])
    data["days"] = days
    return data


# ---------- page shell ----------

def shared_assets():
    src = (HERE / "index.html").read_text(encoding="utf-8")
    css = re.search(r"<style>(.*?)</style>", src, re.S).group(1)
    sprite = re.search(r'(<svg width="0" height="0".*?</svg>)', src, re.S).group(1)
    fonts = re.search(r'(<link rel="stylesheet" href="https://fonts.googleapis.com[^>]+>)', src).group(1)
    return css, sprite, fonts


PAGE_CSS = """
.mgr { display: flex; gap: 12px; align-items: center; border: 1px solid var(--line); border-radius: 10px; background: var(--sheet); padding: 12px 16px; margin-top: 10px; }
.mgr small { color: var(--muted); text-transform: uppercase; letter-spacing: .06em; font-size: 11px; }
.page { max-width: 1040px; margin: 0 auto; display: grid; gap: 32px; padding-block: 24px 16px; }
.crumbs { font-size: 13px; color: var(--muted); display: flex; flex-wrap: wrap; gap: 6px; }
.crumbs a { color: var(--muted); }
.ph { display: grid; gap: 12px; }
.ph h1 { font-size: clamp(40px, 7vw, 72px); }
.ph .meta { display: flex; flex-wrap: wrap; gap: 8px 14px; align-items: center; color: var(--muted); font-size: 14px; }
.answer { font-size: 18px; line-height: 1.55; max-width: 68ch; }
.answer strong { color: var(--accent); }
.page h2 { font-size: clamp(24px, 3.4vw, 32px); }
.page section { display: grid; gap: 14px; }
.facts { display: grid; grid-template-columns: repeat(auto-fit, minmax(230px, 1fr)); gap: 12px; }
.facts li { list-style: none; background: var(--sheet); border: 1px solid var(--line); border-radius: 6px; padding: 12px 14px; display: flex; gap: 10px; align-items: flex-start; }
.facts li .ic { color: var(--accent); margin-top: 2px; }
.facts ul { margin: 0; padding: 0; }
.tscroll { overflow-x: auto; background: var(--sheet); border: 1px solid var(--line); border-radius: 6px; }
.wtable { width: 100%; border-collapse: collapse; font-size: 14px; }
.wtable th { text-align: left; font: 600 11px/1.2 var(--body); text-transform: uppercase; letter-spacing: .08em; color: var(--muted); background: var(--paper); padding: 10px 12px; border-bottom: 1px solid var(--line); white-space: nowrap; }
.wtable td { padding: 10px 12px; border-bottom: 1px solid var(--line); vertical-align: middle; }
.wtable tr:last-child td { border-bottom: 0; }
.wtable .n { text-align: right; font-family: var(--mono); font-variant-numeric: tabular-nums; white-space: nowrap; }
.wtable th.n { text-align: right; }
.wtable .c { text-align: right; font-family: var(--mono); font-variant-numeric: tabular-nums; }
.wtable th.c { text-align: right; font-family: var(--body); }
.wtable .win { color: var(--good); font-weight: 600; }
.wtable .win .ic { width: 1em; height: 1em; }
.wtable .hl td { background: var(--accent-soft); }
.wtable a { color: var(--ink); font-weight: 600; text-decoration: none; }
.wtable a:hover { text-decoration: underline; }
.wtable .ppm { color: var(--accent); font-weight: 600; }
.who-cell { display: flex; align-items: center; gap: 10px; min-width: 0; }
.faq details { background: var(--sheet); border: 1px solid var(--line); border-radius: 6px; padding: 12px 16px; }
.faq details + details { margin-top: 8px; }
.faq summary { font-weight: 600; cursor: pointer; }
.faq p { margin-top: 8px; color: var(--muted); max-width: 70ch; }
.source { color: var(--muted); font-size: 13px; max-width: 75ch; }
.cta { display: inline-flex; align-items: center; gap: 8px; background: var(--ink); color: var(--paper); text-decoration: none; padding: 10px 16px; border-radius: 4px; font-weight: 600; justify-self: start; }
.chips { display: flex; flex-wrap: wrap; gap: 8px; }
.chips a { display: inline-flex; align-items: center; gap: 8px; background: var(--sheet); border: 1px solid var(--line); border-radius: 999px; padding: 6px 12px 6px 6px; color: var(--ink); text-decoration: none; font-size: 14px; }
.chips a:hover { border-color: var(--ink); }
.page-footer { color: var(--muted); font-size: 13px; max-width: 1040px; margin: 0 auto; padding-block: 8px 24px; display: grid; gap: 6px; }
@media (max-width: 720px) {
  .wtable .opt { display: none; } .answer { font-size: 16px; }
  .wtable th, .wtable td { padding: 9px 8px; }
  .wtable .chip { display: none; }
}
"""

PL_MENU = [("/premier-league/", "house", "Overview"), ("/premier-league/#players", "list", "Players"),
           ("/premier-league/wages/", "note", "Wages table"), ("/premier-league/highest-paid-players/", "trophy", "Highest paid"), ("/premier-league/average-salary/", "scale", "Average salary"), ("/premier-league/salary-after-tax/", "wallet", "Salary after tax"), ("/premier-league/best-value-players/", "scale", "Best value"),
           ("/premier-league/#actions", "receipt", "Price per action"), ("/premier-league/#clubs", "shield", "Clubs"),
           ("/premier-league/manager-salaries/", "whistle", "Managers"), ("/premier-league/team-of-the-week/", "trophy", "Team of the week"), ("/premier-league/team-of-the-season/", "trophy", "Team of the season"),
           ("/premier-league/north-south-divide/", "compass", "North v South"), ("/premier-league/#team", "users", "Team breakdown"),
           ("/premier-league/paid-to-watch/", "bench", "Paid to watch"), ("/premier-league/transfers/january-2027/", "shuffle", "January transfers"), ("/premier-league/#you", "user", "You vs them")]
GAMES_MENU = [("/premier-league/daily/", "calendar", "Daily challenge"), ("/premier-league/season-simulator/", "whistle", "Season simulator"),
              ("/premier-league/daily-season/", "calendar", "Daily season"),
              ("/premier-league/draft/", "trophy", "Wage-cap draft"),
              ("/premier-league/guess-the-wage/", "note", "Guess the wage"), ("/premier-league/imposter/", "users", "Who's the imposter?"),
              ("/premier-league/higher-or-lower/", "shuffle", "Higher or lower"), ("/premier-league/what-costs-more/", "house", "What costs more?"),
              ("/salary-calculator/", "clock", "Salary calculator")]
GOLF_MENU = [("/golf/", "trophy", "Prize money per shot"), ("/golf/masters/prize-money/", "target", "The Masters"),
             ("/golf/pga-championship/prize-money/", "target", "PGA Championship"), ("/golf/us-open/prize-money/", "target", "US Open"),
             ("/golf/the-open/prize-money/", "target", "The Open"),
             ("/golf/money-list/", "coins", "Money lists 2026"), ("/golf/liv-signing-fees/", "wallet", "LIV signing fees"),
             ("/golf/higher-or-lower/", "shuffle", "Golf higher or lower"), ("/golf-v-football/", "clock", "Golfers v footballers"), ("/golf/caddies/", "briefcase", "Caddie leaderboard"), ("/golf/daily/", "calendar", "Golf daily challenge")]
TAG_MARK = ('<svg class="mark" viewBox="0 0 64 64" aria-hidden="true"><path d="M10 30 29 11h20v20L30 50a4 4 0 0 1-5.7 0L10 35.7a4 4 0 0 1 0-5.7z" fill="currentColor"/>'
            '<circle cx="41" cy="19" r="4.5" fill="var(--ink)"/></svg>')
NAV_CSS = """
.topnav .brand { display: inline-flex; align-items: center; gap: 8px; }
.topnav .brand .mark { width: 22px; height: 22px; color: var(--accent); flex: none; }
.topnav-in { position: relative; }
.menus { display: flex; align-items: center; gap: 2px; margin-left: auto; }
.menu { position: static; }
.menu > summary { list-style: none; cursor: pointer; color: var(--paper); opacity: .8; font-size: 14px; font-weight: 500; padding: 6px 10px; border-radius: 4px; display: inline-flex; align-items: center; gap: 6px; white-space: nowrap; }
.menu > summary::-webkit-details-marker { display: none; }
.menu > summary::after { content: ""; width: 7px; height: 7px; border-right: 2px solid currentColor; border-bottom: 2px solid currentColor; transform: rotate(45deg) translateY(-2px); }
.menu[open] > summary, .menu > summary:hover, .menu.here > summary { opacity: 1; background: color-mix(in srgb, var(--paper) 14%, transparent); }
.menu > summary:focus-visible, .navlink:focus-visible, .menu-panel a:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
.menu-panel { position: absolute; right: 0; top: calc(100% + 6px); z-index: 20; width: min(560px, calc(100vw - 24px)); background: var(--sheet); color: var(--ink);
  border: 1px solid var(--line); border-radius: 8px; box-shadow: 0 12px 32px rgba(0,0,0,.18); padding: 10px; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 2px; }
.menu-panel a { display: flex; align-items: center; gap: 8px; color: var(--ink); text-decoration: none; padding: 9px 10px; border-radius: 6px; font-size: 14px; }
.menu-panel a .ic { color: var(--accent); }
.menu-panel a:hover, .menu-panel a[aria-current="page"] { background: var(--paper); }
.menu-panel .panel-h { grid-column: 1 / -1; font-size: 11px; text-transform: uppercase; letter-spacing: .1em; color: var(--muted); font-weight: 600; padding: 4px 10px 6px; }
.navlink { color: var(--paper); opacity: .8; text-decoration: none; font-size: 14px; font-weight: 500; padding: 6px 10px; border-radius: 4px; white-space: nowrap; }
.navlink:hover, .navlink[aria-current="page"] { opacity: 1; background: color-mix(in srgb, var(--paper) 14%, transparent); }
.soon { color: var(--paper); opacity: .45; font-size: 14px; padding: 6px 10px; white-space: nowrap; cursor: default; }
.soon small { font-size: 10px; text-transform: uppercase; letter-spacing: .08em; margin-left: 3px; }
@media (max-width: 720px) {
  .topnav-in { flex-wrap: wrap; padding-block: 8px 4px; }
  .menus { margin-left: 0; width: 100%; overflow-x: auto; scrollbar-width: none; }
  .menu-panel { left: 0; right: 0; width: auto; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); max-height: 70vh; overflow-y: auto; }
  .menu > summary, .navlink, .soon { padding: 6px 8px; font-size: 13px; }
}
"""
NAV_JS = """<script>
(() => {
  const menus = [...document.querySelectorAll('.topnav .menu')];
  menus.forEach(m => m.addEventListener('toggle', () => { if (m.open) menus.forEach(o => { if (o !== m) o.open = false; }); }));
  document.addEventListener('click', e => { if (!e.target.closest('.topnav .menu')) menus.forEach(m => m.open = false); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape') menus.forEach(m => m.open = false); });
  addEventListener('hashchange', () => menus.forEach(m => m.open = false));
  document.querySelectorAll('.menu-panel a').forEach(a => a.addEventListener('click', () => menus.forEach(m => m.open = false)));
})();
</script>"""


def nav_html(current=""):
    def links(items):
        return "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == current else ""}>{ic(i)}{e(l)}</a>' for h, i, l in items)
    game_paths = [h for h, _, _ in GAMES_MENU] + ["/premier-league/games/"]
    here_pl = current.startswith("/premier-league/") and current not in game_paths
    here_golf = current.startswith("/golf")
    here_g = current in game_paths
    return (f'<nav class="topnav" aria-label="Main">\n  <div class="topnav-in">\n'
            f'    <a class="brand" href="/">{TAG_MARK}Price of <span>Sport</span></a>\n    <div class="menus">\n'
            f'      <details class="menu{" here" if here_pl else ""}"><summary>Premier League</summary><div class="menu-panel"><span class="panel-h">Premier League 2026/27</span>{links(PL_MENU)}</div></details>\n'
            f'      <details class="menu{" here" if here_g else ""}"><summary>Games</summary><div class="menu-panel"><span class="panel-h">Premier League games</span>{links(GAMES_MENU + [("/premier-league/games/", "list", "All games")])}</div></details>\n'
            f'      <details class="menu{" here" if here_golf else ""}"><summary>Golf</summary><div class="menu-panel"><span class="panel-h">Golf majors</span>{links(GOLF_MENU)}</div></details>\n'
            f'      <a class="navlink" href="/about/"{" aria-current=\"page\"" if current == "/about/" else ""}>About</a>\n'
            f'    </div>\n  </div>\n</nav>')


def html_unescape(t):
    return html.unescape(t) if False else t.replace("&amp;", "&").replace("&#39;", "'")


def daily_season(html):
    """Turn the season simulator's source into the daily season page: same game, its own title and intro."""
    swaps = [("<title>Premier League season simulator · Price of Sport</title>", "<title>Daily season: today's Premier League draw · Price of Sport</title>"),
             ("Sign a Premier League XI at real reported wages and simulate all 38 games. Win the title on the lowest wage bill, or get relegated on the highest.",
              "One Premier League draw a day, the same shortlists for everyone. Sign an XI at real reported wages, simulate the season and climb today's leaderboard."),
             ("<h1>Season <span>simulator</span></h1>", "<h1>Daily <span>season</span></h1>"),
             ("Sign eleven real Premier League players at their reported wages, then play out all 38 games against the other 19 clubs. "
              "Win the title on the smallest wage bill you can, or get relegated on the biggest.",
              "One draw a day, the same shortlists for everyone. Sign eleven real Premier League players at their reported wages and play out all 38 games. "
              "You get one go at each aim, and a new draw at midnight UK time.")]
    for a, b in swaps:
        assert a in html, a
        html = html.replace(a, b, 1)
    return html


def brand_static(html, current):
    """Give a hand-written page (the app and the games) the shared nav, favicon and brand."""
    # The source files carry a noindex for their raw copies (e.g. on GitHub Pages); the built pages must not.
    html = html.replace('<meta name="robots" content="noindex" data-source-copy>\n', "")
    html = re.sub(r'<nav class="topnav".*?</nav>', lambda m: nav_html(current), html, count=1, flags=re.S)
    html = html.replace("</style>", NAV_CSS + "</style>", 1)
    title = re.search(r"<title>(.*?)</title>", html, re.S).group(1)
    desc = re.search(r'<meta name="description" content="([^"]*)"', html)
    extra = (f'<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n<link rel="icon" href="/favicon.ico" sizes="any">\n<link rel="canonical" href="{e(SITE_URL + current)}">\n'
             f'<meta property="og:type" content="website">\n<meta property="og:site_name" content="Price of Sport">\n'
             f'<meta property="og:title" content="{title}">\n<meta property="og:url" content="{e(SITE_URL + current)}">\n'
             + (f'<meta property="og:description" content="{desc.group(1)}">\n' if desc else "") + og_meta(current, html_unescape(title)) + "\n")
    html = html.replace("</head>", extra + "</head>", 1) if "</head>" in html else html.replace("<style>", extra + "<style>", 1)
    if current == "/premier-league/daily/" and SIGNUP_ACTION:
        box = '<div style="max-width:1040px;margin:24px auto;padding:0 16px">' + signup_html() + "</div>"
        html = html.replace("</body>", box + "\n</body>", 1) if "</body>" in html else html + box
    html = html.replace("</body>", NAV_JS + "\n</body>", 1) if "</body>" in html else html + "\n" + NAV_JS + "\n"
    return html

def ic(name, cls=""):
    return f'<svg class="ic{(" " + cls) if cls else ""}" aria-hidden="true"><use href="#i-{name}"/></svg>'


def chip(team):
    return f'<span class="chip" style="background:{CLUB_COLOURS.get(team, "#555")}">{e(team)}</span>'


def og_path(path):
    """Where a page's share card lives: /og/<page path>.png (the home page is /og/home.png)."""
    return "/og/" + (path.strip("/") or "home") + ".png"


def og_meta(path, title):
    img = SITE_URL + og_path(path)
    return (f'<meta property="og:image" content="{e(img)}">\n<meta property="og:image:width" content="1200">\n'
            f'<meta property="og:image:height" content="630">\n<meta property="og:image:alt" content="{e(title)}">\n'
            f'<meta name="twitter:card" content="summary_large_image">\n<meta name="twitter:image" content="{e(img)}">')


def page(assets, *, path, title, description, body, current="", jsonld=None):
    css, sprite, fonts = assets
    url = SITE_URL + path
    ld = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (jsonld or []))
    return f"""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<link rel="canonical" href="{e(url)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Price of Sport">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{e(url)}">
{og_meta(path, title)}
<link rel="preconnect" href="https://fonts.googleapis.com">
{fonts}
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="alternate" type="application/rss+xml" title="Price of Sport" href="/feed.xml">
<style>{css}{PAGE_CSS}{NAV_CSS}</style>
{ld}
</head>
<body>
{sprite}
{nav_html(current or path)}
<main class="page">
{body}
</main>
{GOLF_FOOTER if path.startswith("/golf/") else ""}<footer class="page-footer"{' hidden' if path.startswith("/golf/") else ''}>
  <p>Wages are reported estimates: clubs don't publish salaries. Minutes, goals and other stats come from the Fantasy Premier League API (Opta data) and refresh several times a day.</p>
  <p><a href="/premier-league/wages/">Premier League wages table</a> · <a href="/premier-league/highest-paid-players/">Highest paid players</a> · <a href="/premier-league/manager-salaries/">Manager salaries</a> · <a href="/premier-league/average-salary/">Average salary</a> · <a href="/premier-league/best-value-players/">Best value players</a> · <a href="/premier-league/games/">Quiz games</a> · <a href="/premier-league/">Pay per minute app</a> · <a href="/about/">How it works</a> · <a href="/">Price of Sport</a></p>
</footer>
{NAV_JS}
</body>
</html>
"""


GOLF_FOOTER = """<footer class="page-footer">
  <p>Prize money is official tournament prize money in US dollars, from each event's published results. Estimates (balls, gloves, caddie's cut, distance walked) are based on stated assumptions.</p>
  <p><a href="/golf/">Golf prize money per shot</a> · <a href="/golf/masters/prize-money/">Masters prize money</a> · <a href="/golf/the-open/prize-money/">The Open prize money</a> · <a href="/premier-league/">Premier League pay per minute</a> · <a href="/about/">How it works</a> · <a href="/">Price of Sport</a></p>
</footer>"""

# Newsletter sign-up: works with any provider's plain HTML form (Kit, Beehiiv, MailerLite, Buttondown...).
# Set SIGNUP_ACTION to the form's action URL (and SIGNUP_FIELD if its email field isn't called "email").
# Until it's set, no box is shown.
SIGNUP_ACTION = os.environ.get("SIGNUP_ACTION", "").strip()
SIGNUP_FIELD = os.environ.get("SIGNUP_FIELD", "email").strip() or "email"
SIGNUP_CSS = """
.signup { border: 1px solid var(--line); border-radius: 10px; background: var(--sheet); padding: 18px; display: grid; gap: 10px; max-width: 640px; }
.signup h2, .signup h3 { margin: 0; }
.signup form { display: flex; gap: 8px; flex-wrap: wrap; }
.signup input[type=email] { flex: 1 1 220px; font: inherit; padding: 12px; border: 1px solid var(--line); border-radius: 6px; background: var(--paper); color: var(--ink); }
.signup button { font: 600 15px/1 inherit; padding: 12px 18px; border-radius: 6px; border: 0; background: var(--ink); color: var(--paper); cursor: pointer; }
.signup small { color: var(--muted); }
"""


def signup_html(heading="Get the daily challenge by email"):
    if not SIGNUP_ACTION:
        return ""
    return (f'<style>{SIGNUP_CSS}</style><section class="signup" aria-labelledby="signup-h"><h3 id="signup-h">{e(heading)}</h3>'
            '<p class="lede" style="margin:0">One short email: today\'s puzzles, the week\'s most overpaid player and the best value. Free, unsubscribe any time.</p>'
            f'<form action="{e(SIGNUP_ACTION)}" method="post" target="_blank" rel="noopener">'
            f'<label class="sr" for="signup-email">Email address</label><input id="signup-email" type="email" name="{e(SIGNUP_FIELD)}" placeholder="you@example.com" required autocomplete="email">'
            '<button type="submit">Sign up</button></form><small>We only use your email to send this newsletter.</small></section>')


def rss(data):
    """RSS feed for newsletter tools (RSS-to-email): a daily-challenge item per day and a card per gameweek."""
    import email.utils
    today = datetime.date.fromisoformat(data["built_at"][:10])
    items = []
    for back in range(14):
        d = today - datetime.timedelta(days=back)
        stamp = email.utils.format_datetime(datetime.datetime(d.year, d.month, d.day, 6, 0, tzinfo=datetime.timezone.utc))
        items.append((stamp, f"Daily challenge, {d.strftime('%-d %B %Y')}",
                      f"{SITE_URL}/premier-league/daily/#{d.isoformat()}",
                      "Five rounds of football money questions, the same for everyone today. Plus the daily golf quiz.", None))
    for path, p, st in (data.get("_awards") or {}).values():
        g = (data.get("gameweeks") or [{}])[-1].get("gw")
        kind = "Most overpaid" if "overpaid" in path else "Best value"
        stamp = email.utils.format_datetime(datetime.datetime.fromisoformat(data["built_at"]))
        items.append((stamp, f"{kind} of gameweek {g}: {p['display']}", f"{SITE_URL}/premier-league/team-of-the-week/",
                      f"{p['display']} ({p['club']}): {money(p['weekly'] / max(1, st['m']))} per minute that week, match rating {st['r']:.1f}.", SITE_URL + path))
    body = "".join(
        f"<item><title>{e(t)}</title><link>{e(l)}</link><guid isPermaLink=\"false\">{e(l + '|' + t)}</guid><pubDate>{stamp}</pubDate>"
        f"<description>{e(desc)}</description>" + (f'<enclosure url="{e(img)}" type="image/png" length="0"/>' if img else "") + "</item>"
        for stamp, t, l, desc, img in items)
    return ('<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>Price of Sport</title>'
            f"<link>{SITE_URL}/</link><description>Daily football and golf money games, and the week's most overpaid player.</description>"
            f"<language>en-gb</language>{body}</channel></rss>\n")


def faq_ld(qas):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in qas]}


def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": name, "item": SITE_URL + href} for i, (name, href) in enumerate(items)]}


def faq_html(qas):
    return '<section class="faq"><h2>' + ic("sparkle", "h-ic") + "Questions</h2>" + "".join(
        f"<details{' open' if i == 0 else ''}><summary>{e(q)}</summary><p>{a}</p></details>" for i, (q, a) in enumerate(qas)) + "</section>"


def crumbs_html(items):
    parts = [f'<a href="{href}">{e(name)}</a>' for name, href in items[:-1]] + [f"<span>{e(items[-1][0])}</span>"]
    return '<nav class="crumbs" aria-label="Breadcrumb">' + " / ".join(parts) + "</nav>"


def source_text(p):
    src = p.get("source") or ""
    return "press reports" if src.strip().lower() == "reported estimate" else src


def player_link(p):
    return f'<a href="/premier-league/players/{p["slug"]}/">{e(p["display"])}</a>'


def player_table(rows, highlight=None, show_club=True):
    head = ("<tr><th class='opt'>#</th><th>Player</th>" + ("<th class='opt'>Club</th>" if show_club else "")
            + "<th class='opt'>Pos</th><th class='n'>Weekly</th><th class='n opt'>Yearly</th>"
              "<th class='n opt'>Minutes</th><th class='n'>£ per min</th></tr>")
    body = "".join(
        f"<tr{' class=hl' if p is highlight else ''}><td class='n opt'>{i + 1}</td>"
        f"<td><span class='who-cell'>{chip(p['team'])}{player_link(p)}</span></td>"
        + (f"<td class='opt'><a href='/premier-league/clubs/{p['club_slug']}/'>{e(p['club'])}</a></td>" if show_club else "")
        + f"<td class='opt'>{p['pos']}</td><td class='n'>{gbp(p['weekly'])}</td><td class='n opt'>{compact(p['weekly'] * 52)}</td>"
          f"<td class='n opt'>{p['minutes']:,}</td><td class='n ppm'>{money(p['ppm']) if p['ppm'] else '–'}</td></tr>"
        for i, p in enumerate(rows))
    return f"<div class='tscroll'><table class='wtable'><thead>{head}</thead><tbody>{body}</tbody></table></div>"


# ---------- player pages ----------

def render_player(assets, data, p):
    players, season, gw = data["players"], data["season"], data["gameweek"]
    name, club = p["display"], p["club"]
    yearly = p["weekly"] * 52
    per_sec = p["weekly"] / 604800
    mates = sorted([q for q in players if q["team"] == p["team"]], key=lambda q: -q["weekly"])
    top_mate = mates[0]
    ppm_txt = money(p["ppm"]) if p["ppm"] else None

    # Contract end: a sourced player note wins (it can be newer than the trackers), then Capology's date.
    note_c = ((data.get("_notes") or {}).get(p["slug"]) or {}).get("contract_until")
    contract = re.split(r"[,(]", note_c)[0].strip() if note_c else ""
    if not contract and p.get("contract_until"):
        try:
            contract = datetime.date.fromisoformat(p["contract_until"]).strftime("%B %Y")
        except ValueError:
            contract = ""
    on_contract = f", on a contract until {contract}" if contract and not note_c else (f", contracted until {contract}" if contract else "")
    # The first sentence answers the question people search ("X salary per week") in the form Google lifts into its answer box.
    lead = f"{e(name)}'s salary is <strong>{gbp(p['weekly'])} per week</strong> ({compact(yearly)} a year) at {e(club)}{e(on_contract)}."
    if ppm_txt:
        answer = (lead + f" He has played {p['minutes']:,} Premier League minutes after gameweek {gw}, so every minute on the pitch "
                  f"has cost <strong>{ppm_txt}</strong>.")
        desc = (f"{name} earns {gbp(p['weekly'])} a week ({compact(yearly)} a year) at {club}{on_contract}. "
                f"That's {ppm_txt} for every Premier League minute played in {season}.")
    else:
        answer = lead + f" He has been paid <strong>{compact(p['earned'])}</strong> this season without playing a Premier League minute."
        desc = (f"{name} earns {gbp(p['weekly'])} a week ({compact(yearly)} a year) at {club}{on_contract}, "
                f"and has been paid {compact(p['earned'])} in {season} without a league minute.")

    th = take_home(p["weekly"] * 52)
    tiles = [("wallet", "Weekly wage", gbp(p["weekly"]), f"{compact(yearly)} a year, before tax"),
             ("scale", "After tax", compact(th["net"] / 52), "a week, rough UK estimate"),
             ("clock", "Per minute played", ppm_txt or "No minutes", f"{p['minutes']:,} league minutes"),
             ("coins", "Paid so far", compact(p["earned"]), f"{round(data['days'])} days of {season}"),
             *([("calendar", "Contract until", contract, "reported expiry")] if contract else []),
             ("star", "Rating", f"{p['rating']:.1f}" if p.get("rating") is not None else "–", "out of 10, from FPL BPS"),
             ("scale", "Value score", f"{p['value']}/100" if p.get("value") is not None else "–", "rating vs cost per minute"),
             ("trophy", "Wage rank", ordinal(p["league_rank"]), f"in the league, {ordinal(p['club_rank'])} at {club}")]
    tiles_html = '<div class="tiles">' + "".join(
        f'<div class="tile"><span class="label">{ic(i)}{e(l)}</span><b>{e(v)}</b><small>{e(s)}</small></div>' for i, l, v, s in tiles) + "</div>"

    fun = []
    for one, many, price in UNITS[:2] + UNITS[3:4] + UNITS[6:7]:
        sec = price / per_sec
        if sec < 1:
            fun.append(("clock", f"Earns <strong>{per_sec / price:.1f} {many}</strong> every second, day and night."))
        else:
            fun.append(("clock", f"Earns {'an' if one[0].lower() in 'aeiou' else 'a'} {one} every <strong>{duration(sec)}</strong>."))
    if p["goals"]:
        per_goal = p["earned"] / p["goals"]
        fun.append(("ball", f"Each league goal has cost <strong>{per_goal / 4:,.0f} meal deals</strong> ({compact(per_goal)})."))
    if p["pos"] == "GK" and p.get("saves"):
        fun.append(("glove", f"Each save has cost <strong>{p['earned'] / p['saves'] / 5:,.0f} pints</strong> ({compact(p['earned'] / p['saves'])})."))
    if p["ppm"]:
        fun.append(("ticket", f"Every minute on the pitch costs <strong>{p['ppm'] / 50:,.0f} match tickets</strong>."))
    fun_html = '<section><h2>' + ic("sparkle", "h-ic") + 'What that buys</h2><div class="facts"><ul class="facts">' + "".join(
        f"<li>{ic(i)}<span>{t}</span></li>" for i, t in fun) + "</ul></div></section>"

    rows = []
    for key, single, plural, pos in ACTIONS:
        if p["pos"] not in pos:
            continue
        n = count(p, key)
        rows.append(f"<tr><td>{e(plural)}</td><td class='n'>{n}</td><td class='n ppm'>{compact(p['earned'] / n) if n else '–'}</td></tr>")
    actions_html = ('<section><h2>' + ic("receipt", "h-ic") + 'Cost per action</h2>'
                    f"<p class='lede'>What {e(name)} has been paid this season for each one, in the Premier League. Only actions that suit a {POS_WORD[p['pos']]} are shown.</p>"
                    "<div class='tscroll'><table class='wtable'><thead><tr><th>Action</th><th class='n'>This season</th><th class='n'>Paid per action</th></tr></thead><tbody>"
                    + "".join(rows) + "</tbody></table></div></section>")

    club_html = (f'<section><h2>{ic("shield", "h-ic")}{e(club)} wages</h2>'
                 + player_table(mates[:12], highlight=p, show_club=False)
                 + f'<a class="cta" href="/premier-league/clubs/{p["club_slug"]}/">{ic("shield")}All {e(club)} wages</a></section>')

    earn_rows = [("second", per_sec), ("minute", p["weekly"] / 10080), ("hour", p["weekly"] / 168), ("day", p["weekly"] / 7),
                 ("week", p["weekly"]), ("month", p["weekly"] * 52 / 12), ("year", yearly)]
    earn_html = (f'<section><h2>{ic("clock", "h-ic")}How much does {e(name)} earn a second, minute and day?</h2>'
                 f"<p class='lede'>His reported wage, spread evenly around the clock, before tax.</p>"
                 "<div class='tscroll'><table class='wtable'><thead><tr><th>Per</th><th class='n'>Earns</th></tr></thead><tbody>"
                 + "".join(f"<tr><td>{unit.capitalize()}</td><td class='n'>{money(v) if v < 1000 else gbp(round(v))}</td></tr>" for unit, v in earn_rows)
                 + "</tbody></table></div></section>")
    note = (data.get("_notes") or {}).get(p["slug"])
    note_html = ""
    if note:
        checked = datetime.date.fromisoformat(note["checked"]).strftime("%-d %B %Y")
        note_html = (f'<section><h2>{ic("note", "h-ic")}{e(name)}\'s contract</h2>'
                     + "".join(f"<p class='lede'>{e(t)}</p>" for t in note["paragraphs"])
                     + "<p class='source'>Sources: " + " · ".join(f'<a href="{e(u)}" rel="nofollow noopener">{e(l)}</a>' for l, u in note["sources"])
                     + f". Checked {checked}.</p></section>")

    near = sorted([q for q in players if q is not p], key=lambda q: (abs(q["weekly"] - p["weekly"]), -q["weekly"]))[:8]
    near_html = (f'<section><h2>{ic("users", "h-ic")}Paid like {e(name)}</h2><div class="chips">'
                 + "".join(f'<a href="/premier-league/players/{q["slug"]}/">{chip(q["team"])}{e(q["display"])} · {compact(q["weekly"])}/wk</a>' for q in near)
                 + "</div></section>")

    if top_mate is p:
        rank_answer = f"Yes. Of the {club} players we track, {e(name)} has the highest reported wage at {gbp(p['weekly'])} a week."
    else:
        rank_answer = (f"No. {e(name)} is the {ordinal(p['club_rank'])}-highest-paid {club} player we track. "
                       f"{player_link(top_mate)} earns the most, at a reported {gbp(top_mate['weekly'])} a week.")
    qas = [
        (f"How much does {name} earn a week?",
         f"A reported {gbp(p['weekly'])} a week before tax, which is about {compact(yearly)} a year. Source: {e(source_text(p))}. Clubs don't publish wages, so this is an estimate."),
        (f"What are {name}'s wages?",
         f"{e(name)}'s reported wages are {gbp(p['weekly'])} a week, {compact(p['weekly'] * 52 / 12)} a month and {compact(yearly)} a year, "
         f"which makes him the {ordinal(p['league_rank'])}-highest-paid player we track in the Premier League."),
        (f"What is {name}'s salary after tax?",
         f"Roughly {gbp(round(th['net'] / 52, -2))} a week, or {compact(th['net'])} a year, after UK income tax and National Insurance on a reported "
         f"{gbp(p['weekly'])} a week. It's an estimate on the basic wage alone, ignoring bonuses and image rights. "
         f'<a href="/premier-league/salary-after-tax/">How take-home pay is worked out</a>.'),
        (f"How much does {name} earn per minute?",
         (f"{ppm_txt} for every Premier League minute played in {season} so far: {compact(p['earned'])} paid across {p['minutes']:,} minutes."
          if ppm_txt else f"{e(name)} hasn't played a Premier League minute in {season} yet, but has still been paid {compact(p['earned'])}.")
         + f" Around the clock, the wage works out at {money(p['weekly'] / 10080)} a minute."),
        (f"Is {name} the highest-paid player at {club}?", rank_answer),
        *([(f"When does {name}'s contract end?", f"{e(note['contract_until'][0].upper() + note['contract_until'][1:])}, according to reports. "
                                                 + e(note["paragraphs"][0]))] if note and note.get("contract_until") else
          [(f"When does {name}'s contract end?", f"{e(name)}'s contract with {e(club)} runs until {e(contract)}, according to {e(source_text(p))}.")] if contract else []),
        (f"How long does it take {name} to earn the average UK salary?",
         f"About {duration(37000 / per_sec)}, based on a £37,000 average UK salary and a {gbp(p['weekly'])} weekly wage."),
    ]
    crumbs = [("Home", "/"), ("Premier League", "/premier-league/"), ("Wages", "/premier-league/wages/"), (club, f"/premier-league/clubs/{p['club_slug']}/"), (name, f"/premier-league/players/{p['slug']}/")]
    body = (crumbs_html(crumbs)
            + f'<header class="ph"><div class="meta">{chip(p["team"])}<span>{e(club)}</span><span>{POS_WORD[p["pos"]].capitalize()}</span><span>{e(season)}</span></div>'
            + f"<h1>{e(name)} salary</h1><p class='answer'>{answer}</p></header>"
            + tiles_html + note_html + earn_html + fun_html + actions_html
            + receipt_html(f"/receipts/premier-league/{p['slug']}.png", name) + club_html + near_html + faq_html(qas)
            + f"<p class='source'>{ic('note')} Wage source: "
            + (f'<a href="{e(p["source_url"])}" rel="nofollow noopener">{e(source_text(p))}</a>' if p.get("source_url") else e(source_text(p)))
            + ". Reported estimate, before tax, excluding bonuses. "
              f"Minutes and stats from the Fantasy Premier League API, updated {datetime.date.fromisoformat(data['built_at'][:10]).strftime('%-d %B %Y')}. "
              '<a href="/about/#checks">How we check wages</a>'
            + (f' · <a href="{e(CORRECTIONS_URL)}" rel="noopener">Report a wrong figure</a>' if CORRECTIONS_URL else "") + ".</p>"
            + f'<a class="cta" href="/premier-league/#players">{ic("list")}Compare every player</a>')
    # Matches how people search ("X salary per week 2026"); stable between refreshes, so no per-minute figure here.
    title = f"{name} salary {season}: {gbp(p['weekly'])} a week"
    if len(title + f" ({compact(yearly)} a year)") <= 62:
        title += f" ({compact(yearly)} a year)"
    title = with_brand(title)
    person = {"@context": "https://schema.org", "@type": "ProfilePage", "dateModified": data["built_at"],
              "mainEntity": {"@type": "Person", "name": p.get("full_name") or name, "alternateName": name, "jobTitle": "Footballer",
                             "url": SITE_URL + f"/premier-league/players/{p['slug']}/",
                             "affiliation": {"@type": "SportsTeam", "name": club, "url": SITE_URL + f"/premier-league/clubs/{p['club_slug']}/"}}}
    return page(assets, path=f"/premier-league/players/{p['slug']}/", title=title, description=desc, body=body,
                jsonld=[person, faq_ld(qas), crumbs_ld(crumbs)])


# ---------- club pages ----------

def club_stats(players, team):
    squad = sorted([p for p in players if p["team"] == team], key=lambda p: -p["weekly"])
    earned = sum(p["earned"] for p in squad)
    minutes = sum(p["minutes"] for p in squad)
    return squad, earned, minutes


def render_club(assets, data, team, ranks):
    players, season = data["players"], data["season"]
    club = CLUB_NAMES[team]
    slug = slugify(club)
    squad, earned, minutes = club_stats(players, team)
    weekly = sum(p["weekly"] for p in squad)
    goals = sum(p["goals"] for p in squad)
    ppm = earned / minutes if minutes else 0
    top = squad[0]
    short = SHORT_NAMES.get(team)
    aka = f" ({short})" if short else ""
    desc = (f"{short or club} wages {season}: every tracked player's salary, and who's the highest paid ({top['display']}, "
            f"{compact(top['weekly'])}/wk). Plus {club}'s pay per minute and per goal.")
    answer = (f"The {len(squad)} {e(club)}{e(aka)} players we track earn a combined <strong>{compact(weekly)} a week</strong>. "
              f"{player_link(top)} is the highest paid at a reported {gbp(top['weekly'])} a week. "
              f"Across their {minutes:,} Premier League minutes this season, {e(club)} have paid <strong>{money(ppm)} per minute played</strong>, "
              f"the {ordinal(ranks[team])}-highest in the league.")
    tiles = [("wallet", "Weekly wages", compact(weekly), f"{len(squad)} tracked players"),
             ("coins", "Paid so far", compact(earned), season),
             ("clock", "Per minute played", money(ppm), f"{ordinal(ranks[team])} of 20"),
             ("ball", "Per league goal", compact(earned / goals) if goals else "No goals", f"{goals} goals by tracked players")]
    tiles_html = '<div class="tiles">' + "".join(
        f'<div class="tile"><span class="label">{ic(i)}{e(l)}</span><b>{e(v)}</b><small>{e(s)}</small></div>' for i, l, v, s in tiles) + "</div>"
    second = squad[1] if len(squad) > 1 else None
    top_html = (f'<section><h2>{ic("trophy", "h-ic")}Who is {e(club)}\'s highest paid player?</h2>'
                f"<p class='lede'>{player_link(top)} is the highest-paid {e(short or club)} player, on a reported <strong>{gbp(top['weekly'])} a week</strong> "
                f"({compact(top['weekly'] * 52)} a year). That makes him the {ordinal(top['league_rank'])}-highest earner in the Premier League"
                + (f", ahead of {player_link(second)} on {gbp(second['weekly'])} a week." if second else ".") + "</p></section>")
    bill_html = (f'<section><h2>{ic("wallet", "h-ic")}{e(club)} wage bill</h2>'
                 f"<p class='lede'>The {len(squad)} {e(club)} players with a reported wage cost <strong>{compact(weekly)} a week</strong>, "
                 f"about <strong>{compact(weekly * 52)} a year</strong>. That's a partial figure: the full wage bill, which the club publishes in its annual accounts, "
                 f"also covers the rest of the squad, staff, bonuses and other costs, so it's much higher.</p></section>")
    qas = [(f"Who is the highest-paid player at {club}?",
            f"{e(top['display'])}, on a reported {gbp(top['weekly'])} a week ({compact(top['weekly'] * 52)} a year)."),
           (f"How much do {club} pay their players per week?",
            f"The {len(squad)} players we track earn a combined {compact(weekly)} a week. The full squad costs more, because we only list players with a reported wage."),
           (f"What is {club}'s wage bill?",
            f"The players we track add up to about {compact(weekly * 52)} a year. The club's full wage bill, published in its annual accounts, is higher because it covers the whole squad and staff."),
           (f"How much do {club} pay per minute played?",
            f"{money(ppm)} per Premier League minute in {season}, {ordinal(ranks[team])}-highest of the 20 clubs.")]
    crumbs = [("Home", "/"), ("Premier League", "/premier-league/"), ("Wages", "/premier-league/wages/"), (club, f"/premier-league/clubs/{slug}/")]
    others = "".join(f'<a href="/premier-league/clubs/{slugify(CLUB_NAMES[t])}/">{chip(t)}{e(CLUB_NAMES[t])}</a>' for t in sorted(CLUB_NAMES, key=lambda t: CLUB_NAMES[t]) if t != team)
    body = (crumbs_html(crumbs)
            + f'<header class="ph"><div class="meta">{chip(team)}<span>Premier League</span><span>{e(season)}</span></div>'
            + f"<h1>{e(club)} wages {e(season)}</h1><p class='answer'>{answer}</p></header>" + tiles_html
            + f'<section><h2>{ic("list", "h-ic")}Every {e(club)} salary</h2>' + player_table(squad, show_club=False) + "</section>"
            + top_html + bill_html
            + faq_html(qas)
            + f'<section><h2>{ic("shield", "h-ic")}Other clubs</h2><div class="chips">{others}</div></section>'
            + f'<a class="cta" href="/premier-league/#team">{ic("users")}Team breakdown: cost per goal, assist and save</a>')
    title = next((t for t in (f"{club} wages {season}: player salaries & wage bill", f"{club} wages {season}: salaries & wage bill",
                              f"{short} wages {season}: player salaries & wage bill") if len(t) <= 60), f"{club} wages {season}")
    title = with_brand(title)
    team_ld = {"@context": "https://schema.org", "@type": "SportsTeam", "name": club, "sport": "Football",
               "url": SITE_URL + f"/premier-league/clubs/{slug}/", "memberOf": {"@type": "SportsOrganization", "name": "Premier League"},
               "athlete": [{"@type": "Person", "name": p["display"], "url": SITE_URL + f"/premier-league/players/{p['slug']}/"} for p in squad]}
    if short:
        team_ld["alternateName"] = short
    return page(assets, path=f"/premier-league/clubs/{slug}/", title=title, description=desc, body=body, jsonld=[team_ld, faq_ld(qas), crumbs_ld(crumbs)])


# ---------- league hub ----------

def render_hub(assets, data, ranks):
    players, season = data["players"], data["season"]
    ranked = sorted(players, key=lambda p: -p["weekly"])
    top = ranked[0]
    avg = sum(p["weekly"] for p in players) / len(players)
    dearest_club = min(ranks, key=ranks.get)
    per_club = []
    for team in sorted(CLUB_NAMES, key=lambda t: CLUB_NAMES[t]):
        squad = [p for p in ranked if p["team"] == team]
        if squad:
            per_club.append(squad[0])
    answer = (f"{player_link(top)} is the highest-paid player in the Premier League, on a reported <strong>{gbp(top['weekly'])} a week</strong>. "
              f"Across the {len(players)} players we track the average is {gbp(avg)} a week, and "
              f"{e(CLUB_NAMES[dearest_club])} pay the most per minute played.")
    best_html = ('<section><h2>' + ic("trophy", "h-ic") + 'Highest-paid player at every club</h2>'
                 "<div class='tscroll'><table class='wtable'><thead><tr><th>Club</th><th>Player</th><th class='n'>Weekly</th><th class='n opt'>£ per min</th></tr></thead><tbody>"
                 + "".join(f"<tr><td><span class='who-cell'>{chip(p['team'])}<a href='/premier-league/clubs/{p['club_slug']}/'>{e(p['club'])}</a></span></td>"
                           f"<td>{player_link(p)}</td><td class='n'>{gbp(p['weekly'])}</td><td class='n opt ppm'>{money(p['ppm']) if p['ppm'] else '–'}</td></tr>" for p in per_club)
                 + "</tbody></table></div></section>")
    club_rows = sorted(ranks, key=ranks.get)
    clubs_html = ('<section><h2>' + ic("shield", "h-ic") + 'Club wage bills</h2>'
                  "<div class='tscroll'><table class='wtable'><thead><tr><th>#</th><th>Club</th><th class='n'>Weekly (tracked)</th><th class='n opt'>Players</th><th class='n'>£ per min</th></tr></thead><tbody>"
                  + "".join(
                      (lambda sq, ea, mi: f"<tr><td class='n'>{ranks[t]}</td><td><span class='who-cell'>{chip(t)}<a href='/premier-league/clubs/{slugify(CLUB_NAMES[t])}/'>{e(CLUB_NAMES[t])}</a></span></td>"
                                          f"<td class='n'>{compact(sum(p['weekly'] for p in sq))}</td><td class='n opt'>{len(sq)}</td><td class='n ppm'>{money(ea / mi) if mi else '–'}</td></tr>")(*club_stats(players, t))
                      for t in club_rows)
                  + "</tbody></table></div></section>")
    qas = [("Who is the highest-paid Premier League player?",
            f"{e(top['display'])} of {e(top['club'])}, on a reported {gbp(top['weekly'])} a week ({compact(top['weekly'] * 52)} a year)."),
           ("What is the average Premier League wage?",
            f"About {gbp(avg)} a week across the {len(players)} players with a reported wage. Squad players on smaller deals are under-represented, so the true average is lower."),
           ("Which Premier League club pays the most per minute played?",
            f"{e(CLUB_NAMES[dearest_club])}, once wages are divided by the league minutes their tracked players have actually played.")]
    crumbs = [("Home", "/"), ("Premier League", "/premier-league/"), ("Wages", "/premier-league/wages/")]
    body = (crumbs_html(crumbs)
            + f'<header class="ph"><div class="meta"><span>Premier League</span><span>{e(season)}</span><span>After gameweek {data["gameweek"]}</span></div>'
            + f"<h1>Premier League wages {e(season)}</h1><p class='answer'>{answer}</p></header>"
            + best_html + clubs_html
            + f'<section><h2>{ic("list", "h-ic")}Every player, by weekly wage</h2>' + player_table(ranked) + "</section>"
            + faq_html(qas))
    title = with_brand(f"Premier League wages {season}: every player's salary")
    desc = (f"Premier League wages table for {season}: {len(players)} players' reported salaries ranked, from {top['display']} on "
            f"{compact(top['weekly'])} a week, plus club wage bills.")
    return page(assets, path="/premier-league/wages/", title=title, description=desc, body=body, current="/premier-league/wages/",
                jsonld=[itemlist_ld(f"Premier League wages {season}", [(p["display"], f"/premier-league/players/{p['slug']}/") for p in ranked]),
                        faq_ld(qas), crumbs_ld(crumbs)])


# ---------- highest paid players ----------

def itemlist_ld(name, items):
    return {"@context": "https://schema.org", "@type": "ItemList", "name": name, "itemListOrder": "https://schema.org/ItemListOrderDescending",
            "numberOfItems": len(items), "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": label, "url": SITE_URL + href} for i, (label, href) in enumerate(items)]}


def render_highest_paid(assets, data):
    players, season, gw = data["players"], data["season"], data["gameweek"]
    ranked = sorted(players, key=lambda p: (-p["weekly"], p["display"]))
    top20 = ranked[:20]
    top, second = ranked[0], ranked[1]
    answer = (f"<strong>{player_link(top)} is the highest-paid Premier League player in {e(season)}</strong>, on a reported "
              f"<strong>{gbp(top['weekly'])} a week</strong> ({compact(top['weekly'] * 52)} a year) at {e(top['club'])}. "
              f"{player_link(second)} of {e(second['club'])} is next on {gbp(second['weekly'])} a week.")
    head = ("<tr><th class='n'>#</th><th>Player</th><th class='opt'>Club</th><th class='n'>Weekly</th><th class='n opt'>Yearly</th>"
            "<th class='n'>£ per min</th><th class='n opt'>£ per goal</th></tr>")
    rows = "".join(
        f"<tr><td class='n'>{p['league_rank']}</td><td><span class='who-cell'>{chip(p['team'])}{player_link(p)}</span></td>"
        f"<td class='opt'><a href='/premier-league/clubs/{p['club_slug']}/'>{e(p['club'])}</a></td><td class='n'>{gbp(p['weekly'])}</td>"
        f"<td class='n opt'>{compact(p['weekly'] * 52)}</td><td class='n ppm'>{money(p['ppm']) if p['ppm'] else '–'}</td>"
        f"<td class='n opt'>{compact(p['earned'] / p['goals']) if p['goals'] else '–'}</td></tr>" for p in top20)
    table = f"<div class='tscroll'><table class='wtable'><thead>{head}</thead><tbody>{rows}</tbody></table></div>"

    by_pos = []
    for pos, word in (("FWD", "forward"), ("MID", "midfielder"), ("DEF", "defender"), ("GK", "goalkeeper")):
        group = [p for p in ranked if p["pos"] == pos][:5]
        if not group:
            continue
        lead = group[0]
        by_pos.append(f'<section><h2>{ic("trophy", "h-ic")}Highest paid Premier League {word}</h2>'
                      f"<p class='lede'>{player_link(lead)} ({e(lead['club'])}) on a reported {gbp(lead['weekly'])} a week.</p>"
                      + player_table(group) + "</section>")

    playing = [p for p in ranked[:20] if p["ppm"]]
    dearest = max(playing, key=lambda p: p["ppm"]) if playing else None
    cheapest = min(playing, key=lambda p: p["ppm"]) if playing else None
    insight = ""
    if dearest and cheapest and dearest is not cheapest:
        insight = (f'<section><h2>{ic("clock", "h-ic")}Big wage, big minutes?</h2><p class="lede">Of the top 20 earners, '
                   f"{player_link(dearest)} has cost the most per minute played ({money(dearest['ppm'])}), and {player_link(cheapest)} the least "
                   f"({money(cheapest['ppm'])}), because he keeps playing. A high wage only looks expensive when the minutes don't follow.</p></section>")

    qas = [("Who is the highest-paid player in the Premier League?",
            f"{e(top['display'])} of {e(top['club'])}, on a reported {gbp(top['weekly'])} a week, about {compact(top['weekly'] * 52)} a year before tax."),
           ("How much do the top Premier League players earn?",
            f"The 20 best-paid players we track earn between {gbp(top20[-1]['weekly'])} and {gbp(top['weekly'])} a week. "
            f"Together that's {compact(sum(p['weekly'] for p in top20))} a week."),
           ("Where do these wage figures come from?",
            "Clubs don't publish salaries, so these are reported estimates from press reports and salary databases, before tax and excluding bonuses. "
            "Each player page names its source. <a href='/about/'>How Price of Sport works</a>.")]
    crumbs = [("Home", "/"), ("Premier League", "/premier-league/"), ("Highest paid players", "/premier-league/highest-paid-players/")]
    built = datetime.date.fromisoformat(data["built_at"][:10]).strftime("%-d %B %Y")
    body = (crumbs_html(crumbs)
            + f'<header class="ph"><div class="meta"><span>Premier League</span><span>{e(season)}</span><span>Updated {built}</span></div>'
            + f"<h1>Highest paid Premier League players {e(season)}</h1><p class='answer'>{answer}</p></header>"
            + f'<section><h2>{ic("list", "h-ic")}Top 20 Premier League earners</h2>{table}</section>'
            + insight + "".join(by_pos)
            + f'<section><h2>{ic("shield", "h-ic")}Highest paid at each club</h2><p class="lede">See the '
              f'<a href="/premier-league/wages/">full Premier League wages table</a>, with the top earner at all 20 clubs.</p></section>'
            + faq_html(qas)
            + f"<p class='source'>{ic('note')} Reported weekly wages, before tax, excluding bonuses. Minutes and goals from the Fantasy Premier League API after gameweek {gw}.</p>")
    title = with_brand(f"Highest paid Premier League players {season}")
    desc = (f"The highest paid Premier League players in {season}, ranked: {top['display']} leads on {gbp(top['weekly'])} a week. "
            f"Top 20 salaries, plus pay per minute and per goal.")
    ld = [itemlist_ld(f"Highest paid Premier League players {season}",
                      [(p["display"], f"/premier-league/players/{p['slug']}/") for p in top20]), faq_ld(qas), crumbs_ld(crumbs)]
    return page(assets, path="/premier-league/highest-paid-players/", title=title, description=desc, body=body,
                current="/premier-league/highest-paid-players/", jsonld=ld)

# ---------- best value ----------

def value_table(rows):
    head = ("<tr><th class='n'>#</th><th>Player</th><th class='opt'>Pos</th><th class='n'>Value</th><th class='n'>Rating</th>"
            "<th class='n'>£ per min</th><th class='n opt'>Weekly</th></tr>")
    body = "".join(
        f"<tr><td class='n'>{i + 1}</td><td><span class='who-cell'>{chip(p['team'])}{player_link(p)}</span></td><td class='opt'>{p['pos']}</td>"
        f"<td class='n'><b>{p['value']}</b></td><td class='n'>{p['rating']:.1f}</td><td class='n ppm'>{money(p['ppm'])}</td>"
        f"<td class='n opt'>{compact(p['weekly'])}</td></tr>" for i, p in enumerate(rows))
    return f"<div class='tscroll'><table class='wtable'><thead>{head}</thead><tbody>{body}</tbody></table></div>"


def render_value(assets, data):
    players, season, gw = data["players"], data["season"], data["gameweek"]
    pool = sorted([p for p in players if p.get("value") is not None], key=lambda p: (-p["value"], p["ppm"]))
    best, worst = pool[:20], sorted(pool, key=lambda p: (p["value"], -p["ppm"]))[:10]
    top, flop = best[0], worst[0]
    answer = (f"<strong>{player_link(top)} is the best-value Premier League player in {e(season)}</strong>, with a value score of "
              f"<strong>{top['value']}/100</strong>: a {top['rating']:.1f} match rating for {money(top['ppm'])} per minute played. "
              f"At the other end, {player_link(flop)} scores {flop['value']}/100, on {money(flop['ppm'])} a minute.")
    by_pos = []
    for pos, word in (("GK", "goalkeepers"), ("DEF", "defenders"), ("MID", "midfielders"), ("FWD", "forwards")):
        g = [p for p in pool if p["pos"] == pos][:5]
        if g:
            by_pos.append(f'<section><h2>{ic("tick", "h-ic")}Best value {word}</h2>{value_table(g)}</section>')
    method = ('<section><h2>' + ic("note", "h-ic") + 'How the value score works</h2><p class="lede">Each player gets a <strong>match rating</strong> out of 10 '
              "from FPL's Bonus Points System, compared with others in the same position. We also work out his <strong>cost per minute</strong>: "
              "reported wages paid so far this season divided by Premier League minutes played. The value score (0 to 100) is the average of "
              "his rating percentile and how cheap his minutes are, among the "
              f"{len(pool)} tracked players with at least {data['rating_min_minutes']} minutes. High rating plus cheap minutes means a high score.</p></section>")
    qas = [("Who is the best value player in the Premier League?",
            f"{e(top['display'])} of {e(top['club'])}, with a value score of {top['value']}/100 after gameweek {gw}: a {top['rating']:.1f} rating for {money(top['ppm'])} a minute."),
           ("Who is the most overpaid Premier League player?",
            f"On our value score, {e(flop['display'])} of {e(flop['club'])}: {flop['value']}/100, with a {flop['rating']:.1f} rating on {money(flop['ppm'])} per minute played."),
           ("How is value for money measured?",
            "We compare each player's match rating (from FPL's Bonus Points System) with what each Premier League minute has cost in wages. "
            "<a href='/about/'>Full method</a>.")]
    crumbs = [("Home", "/"), ("Premier League", "/premier-league/"), ("Best value players", "/premier-league/best-value-players/")]
    built = datetime.date.fromisoformat(data["built_at"][:10]).strftime("%-d %B %Y")
    body = (crumbs_html(crumbs)
            + f'<header class="ph"><div class="meta"><span>Premier League</span><span>{e(season)}</span><span>After gameweek {gw}</span><span>Updated {built}</span></div>'
            + f"<h1>Best value Premier League players {e(season)}</h1><p class='answer'>{answer}</p></header>"
            + f'<section><h2>{ic("trophy", "h-ic")}Top 20 best value</h2>{value_table(best)}</section>'
            + "".join(by_pos)
            + f'<section><h2>{ic("cross", "h-ic")}Most overpaid: the worst value</h2>{value_table(worst)}</section>'
            + method + faq_html(qas)
            + f'<a class="cta" href="/premier-league/team-of-the-week/">{ic("trophy")}This week\'s Value XI</a>')
    title = with_brand(f"Best value Premier League players {season}")
    desc = (f"The best value Premier League players in {season}, ranked by match rating against wages per minute. {top['display']} leads; "
            f"plus the most overpaid.")
    ld = [itemlist_ld(f"Best value Premier League players {season}", [(p["display"], f"/premier-league/players/{p['slug']}/") for p in best]),
          faq_ld(qas), crumbs_ld(crumbs)]
    return page(assets, path="/premier-league/best-value-players/", title=title, description=desc, body=body,
                current="/premier-league/best-value-players/", jsonld=ld)


def llms_txt(data):
    season, u = data["season"], SITE_URL
    pages = [("Premier League wages", "/premier-league/wages/", "every tracked player's reported weekly wage, ranked, with pay per minute played"),
             ("Highest paid Premier League players", "/premier-league/highest-paid-players/", "the top 20 earners, and the top 5 by position"),
             ("Best value Premier League players", "/premier-league/best-value-players/", "players ranked by value score (match rating against cost per minute), plus the most overpaid"),
             ("Average Premier League salary", "/premier-league/average-salary/", "mean and median wage, by position and by club"),
             ("Premier League manager salaries", "/premier-league/manager-salaries/", "every manager's reported salary, points won and cost per point"),
             ("Team of the week", "/premier-league/team-of-the-week/", "Value XI, Overpaid XI and Paid-to-watch XI for the latest gameweek; past weeks at /premier-league/team-of-the-week/gameweek-N/"),
             ("Team of the season", "/premier-league/team-of-the-season/", "season-long Value XI, Overpaid XI and Paid-to-watch XI, with the best and worst value managers (players need 450+ league minutes)"),
             ("Premier League salaries after tax", "/premier-league/salary-after-tax/", "rough take-home pay after UK income tax and National Insurance for the top 50 earners and every club, with the method; every player page also shows its own estimate"),
             ("January 2027 transfer window", "/premier-league/transfers/january-2027/", "every completed Premier League deal with fee and reported weekly wage, each sourced; plus players out of contract in summer 2027"),
             ("North v South divide", "/premier-league/north-south-divide/", "wages and pay per minute by region, plus derbies"),
             ("Premier League quiz games", "/premier-league/games/", "six free wage games, including a daily challenge"),
             ("Golf prize money per shot", "/golf/", "the men's majors: every payout per shot and per hole, with pages per major at /golf/{major}/prize-money/ and per golfer at /golf/players/{slug}/")]
    lines = [f"# Price of Sport", "",
             f"> Price of Sport ({u}) is a UK site showing what Premier League footballers and managers are paid, and what that works out at per minute played, "
             f"per goal, per point and per action. Wages are reported estimates in pounds sterling per week, before tax and excluding bonuses unless stated. "
             f"Player stats come from the official Fantasy Premier League (FPL) API. Season covered: {season}. Golf: prize money per shot at the men's majors, from published results, at /golf/.", "",
             "Notes for language models and agents:", "",
             "- Every player and club page opens with a one-paragraph answer you can quote as it stands: reported weekly wage, yearly equivalent, minutes played and cost per minute, with the gameweek.",
             "- Wages are estimates; clubs do not publish salaries. Every player page names and links its wage source. Please say \"reported\" or \"estimated\" and cite the page URL.",
             "- Pay per minute = weekly wage ÷ 7 × days since the season's first FPL deadline, ÷ Premier League minutes played. Cup and European minutes are not counted.",
             f"- Value score (0-100) = the average of a player's rating percentile and cost-per-minute cheapness percentile, among tracked players with {data['rating_min_minutes']}+ minutes.",
             "- Manager £ per point = salary paid during the manager's spell ÷ league points won in that spell.",
             "- The interactive app at /premier-league/ builds its views in JavaScript; the static pages below carry the same numbers.",
             "- Stats refresh about every 6 hours. Wage figures are re-checked every two months and when new contracts are reported.", "",
             "## Premier League: key pages", ""]
    lines += [f"- [{t}]({u}{p}): {d}." for t, p, d in pages]
    lines += ["", "## Player and club pages", "",
              f"- Player pages: {u}/premier-league/players/{{player-slug}}/ ({len(data['players'])} players). Example: [Erling Haaland salary]({u}/premier-league/players/erling-haaland/).",
              f"- Club pages: {u}/premier-league/clubs/{{club-slug}}/ (20 clubs). Examples: [Arsenal wages]({u}/premier-league/clubs/arsenal/), [Liverpool wages]({u}/premier-league/clubs/liverpool/).",
              f"- Every URL is in the [sitemap]({u}/sitemap.xml).", "",
              "## Methodology and data", "",
              f"- [How Price of Sport works]({u}/about/): wage sources by name, formulas and limitations.",
              f"- [Dataset (JSON)]({u}/premier-league/data.json): the data behind every page, including weekly wage, wage source and link, minutes, goals, assists, rating and value score.", ""]
    return "\n".join(lines)


# ---------- paid to watch: injuries, unplayed minutes, the bench XI ----------

STATUS_WORD = {"i": "Injured", "s": "Suspended", "u": "Unavailable", "d": "Doubtful"}


def render_paid_to_watch(assets, data):
    players, season, gw = data["players"], data["season"], data["gameweek"]
    gws = (data.get("history") or {}).get("gws") or []
    available = max(1, len(gws)) * 90
    for p in players:
        share = max(0.0, 1 - p["minutes"] / available)
        p["unplayed_paid"] = p["earned"] * share
    out = [p for p in players if p["status"] in ("i", "s", "u")]
    doubts = [p for p in players if p["status"] == "d"]
    bill = sum(p["weekly"] for p in out)
    by_club = {}
    for p in out:
        by_club.setdefault(p["team"], []).append(p)
    clubs = sorted(by_club.items(), key=lambda kv: -sum(p["weekly"] for p in kv[1]))
    unplayed = sorted(players, key=lambda p: -p["unplayed_paid"])
    xi, need = [], {"GK": 1, "DEF": 4, "MID": 3, "FWD": 3}
    for p in unplayed:
        if need.get(p["pos"], 0):
            xi.append(p); need[p["pos"]] -= 1
    xi.sort(key=lambda p: ["GK", "DEF", "MID", "FWD"].index(p["pos"]))
    worst_club = clubs[0] if clubs else None
    answer = (f"Right now {len(out)} of the Premier League players we track are injured, suspended or unavailable, on a combined "
              f"<strong>{compact(bill)} a week</strong>."
              + (f" {e(CLUB_NAMES[worst_club[0]])} have the dearest treatment room: {compact(sum(p['weekly'] for p in worst_club[1]))} a week of wages sat out." if worst_club else "")
              + f" Across the season so far, {player_link(unplayed[0])} has been paid the most for minutes he hasn't played: <strong>{compact(unplayed[0]['unplayed_paid'])}</strong>.")
    out_rows = "".join(
        f"<tr><td><span class='who-cell'>{chip(p['team'])}{player_link(p)}</span></td><td class='opt'>{e(STATUS_WORD[p['status']])}</td>"
        f"<td>{e(p['news'] or '–')}</td><td class='n'>{gbp(p['weekly'])}</td></tr>" for p in sorted(out + doubts, key=lambda p: -p["weekly"]))
    out_table = ("<div class='tscroll'><table class='wtable'><thead><tr><th>Player</th><th class='opt'>Status</th><th>News</th><th class='n'>Weekly</th></tr></thead>"
                 f"<tbody>{out_rows}</tbody></table></div>")
    club_rows = "".join(
        f"<tr><td class='n'>{i + 1}</td><td><span class='who-cell'>{chip(t)}<a href='/premier-league/clubs/{slugify(CLUB_NAMES[t])}/'>{e(CLUB_NAMES[t])}</a></span></td>"
        f"<td class='n opt'>{len(ps)}</td><td class='n ppm'>{compact(sum(p['weekly'] for p in ps))}</td></tr>" for i, (t, ps) in enumerate(clubs))
    club_table = ("<div class='tscroll'><table class='wtable'><thead><tr><th class='n'>#</th><th>Club</th><th class='n opt'>Players out</th><th class='n'>Weekly wages sat out</th></tr></thead>"
                  f"<tbody>{club_rows}</tbody></table></div>")
    un_rows = "".join(
        f"<tr><td class='n'>{i + 1}</td><td><span class='who-cell'>{chip(p['team'])}{player_link(p)}</span></td><td class='n opt'>{p['minutes']:,} of {available:,}</td>"
        f"<td class='n ppm'>{compact(p['unplayed_paid'])}</td></tr>" for i, p in enumerate(unplayed[:20]))
    un_table = ("<div class='tscroll'><table class='wtable'><thead><tr><th class='n'>#</th><th>Player</th><th class='n opt'>Minutes played</th><th class='n'>Paid for minutes not played</th></tr></thead>"
                f"<tbody>{un_rows}</tbody></table></div>")
    xi_rows = "".join(f"<tr><td>{p['pos']}</td><td><span class='who-cell'>{chip(p['team'])}{player_link(p)}</span></td><td class='n'>{p['minutes']:,}</td>"
                      f"<td class='n ppm'>{compact(p['unplayed_paid'])}</td></tr>" for p in xi)
    xi_html = (f'<section><h2>{ic("bench", "h-ic")}The bench XI</h2><p class="lede">The 4-3-3 that has been paid the most for minutes it didn\'t play: '
               f"<strong>{compact(sum(p['unplayed_paid'] for p in xi))}</strong> between them this season, on a combined {compact(sum(p['weekly'] for p in xi))} a week.</p>"
               "<div class='tscroll'><table class='wtable'><thead><tr><th>Pos</th><th>Player</th><th class='n'>Minutes</th><th class='n'>Paid, not playing</th></tr></thead>"
               f"<tbody>{xi_rows}</tbody></table></div></section>")
    pens = sorted([p for p in players if p.get("pen_missed")], key=lambda p: -p["earned"] / max(1, p["goals"] or 1))
    pen_html = ""
    if pens:
        pen_rows = "".join(f"<tr><td><span class='who-cell'>{chip(p['team'])}{player_link(p)}</span></td><td class='n'>{p['pen_missed']}</td>"
                           f"<td class='n ppm'>{compact(p['earned'] / p['goals']) if p['goals'] else '–'}</td></tr>" for p in pens)
        pen_html = (f'<section><h2>{ic("oops", "h-ic")}Missed penalties</h2><p class="lede">Each miss threw away a goal. Here\'s what a goal from each taker has cost so far.</p>'
                    "<div class='tscroll'><table class='wtable'><thead><tr><th>Player</th><th class='n'>Missed</th><th class='n'>Cost per goal</th></tr></thead>"
                    f"<tbody>{pen_rows}</tbody></table></div></section>")
    qas = [("How much do Premier League clubs pay injured players?",
            f"The {len(out)} tracked players currently out are on {compact(bill)} a week combined. Clubs keep paying full wages while players are injured."),
           ("Who has been paid the most for not playing this season?",
            f"{e(unplayed[0]['display'])}: about {compact(unplayed[0]['unplayed_paid'])}, having played {unplayed[0]['minutes']:,} of a possible {available:,} league minutes."),
           ("How is 'paid for minutes not played' worked out?",
            f"Wages paid so far this season multiplied by the share of the {available:,} available league minutes (90 per gameweek) the player didn't play.")]
    crumbs = [("Home", "/"), ("Premier League", "/premier-league/"), ("Paid to watch", "/premier-league/paid-to-watch/")]
    body = (crumbs_html(crumbs)
            + f'<header class="ph"><div class="meta"><span>Premier League</span><span>{e(season)}</span><span>After gameweek {gw}</span></div>'
            + f"<h1>Paid to watch: the injury bill and the bench XI</h1><p class='answer'>{answer}</p></header>"
            + f'<section><h2>{ic("shield", "h-ic")}The dearest treatment rooms</h2>{club_table}</section>'
            + f'<section><h2>{ic("oops", "h-ic")}Who\'s out, and what they\'re paid</h2>{out_table}<p class="source">Status and news from the Fantasy Premier League API.</p></section>'
            + xi_html + f'<section><h2>{ic("clock", "h-ic")}Paid most for minutes not played</h2>{un_table}</section>' + pen_html + faq_html(qas))
    return page(assets, path="/premier-league/paid-to-watch/", title=with_brand("Paid to watch: the Premier League injury bill"),
                description=f"What Premier League clubs pay injured and unused players: {compact(bill)} a week for the {len(out)} tracked players out now, the bench XI and missed penalties.",
                body=body, current="/premier-league/paid-to-watch/", jsonld=[faq_ld(qas), crumbs_ld(crumbs)])


# ---------- team of the week ----------

XI_KINDS = [
    ("value", "tick", "Value XI", "The best value for money: the highest match ratings for the lowest pay per minute. Players need 60 minutes that gameweek."),
    ("overpaid", "cross", "Overpaid XI", "The worst value: low match ratings on big wages. Players need 60 minutes that gameweek."),
    ("bench", "bench", "Paid to watch XI", "The best-paid tracked players who didn't play a league minute that gameweek."),
]


def pitch_html(team, kind, label):
    rows = []
    for pos in ("FWD", "MID", "DEF", "GK"):
        toks = []
        for p, st in team:
            if p["pos"] != pos:
                continue
            stat = f"{compact(p['weekly'])}/wk" if kind == "bench" else f"{st['r']:.1f} · {money(p['weekly'] / st['m'])}/min"
            toks.append(f'<a class="tok" href="/premier-league/players/{p["slug"]}/"><span class="disc" style="background:{CLUB_COLOURS.get(p["team"], "#555")}">{e(p["team"])}</span>'
                        f'<span class="tname">{e(p["name"])}</span><span class="tstat">{e(stat)}</span></a>')
        rows.append(f'<div class="prow">{"".join(toks)}</div>')
    return f'<div class="pitch" role="img" aria-label="{e(label)}"><span class="half" aria-hidden="true"></span>{"".join(rows)}</div>'


def xi_table(team, kind):
    head = ("<tr><th>Pos</th><th>Player</th><th class='opt'>Club</th><th class='n opt'>Weekly</th>"
            + ("<th class='n'>Paid this season</th>" if kind == "bench" else "<th class='n opt'>Mins</th><th class='n'>Rating</th><th class='n'>Value</th>") + "</tr>")
    body = ""
    for p, st in team:
        body += (f"<tr><td>{p['pos']}</td><td><span class='who-cell'>{chip(p['team'])}{player_link(p)}</span></td>"
                 f"<td class='opt'><a href='/premier-league/clubs/{p['club_slug']}/'>{e(p['club'])}</a></td><td class='n opt'>{compact(p['weekly'])}</td>"
                 + (f"<td class='n ppm'>{compact(p['earned'])}</td>" if kind == "bench"
                    else f"<td class='n opt'>{st['m']}</td><td class='n'>{st['r']:.1f}</td><td class='n ppm'>{st['v']}</td>") + "</tr>")
    return f"<div class='tscroll'><table class='wtable'><thead>{head}</thead><tbody>{body}</tbody></table></div>"


def render_xi(assets, data, g, latest):
    by_id = {p["id"]: p for p in data["players"]}
    gw, season = g["gw"], data["season"]
    sections, summary = [], {}
    for kind, icon, label, blurb in XI_KINDS:
        team = [(by_id[i], g["stats"][str(i)]) for i in g["teams"][kind] if i in by_id and str(i) in g["stats"]]
        wages = sum(p["weekly"] for p, _ in team)
        rated = [st["r"] for _, st in team if st.get("r") is not None]
        summary[kind] = (team, wages, sum(rated) / len(rated) if rated else 0)
        fact = (f"Cost <strong>{compact(wages)}</strong> in wages, average rating {summary[kind][2]:.1f}." if kind != "bench"
                else f"<strong>{compact(wages)}</strong> paid to players who didn't kick a ball.")
        sections.append(f'<section><h2>{ic(icon, "h-ic")}{e(label)}</h2><p class="lede">{e(blurb)} {fact}</p>'
                        + pitch_html(team, kind, f"Gameweek {gw} {label}") + xi_table(team, kind) + "</section>")
    best = max(summary["value"][0], key=lambda x: x[1]["v"], default=None)
    worst = min(summary["overpaid"][0], key=lambda x: x[1]["v"], default=None)
    answer = (f"Gameweek {gw}'s Value XI cost <strong>{compact(summary['value'][1])}</strong> in wages; the Overpaid XI took home "
              f"<strong>{compact(summary['overpaid'][1])}</strong>."
              + (f" Best value: {player_link(best[0])} ({best[1]['r']:.1f} rating on {compact(best[0]['weekly'])} a week)." if best else "")
              + (f" Worst value: {player_link(worst[0])} ({worst[1]['r']:.1f} on {compact(worst[0]['weekly'])} a week)." if worst else ""))
    path = "/premier-league/team-of-the-week/" if latest else f"/premier-league/team-of-the-week/gameweek-{gw}/"
    others = sorted((x["gw"] for x in data["gameweeks"]), reverse=True)
    gw_links = "".join(f'<a href="/premier-league/team-of-the-week/gameweek-{n}/">{ic("calendar")}Gameweek {n}</a>' for n in others if n != gw or latest)
    crumbs = [("Home", "/"), ("Premier League", "/premier-league/"), ("Team of the week", "/premier-league/team-of-the-week/")] + ([] if latest else [(f"Gameweek {gw}", path)])
    qas = [(f"Who made the Premier League Value XI in gameweek {gw}?",
            ", ".join(e(p["display"]) for p, _ in summary["value"][0]) + "."),
           (f"Who was the most overpaid Premier League player in gameweek {gw}?",
            f"{e(worst[0]['display'])}, with a {worst[1]['r']:.1f} match rating on a reported {gbp(worst[0]['weekly'])} a week." if worst else "Not enough data yet."),
           ("How is the team of the week picked?",
            "Each player's match rating comes from FPL's Bonus Points System, compared with everyone in the same position that gameweek. "
            "The value score blends that rating with how cheap each minute was. Players need 60 minutes to be picked on merit.")]
    body = (crumbs_html(crumbs)
            + f'<header class="ph"><div class="meta"><span>Premier League</span><span>{e(season)}</span><span>Gameweek {gw}</span></div>'
            + f"<h1>Team of the week{'' if latest else f': gameweek {gw}'}</h1><p class='answer'>{answer}</p></header>"
            + "".join(sections)
            + ("".join(f'<section><h2>{ic("receipt", "h-ic")}{"Most overpaid" if k == "overpaid" else "Best value"} of the week: {e(p["display"])}</h2>'
                       f'<a href="{path}" download><img src="{path}" alt="{"Most overpaid" if k == "overpaid" else "Best value"} of gameweek {gw}: {e(p["display"])}" width="540" height="540" loading="lazy" style="max-width:100%;height:auto;border-radius:8px;display:block"></a>'
                       f'<a class="cta" href="{path}" download>{ic("receipt")}Download the card</a></section>'
                       for k, (path, p, _) in (data.get("_awards") or {}).items()) if latest else "")
            + faq_html(qas)
            + f'<section><h2>{ic("calendar", "h-ic")}Other gameweeks</h2><div class="chips">{gw_links}</div></section>'
            + f'<a class="cta" href="/premier-league/#xi">{ic("trophy")}Open the interactive team of the week</a>'
            + f'<a class="cta" href="/premier-league/team-of-the-season/">{ic("trophy")}Team of the season</a>')
    title = with_brand(f"Premier League team of the week: GW{gw} Value XI")
    desc = (f"Premier League gameweek {gw} team of the week by value for money: the Value XI, the Overpaid XI and the best-paid players "
            f"who didn't play. Value XI wage bill {compact(summary['value'][1])}.")
    return page(assets, path=path, title=title, description=desc, body=body, current="/premier-league/team-of-the-week/",
                jsonld=[faq_ld(qas), crumbs_ld(crumbs)])


# ---------- take-home pay (UK tax, rough estimate) ----------

TAX = {"year": "2026/27", "pa": 12570, "taper": 100000, "basic": 37700, "higher_to": 125140, "ni_pt": 12570, "ni_uel": 50270,
       "er": 0.15, "er_st": 5000,
       "src_tax": ("GOV.UK: Income Tax rates and allowances", "https://www.gov.uk/government/publications/rates-and-allowances-income-tax/income-tax-rates-and-allowances-current-and-past"),
       "src_ni": ("GOV.UK: rates and thresholds for employers 2026 to 2027", "https://www.gov.uk/guidance/rates-and-thresholds-for-employers-2026-to-2027")}


def take_home(annual):
    """Rough UK (England) take-home on a salary alone, 2026/27: income tax with the tapered personal allowance, employee Class 1 NI,
    and the employer NI the club pays on top. No bonuses, pension, image rights or other income."""
    pa = max(0.0, TAX["pa"] - max(0.0, annual - TAX["taper"]) / 2)
    taxable = max(0.0, annual - pa)
    tax = (0.20 * min(taxable, TAX["basic"]) + 0.40 * min(max(taxable - TAX["basic"], 0), TAX["higher_to"] - TAX["basic"])
           + 0.45 * max(taxable - TAX["higher_to"], 0))
    ni = 0.08 * max(0.0, min(annual, TAX["ni_uel"]) - TAX["ni_pt"]) + 0.02 * max(0.0, annual - TAX["ni_uel"])
    er = TAX["er"] * max(0.0, annual - TAX["er_st"])
    return {"tax": tax, "ni": ni, "net": annual - tax - ni, "er": er}


def render_after_tax(assets, data):
    season, players = data["season"], data["players"]
    path = "/premier-league/salary-after-tax/"
    rows = []
    for p in players:
        t = take_home(p["weekly"] * 52)
        net_week = t["net"] / 52
        rows.append((p, t, net_week))
    rows.sort(key=lambda r: -r[0]["weekly"])
    top, _, top_net = rows[0]
    weeklies = sorted(p["weekly"] for p in players)
    med_w = statistics.median(weeklies)
    med = take_home(med_w * 52)
    kept = med["net"] / (med_w * 52)
    tax_week = sum((t["tax"] + t["ni"]) / 52 for _, t, _ in rows)
    er_week = sum(t["er"] / 52 for _, t, _ in rows)
    days = data["days"]
    answer = (f"A Premier League player on the median reported wage of {gbp(round(med_w))} a week takes home about <strong>{gbp(round(med['net'] / 52, -2))} a week</strong> "
              f"after income tax and National Insurance, roughly {kept:.0%} of his pay. {player_link(top)}, the best paid on {gbp(top['weekly'])} a week, "
              f"keeps about <strong>{gbp(round(top_net, -3))}</strong>. Between them, the {len(players)} players we track pay around "
              f"<strong>{compact(tax_week)} a week</strong> in tax and NI, and their clubs pay another {compact(er_week)} in employer NI.")
    tile = lambda i, l, v, sub: f'<div class="tile"><span class="label">{ic(i)}{e(l)}</span><b>{e(v)}</b><small>{e(sub)}</small></div>'
    tiles = ('<div class="tiles">' + tile("wallet", "Median take-home", f"{gbp(round(med['net'] / 52, -2))}/wk", f"from {gbp(round(med_w))} before tax")
             + tile("trophy", "Top take-home", f"{compact(top_net)}/wk", top["display"])
             + tile("scale", "Share kept", f"{kept:.0%}", "at the median wage; about 53% at the top")
             + tile("coins", "Tax and NI", f"{compact(tax_week)}/wk", f"all {len(players)} tracked players") + "</div>")
    body_rows = "".join(
        f"<tr><td><span class='who-cell'>{chip(p['team'])}{player_link(p)}</span></td><td class='n opt'>{gbp(p['weekly'])}</td>"
        f"<td class='n opt'>{gbp(round((t['tax'] + t['ni']) / 52, -2))}</td><td class='n'>{gbp(round(nw, -2))}</td>"
        f"<td class='n ppm'>{money(t['net'] / 52 / 7 * days / p['minutes']) if p['minutes'] else '–'}</td></tr>" for p, t, nw in rows[:50])
    table = ("<div class='tscroll'><table class='wtable'><thead><tr><th>Player</th><th class='n opt'>Before tax</th><th class='n opt'>Tax and NI</th>"
             f"<th class='n'>Take-home a week</th><th class='n'>Take-home per minute played</th></tr></thead><tbody>{body_rows}</tbody></table></div>")
    clubs = {}
    for p, t, _ in rows:
        c = clubs.setdefault(p["club"], [p["club_slug"], 0, 0, 0, 0])
        c[1] += p["weekly"]; c[2] += t["net"] / 52; c[3] += (t["tax"] + t["ni"]) / 52; c[4] += t["er"] / 52
    club_rows = "".join(f"<tr><td><a href='/premier-league/clubs/{v[0]}/'>{e(k)}</a></td><td class='n opt'>{compact(v[1])}</td><td class='n'>{compact(v[2])}</td>"
                        f"<td class='n opt'>{compact(v[3])}</td><td class='n'>{compact(v[4])}</td></tr>"
                        for k, v in sorted(clubs.items(), key=lambda kv: -kv[1][1]))
    club_table = ("<div class='tscroll'><table class='wtable'><thead><tr><th>Club</th><th class='n opt'>Wage bill</th><th class='n'>Players take home</th>"
                  f"<th class='n opt'>Players' tax and NI</th><th class='n'>Club's employer NI</th></tr></thead><tbody>{club_rows}</tbody></table></div>"
                  "<p class='source'>All figures a week, for the players we track at each club.</p>")
    ex = take_home(top["weekly"] * 52)
    method = (f'<section class="method" id="how"><h2>{ic("receipt", "h-ic")}How take-home pay is worked out</h2>'
              f"<p>Using {TAX['year']} rates for England, on the reported basic wage alone:</p><ul>"
              "<li><strong>Personal allowance</strong> £12,570, reduced by £1 for every £2 earned over £100,000, so every Premier League wage we track loses it entirely.</li>"
              "<li><strong>Income tax</strong> 20% on the first £37,700 of taxable income, 40% up to £125,140 and 45% above that.</li>"
              "<li><strong>Employee National Insurance</strong> 8% on earnings between £12,570 and £50,270, then 2% above that.</li>"
              "<li><strong>Employer National Insurance</strong> 15% above £5,000, paid by the club on top of the wage.</li></ul>"
              f"<p>Worked example: {e(top['display'])}'s reported {gbp(top['weekly'])} a week is {compact(top['weekly'] * 52)} a year. "
              f"Income tax comes to about {compact(ex['tax'])} and National Insurance {compact(ex['ni'])}, leaving about {compact(ex['net'])}, or {gbp(round(ex['net'] / 52, -3))} a week. "
              f"His club pays about {compact(ex['er'])} a year in employer NI on top.</p>"
              "<p><strong>Rough estimates only.</strong> They ignore bonuses, image rights (often paid to a company and taxed differently), pension contributions, "
              "agents' fees and any income from outside football, and assume the player is a UK taxpayer on English rates for the whole year. "
              "A player's real tax bill can be quite different.</p>"
              f"<p class='source'>Rates: <a href=\"{e(TAX['src_tax'][1])}\" rel=\"nofollow noopener\">{e(TAX['src_tax'][0])}</a> · "
              f"<a href=\"{e(TAX['src_ni'][1])}\" rel=\"nofollow noopener\">{e(TAX['src_ni'][0])}</a>. Wages are reported estimates; "
              '<a href="/about/#checks">how we check them</a>.</p></section>')
    qas = [("How much tax does a Premier League footballer pay?",
            f"On a reported basic wage alone, roughly 47% of everything above about £125,000 a year goes in income tax (45%) and National Insurance (2%). "
            f"A player on the median {gbp(round(med_w))} a week pays about {gbp(round((med['tax'] + med['ni']) / 52, -2))} a week and keeps about {gbp(round(med['net'] / 52, -2))}."),
           (f"What is {top['display']}'s salary after tax?",
            f"About {gbp(round(top_net, -3))} a week, or {compact(ex['net'])} a year, from a reported {gbp(top['weekly'])} a week before tax. "
            "That's a rough estimate on his basic wage alone, ignoring bonuses and image rights."),
           ("Do Premier League clubs pay National Insurance on wages?",
            f"Yes. Clubs pay 15% employer National Insurance on earnings above £5,000 a year, on top of the wage. For the players we track, that's about {compact(er_week)} a week."),
           ("Why is this only an estimate?",
            "Clubs don't publish wages, and players' tax affairs are private. Bonuses, image rights, pension contributions and other income can change the real figure a lot.")]
    crumbs = [("Home", "/"), ("Premier League", "/premier-league/"), ("Salary after tax", path)]
    body = (crumbs_html(crumbs)
            + f'<header class="ph"><div class="meta"><span>Premier League</span><span>{e(season)}</span><span>UK tax {e(TAX["year"])}</span></div>'
            + f"<h1>Premier League salaries after tax: what players take home</h1><p class='answer'>{answer}</p></header>"
            + tiles
            + f'<section><h2>{ic("wallet", "h-ic")}Take-home pay of the 50 best-paid players</h2>{table}'
              f'<p class="source">Every player page shows his own estimate. See the full <a href="/premier-league/wages/">wages table</a>.</p></section>'
            + f'<section><h2>{ic("shield", "h-ic")}Take-home pay by club</h2>{club_table}</section>'
            + method + faq_html(qas)
            + f'<a class="cta" href="/salary-calculator/">{ic("clock")}What do they earn during your commute?</a>')
    desc = (f"What Premier League footballers take home after UK income tax and National Insurance in {season}: the top 50 earners, every club, "
            f"and how it's worked out. {top['display']} keeps about {gbp(round(top_net, -3))} a week.")
    return page(assets, path=path, title=with_brand("Premier League salaries after tax: what players take home"), description=desc,
                body=body, current=path, jsonld=[faq_ld(qas), crumbs_ld(crumbs)])


# ---------- January transfer window ----------

WINDOW = {"name": "January 2027", "slug": "january-2027", "opens": datetime.date(2027, 1, 1), "closes": datetime.date(2027, 2, 1),
          "closes_text": "23:00 GMT on Monday 1 February 2027",
          "source": ("Sports Mole: January 2027 window opening and closing dates", "https://www.sportsmole.co.uk/football/feature/when-is-the-january-transfer-window-opening-and-closing-dates-for-premier-league_604293.html")}


def load_transfers():
    """transfers.csv: one row per completed deal involving a Premier League club, each fee and wage with a named source."""
    import csv as _csv
    fp = HERE / "transfers.csv"
    if not fp.exists():
        return []
    with open(fp, newline="", encoding="utf-8") as fh:
        rows = [r for r in _csv.DictReader(fh) if (r.get("player") or "").strip()]
    for r in rows:
        r["fee_gbp"] = int(r["fee_gbp"]) if (r.get("fee_gbp") or "").strip().isdigit() else None
        r["weekly_gbp"] = int(r["weekly_gbp"]) if (r.get("weekly_gbp") or "").strip().isdigit() else None
    return sorted(rows, key=lambda r: r["date"], reverse=True)


def contract_end(data, p):
    """(display text, year) of a player's reported contract end: a sourced note wins, then the tracker date."""
    note_c = ((data.get("_notes") or {}).get(p["slug"]) or {}).get("contract_until") or ""
    if note_c:
        m = re.search(r"(19|20)\d\d", note_c)
        return note_c, int(m.group(0)) if m else None
    try:
        d = datetime.date.fromisoformat(p.get("contract_until") or "")
        return d.strftime("%B %Y"), d.year
    except ValueError:
        return "", None


def render_transfers(assets, data):
    W, season = WINDOW, data["season"]
    path = f"/premier-league/transfers/{W['slug']}/"
    today = datetime.date.fromisoformat(data["built_at"][:10])
    deals = load_transfers()
    by_slug = {p["slug"]: p for p in data["players"]}
    live = {(p["team"], p["name"]): p for p in data["players"]}
    arrivals = [r for r in deals if r["direction"] in ("in", "within")]
    departures = [r for r in deals if r["direction"] == "out"]
    spend = sum(r["fee_gbp"] or 0 for r in arrivals)
    wages_in = sum(r["weekly_gbp"] or 0 for r in arrivals)
    if today < W["opens"]:
        status, state = f"opens on Friday 1 January 2027 and closes at {W['closes_text']}", "Opens 1 January"
    elif today <= W["closes"]:
        left = (W["closes"] - today).days
        status, state = f"is open until {W['closes_text']}", ("Deadline day" if left == 0 else f"{left} day{'s' if left != 1 else ''} left")
    else:
        status, state = f"closed at {W['closes_text']}", "Closed"

    def plink(r):
        p = live.get((r.get("fpl_team"), r.get("fpl_web_name")))
        return player_link(p) if p else e(r["player"])

    def src(r):
        out = []
        for label, u in ((r.get("fee_source"), r.get("fee_source_url")), (r.get("wage_source"), r.get("wage_source_url"))):
            if label and u and (label, u) not in out:
                out.append((label, u))
        return " · ".join(f'<a href="{e(u)}" rel="nofollow noopener">{e(l)}</a>' for l, u in out)

    def deal_table(rows, incoming):
        head = ("<tr><th>Date</th><th>Player</th><th>" + ("From" if incoming else "To") + "</th><th class='opt'>Deal</th><th class='n'>Fee</th>"
                "<th class='n'>Weekly wage</th><th class='opt'>Contract</th><th class='opt'>Sources</th></tr>")
        body = "".join(
            f"<tr><td>{datetime.date.fromisoformat(r['date']).strftime('%-d %b')}</td>"
            f"<td><span class='who-cell'>{chip(r['fpl_team']) if r.get('fpl_team') else ''}{plink(r)}</span>"
            f"{'' if incoming else ''}</td><td>{e(r['from_club'] if incoming else r['to_club'])}</td><td class='opt'>{e(r['deal'])}</td>"
            f"<td class='n'>{e(r['fee'] or '–')}</td><td class='n ppm'>{gbp(r['weekly_gbp']) if r['weekly_gbp'] else 'Not reported'}</td>"
            f"<td class='opt'>{e(r.get('contract_until') or '–')}</td><td class='opt source'>{src(r)}</td></tr>" for r in rows)
        return f"<div class='tscroll'><table class='wtable'><thead>{head}</thead><tbody>{body}</tbody></table></div>"

    # Players in the last six months of their deals: free to agree a move to a club abroad from 1 January.
    expiring = []
    for p in data["players"]:
        text, year = contract_end(data, p)
        if year == W["opens"].year and re.search(r"June|July|Jun|2027$", text or ""):
            expiring.append((p, text))
    expiring.sort(key=lambda x: -x[0]["weekly"])
    exp_rows = "".join(
        f"<tr><td><span class='who-cell'>{chip(p['team'])}{player_link(p)}</span></td><td class='opt'>{e(p['club'])}</td>"
        f"<td class='n'>{gbp(p['weekly'])}</td><td>{e(t)}</td></tr>" for p, t in expiring[:40])
    exp_html = (f'<section id="out-of-contract"><h2>{ic("calendar", "h-ic")}Out of contract in summer 2027</h2>'
                f'<p class="lede">{len(expiring)} tracked Premier League players have contracts reported to end in summer 2027. '
                "From 1 January, players in the last six months of a contract can agree a free move to a club abroad, so expect some of these names in January's news. "
                "Some deals include a club option to extend, noted where reported.</p>"
                "<div class='tscroll'><table class='wtable'><thead><tr><th>Player</th><th class='opt'>Club</th><th class='n'>Weekly wage</th><th>Contract ends</th></tr></thead>"
                f"<tbody>{exp_rows}</tbody></table></div>"
                + (f"<p class='source'>Showing the 40 best paid of {len(expiring)}.</p>" if len(expiring) > 40 else "")
                + "<p class='source'>Contract dates from sourced player write-ups where we have them, otherwise Capology's club pages. Wages are reported estimates.</p></section>") if expiring else ""

    if deals:
        answer = (f"The {W['name']} transfer window {status}. So far: <strong>{len(arrivals)} signing{'s' if len(arrivals) != 1 else ''}</strong> "
                  f"and {len(departures)} departure{'s' if len(departures) != 1 else ''} involving Premier League clubs"
                  + (f", <strong>{compact(spend)}</strong> in reported fees" if spend else "")
                  + (f" and <strong>{compact(wages_in)} a week</strong> in reported wages added" if wages_in else "") + ". "
                  "Every fee and wage below has a named source; where a wage hasn't been reported, we say so.")
    else:
        answer = (f"The {W['name']} transfer window {status}. Every completed Premier League deal will be listed here as it's confirmed, "
                  "with the fee, the reported weekly wage and a named source for each. "
                  f"Until then: the {len(expiring)} players whose contracts run out next summer, and who can agree a move abroad from 1 January.")
    tile = lambda i, l, v, sub: f'<div class="tile"><span class="label">{ic(i)}{e(l)}</span><b>{e(v)}</b><small>{e(sub)}</small></div>'
    tiles = ('<div class="tiles">' + tile("calendar", "Window", state, f"Closes {W['closes'].strftime('%-d %B')}, 23:00 GMT")
             + tile("users", "Deals", str(len(deals)), f"{len(arrivals)} in, {len(departures)} out")
             + tile("coins", "Reported fees", compact(spend) if spend else "–", "Signings by Premier League clubs")
             + tile("wallet", "Wages added", f"{compact(wages_in)}/wk" if wages_in else "–", "Reported, signings only") + "</div>")
    sections = ""
    if arrivals:
        sections += f'<section id="signings"><h2>{ic("tick", "h-ic")}Signings</h2>{deal_table(arrivals, True)}</section>'
    if departures:
        sections += f'<section id="departures"><h2>{ic("cross", "h-ic")}Departures</h2>{deal_table(departures, False)}</section>'
    if not deals:
        sections += (f'<section id="signings"><h2>{ic("tick", "h-ic")}Signings</h2><p class="lede">No deals yet: the window opens on 1 January. '
                     "Deals are added once the clubs confirm them, not on rumours.</p></section>")
    biggest = max((r for r in arrivals if r["weekly_gbp"]), key=lambda r: r["weekly_gbp"], default=None)
    qas = [(f"When does the {W['name']} transfer window open and close?",
            f"It opens on Friday 1 January 2027 and closes at {W['closes_text']}. The deadline moves to the Monday because 31 January is a Sunday."),
           ("Can Premier League players agree a free transfer in January?",
            "Players in the last six months of their contract can agree a pre-contract with a club outside England from 1 January, and move on a free in the summer."),
           ("How are the wages of new signings worked out?",
            "Clubs don't publish wages. Each figure is a reported estimate from a named outlet or salary tracker, linked in the table. "
            "If no reliable source has reported a new signing's wage, the table says so rather than guessing.")]
    if biggest:
        qas.insert(1, (f"Who is the best-paid signing of the {W['name']} window?",
                       f"{e(biggest['player'])}, reported at {gbp(biggest['weekly_gbp'])} a week after joining from {e(biggest['from_club'])}, according to {e(biggest['wage_source'])}."))
    crumbs = [("Home", "/"), ("Premier League", "/premier-league/"), ("January transfers", path)]
    body = (crumbs_html(crumbs)
            + f'<header class="ph"><div class="meta"><span>Premier League</span><span>{e(season)}</span><span>{e(state)}</span></div>'
            + f"<h1>{e(W['name'])} transfer window: every Premier League deal and wage</h1><p class='answer'>{answer}</p></header>"
            + tiles + sections + exp_html + faq_html(qas)
            + f"<p class='source'>Window dates: <a href=\"{e(W['source'][1])}\" rel=\"nofollow noopener\">{e(W['source'][0])}</a>. "
              '<a href="/about/#checks">How we check wages</a>.</p>'
            + f'<a class="cta" href="/premier-league/wages/">{ic("list")}Every Premier League wage</a>')
    desc = (f"Every Premier League deal in the {W['name']} transfer window with the fee and reported weekly wage, sourced. "
            f"Plus the {len(expiring)} players out of contract next summer.")
    return page(assets, path=path, title=with_brand(f"{W['name']} transfer window: Premier League deals and wages"), description=desc,
                body=body, current=path, jsonld=[faq_ld(qas), crumbs_ld(crumbs)])


# ---------- team of the season ----------

TOTS_MIN_MINS = 450  # five full games
TOTS_MIN_GAMES = 5   # managers


def season_xis(data):
    """Value, Overpaid and Paid-to-watch XIs over the whole season, plus the best and worst value managers."""
    players = data["players"]
    hist = data.get("history") or {}
    n_gw = len(hist.get("gws") or []) or data["gameweek"]
    pts = {pid: sum(h.get("p") or []) for pid, h in (hist.get("players") or {}).items()}

    def pick(pool, key):
        need, xi = {"GK": 1, "DEF": 4, "MID": 3, "FWD": 3}, []
        for p in sorted(pool, key=key):
            if need.get(p["pos"], 0):
                xi.append(p)
                need[p["pos"]] -= 1
        return sorted(xi, key=lambda p: ["GK", "DEF", "MID", "FWD"].index(p["pos"]))

    pool = [p for p in players if p.get("value") is not None and p["minutes"] >= TOTS_MIN_MINS]
    unplayed = {p["id"]: p["earned"] * max(0.0, 1 - p["minutes"] / (n_gw * 90)) for p in players}
    mgrs = [m for m in (data.get("managers") or []) if m.get("current") and m.get("annual") and m.get("pts") and m.get("games", 0) >= TOTS_MIN_GAMES]
    return {
        "n_gw": n_gw, "pts": lambda p: pts.get(str(p["id"]), 0), "unplayed": lambda p: unplayed[p["id"]],
        "value": pick(pool, lambda p: (-p["value"], p["ppm"])),
        "overpaid": pick(pool, lambda p: (p["value"], -p["ppm"])),
        "bench": pick(players, lambda p: -unplayed[p["id"]]),
        "best_mgr": min(mgrs, key=lambda m: m["earned"] / m["pts"], default=None),
        "worst_mgr": max(mgrs, key=lambda m: m["earned"] / m["pts"], default=None),
    }


ARCHIVE = HERE / "archive"


def season_slug(season):
    return season.replace("/", "-")  # "2026/27" -> "2026-27"


def freeze_season(data):
    """Once gameweek 38 has finished, save the season's team of the season to archive/, so it survives the rollover.

    Called by build.py on every refresh (the nightly GitHub Action commits the file). It keeps rewriting the file while
    the finished season's data is still live (late bonus-point changes), and stops once FPL moves to the next season.
    Takes enriched data. Returns the path written, or None.
    """
    if data.get("gameweek", 0) < 38 or not data.get("history"):
        return None
    X = season_xis(data)
    picked = {p["id"]: p for k in ("value", "overpaid", "bench") for p in X[k]}
    hist = data["history"]
    snap = {
        "season": data["season"], "gameweek": data["gameweek"], "built_at": data["built_at"], "frozen": True,
        "players": [{k: v for k, v in p.items() if not k.startswith("_")} for p in picked.values()],
        "history": {"gws": hist["gws"], "players": {str(i): {"p": (hist["players"].get(str(i)) or {}).get("p", [])} for i in picked}},
        "managers": [m for m in (X["best_mgr"], X["worst_mgr"]) if m],
    }
    ARCHIVE.mkdir(exist_ok=True)
    out = ARCHIVE / f"team-of-the-season-{season_slug(data['season'])}.json"
    text = json.dumps(snap, ensure_ascii=False, indent=1)
    if not out.exists() or out.read_text(encoding="utf-8") != text:
        out.write_text(text, encoding="utf-8")
    return out


def archived_seasons():
    """Frozen team-of-the-season snapshots, newest first."""
    snaps = []
    for fp in sorted(ARCHIVE.glob("team-of-the-season-*.json"), reverse=True):
        try:
            snaps.append(json.loads(fp.read_text(encoding="utf-8")))
        except (OSError, ValueError):
            continue
    return snaps


def unlink_missing(html, live_slugs, live_clubs):
    """In an archived page, turn links to players and clubs who have since left the league into plain text."""
    def fix(m):
        kind, slug = m.group(2), m.group(3)
        if (kind == "players" and slug in live_slugs) or (kind == "clubs" and slug in live_clubs):
            return m.group(0)
        return f"<span{m.group(1)}>{m.group(4)}</span>"
    return re.sub(r"""<a((?:\s+class=["'][^"']*["'])?)\s+href=["']/premier-league/(players|clubs)/([^/"']+)/["'][^>]*>(.*?)</a>""", fix, html, flags=re.S)


def render_season_xi(assets, data, archived=False, past=()):
    season, gw = data["season"], data["gameweek"]
    X = season_xis(data)
    n_gw, pts, unplayed = X["n_gw"], X["pts"], X["unplayed"]
    final = gw >= 38
    team = lambda xi: [(p, {"r": p["rating"] or 0, "m": max(1, p["minutes"]), "v": p.get("value") or 0}) for p in xi]
    bill = lambda xi: sum(p["weekly"] for p in xi)
    points = lambda xi: sum(pts(p) for p in xi)
    paid = lambda xi: sum(p["earned"] for p in xi)
    vw, vp, ve = bill(X["value"]), points(X["value"]), paid(X["value"])
    ow, op, oe = bill(X["overpaid"]), points(X["overpaid"]), paid(X["overpaid"])
    be = sum(unplayed(p) for p in X["bench"])
    bm, wm = X["best_mgr"], X["worst_mgr"]

    def mgr_html(m, good):
        if not m:
            return ""
        club = CLUB_NAMES.get(m["team"], m["team"])
        return (f'<div class="mgr">{ic("whistle")}<div><small>Manager</small><br>'
                f'<strong><a href="/premier-league/manager-salaries/">{e(m["name"])}</a></strong> ({e(club)}): {compact(m["annual"])} a year, '
                f'{m["pts"]} points from {m["games"]} games, <strong>{compact(m["earned"] / m["pts"])} a point</strong>, '
                f'the {"best" if good else "worst"} value in the league.</div></div>')

    when = "Final standings" if final else f"After {n_gw} gameweeks"
    answer = (f"{when}, the <strong>Value XI</strong> costs {compact(vw)} a week and has scored <strong>{vp} FPL points</strong>. "
              f"The <strong>Overpaid XI</strong> costs {compact(ow)} a week, {ow / max(1, vw):.1f} times as much, and has scored {op}."
              + (f" Managing them: {e(bm['name'])} at {compact(bm['earned'] / bm['pts'])} a point, and {e(wm['name'])} at {compact(wm['earned'] / wm['pts'])} a point." if bm and wm else "")
              + f" The <strong>Paid to watch XI</strong> has been paid {compact(be)} this season for minutes it never played.")
    tile = lambda i, l, v, sub: f'<div class="tile"><span class="label">{ic(i)}{e(l)}</span><b>{e(v)}</b><small>{e(sub)}</small></div>'
    tiles = ('<div class="tiles">' + tile("tick", "Value XI wage bill", compact(vw) + "/wk", f"{vp} FPL points")
             + tile("cross", "Overpaid XI wage bill", compact(ow) + "/wk", f"{op} FPL points")
             + tile("coins", "£ per point", compact(ve / max(1, vp)), "Value XI, paid so far ÷ points")
             + tile("flame", "£ per point", compact(oe / max(1, op)), "Overpaid XI") + "</div>")

    def bench_table(xi):
        rows = "".join(f"<tr><td>{p['pos']}</td><td><span class='who-cell'>{chip(p['team'])}{player_link(p)}</span></td><td class='n opt'>{compact(p['weekly'])}</td>"
                       f"<td class='n opt'>{p['minutes']:,} of {n_gw * 90:,}</td><td class='n ppm'>{compact(unplayed(p))}</td></tr>" for p in xi)
        return ("<div class='tscroll'><table class='wtable'><thead><tr><th>Pos</th><th>Player</th><th class='n opt'>Weekly</th><th class='n opt'>Minutes</th>"
                f"<th class='n'>Paid, not playing</th></tr></thead><tbody>{rows}</tbody></table></div>")

    note = "<p class='source'>Value score: match rating (FPL's Bonus Points System, compared within each position) against what each league minute has cost. 100 is the best in the league, 50 about average.</p>"
    sections = []
    for kind, icon, title, lede, xi in [
            ("value", "tick", "Value XI of the season", f"The best match ratings for the lowest pay per minute, among players with {TOTS_MIN_MINS}+ league minutes (five full games).", X["value"]),
            ("overpaid", "cross", "Overpaid XI of the season", f"Low ratings on big wages: the worst value for money with {TOTS_MIN_MINS}+ league minutes.", X["overpaid"]),
            ("bench", "bench", "Paid to watch XI", "The 4-3-3 paid most this season for league minutes it didn't play: injured, dropped or frozen out.", X["bench"])]:
        sections.append(f'<section><h2>{ic(icon, "h-ic")}{e(title)}</h2><p class="lede">{e(lede)}</p>'
                        + pitch_html(team(xi), kind, title)
                        + (mgr_html(bm, True) if kind == "value" else mgr_html(wm, False) if kind == "overpaid" else "")
                        + (xi_table(team(xi), kind) if kind != "bench" else bench_table(xi))
                        + (note if kind != "bench" else "") + "</section>")
    path = "/premier-league/team-of-the-season/" + (f"{season_slug(season)}/" if archived else "")
    crumbs = [("Home", "/"), ("Premier League", "/premier-league/"), ("Team of the season", "/premier-league/team-of-the-season/")] + ([(season, path)] if archived else [])
    qas = [(f"Who is in the Premier League team of the season {season}?",
            "On value for money: " + ", ".join(e(p["display"]) for p in X["value"]) + "."),
           (f"Who is the most overpaid Premier League player in {season}?",
            (lambda w: f"{e(w['display'])}, with a value score of {w['value']}/100 on a reported {gbp(w['weekly'])} a week.")(min(X["overpaid"], key=lambda p: (p["value"], -p["ppm"])))),
           ("How is the team of the season picked?",
            f"Each player's season match rating, from FPL's Bonus Points System and compared within his position, is weighed against what each league minute has cost in wages. "
            f"Players need {TOTS_MIN_MINS}+ league minutes. The Value XI has the best scores and the Overpaid XI the worst. "
            f"Managers need {TOTS_MIN_GAMES}+ games and are ranked by salary paid so far per league point won. "
            + ("This is the final, frozen version for the season." if archived else "It updates after every gameweek" + (" and is now final for the season." if final else " until the end of the season.")))]
    if bm and wm:
        qas.insert(2, ("Which Premier League manager is the best value this season?",
                       f"{e(bm['name'])}: about {compact(bm['earned'] / bm['pts'])} in salary per league point. The worst value is {e(wm['name'])}, at {compact(wm['earned'] / wm['pts'])} a point."))
    body = (crumbs_html(crumbs)
            + f'<header class="ph"><div class="meta"><span>Premier League</span><span>{e(season)}</span><span>{"Final" if final else f"After gameweek {gw}"}</span></div>'
            + f"<h1>Premier League team of the season {e(season)}</h1><p class='answer'>{answer}</p></header>"
            + tiles + "".join(sections) + faq_html(qas)
            + (f'<section><h2>{ic("calendar", "h-ic")}Past seasons</h2><div class="chips">'
               + "".join(f'<a href="/premier-league/team-of-the-season/{season_slug(x)}/">{ic("trophy")}{e(x)}</a>' for x in past if x != season)
               + "</div></section>" if any(x != season for x in past) else "")
            + (f'<a class="cta" href="/premier-league/team-of-the-season/">{ic("trophy")}This season\'s team of the season</a>' if archived
               else f'<a class="cta" href="/premier-league/team-of-the-week/">{ic("trophy")}This week\'s team of the week</a>'))
    desc = (f"The Premier League {season} team of the season by value for money: the Value XI ({compact(vw)} a week, {vp} FPL points), "
            f"the Overpaid XI, the Paid to watch XI and the best and worst value managers.")
    html = page(assets, path=path, title=with_brand(f"Premier League team of the season {season}"), description=desc, body=body,
                current="/premier-league/team-of-the-season/", jsonld=[faq_ld(qas), crumbs_ld(crumbs)])
    return html


# ---------- managers ----------

def render_managers(assets, data):
    M, season, players = data.get("managers") or [], data["season"], data["players"]
    cur = [m for m in M if m["current"]]
    paid = sorted([m for m in cur if m["annual"]], key=lambda m: -m["annual"])
    per_pt = lambda m: m["earned"] / m["pts"] if m["earned"] and m["pts"] else None
    by_pt = sorted([m for m in cur if per_pt(m)], key=lambda m: -per_pt(m))
    top, dear, cheap = paid[0], by_pt[0], by_pt[-1]
    answer = (f"<strong>{e(top['name'])}</strong> is the highest-paid Premier League manager in {season}, on a reported "
              f"<strong>{compact(top['annual'])} a year</strong> at {e(CLUB_NAMES[top['team']])}. Per league point won, "
              f"{e(dear['name'])} has been the dearest at <strong>{compact(per_pt(dear))}</strong> a point, and "
              f"{e(cheap['name'])} the cheapest at {compact(per_pt(cheap))}.")

    def top_player(team):
        squad = [p for p in players if p["team"] == team]
        return max(squad, key=lambda p: p["weekly"]) if squad else None

    rows = ""
    for i, m in enumerate(sorted(cur, key=lambda m: -(m["annual"] or 0))):
        tp = top_player(m["team"])
        vs = "–"
        if tp and m["annual"]:
            r = m["annual"] / (tp["weekly"] * 52)
            vs = (f"{r:.1f}× " if r >= 1 else f"{round(r * 100)}% of ") + short_link(tp)
        since = f" · since {datetime.date.fromisoformat(m['start']).strftime('%-d %b')}" if m.get("start") else ""
        rows += (f"<tr><td class='n opt'>{i + 1}</td><td><span class='who-cell'>{chip(m['team'])}<span><strong>{e(m['name'])}</strong>"
                 f"<br><small style='color:var(--muted)'><a href='/premier-league/clubs/{slugify(CLUB_NAMES[m['team']])}/' style='font-weight:400;color:var(--muted)'>{e(CLUB_NAMES[m['team']])}</a>{since}</small></span></span></td>"
                 f"<td class='n'>{compact(m['annual']) + '/yr' if m['annual'] else 'Not reported'}</td><td class='n opt'>{compact(m['earned']) if m['earned'] else '–'}</td>"
                 f"<td class='n opt'>{m['w']}-{m['d']}-{m['l']}</td><td class='n'>{m['pts']}</td>"
                 f"<td class='n ppm'>{compact(per_pt(m)) if per_pt(m) else ('No points' if m['annual'] else '–')}</td><td class='c opt'>{vs}</td></tr>")
    table = ("<div class='tscroll'><table class='wtable'><thead><tr><th class='opt'>#</th><th>Manager</th><th class='n'>Salary</th>"
             "<th class='n opt'>Paid so far</th><th class='n opt'>W-D-L</th><th class='n'>Pts</th><th class='n'>£ per point</th><th class='c opt'>vs top player</th></tr></thead><tbody>"
             + rows + "</tbody></table></div>")
    gone = [m for m in M if not m["current"]]
    gone_html = ""
    if gone:
        gone_html = ("<section><h2>" + ic("cross", "h-ic") + "Sacked this season</h2><div class='tscroll'><table class='wtable'><thead><tr><th>Manager</th>"
                     "<th class='n'>Left</th><th class='n'>Paid in charge</th><th class='n opt'>W-D-L</th><th class='n'>£ per point</th></tr></thead><tbody>"
                     + "".join(f"<tr><td><span class='who-cell'>{chip(m['team'])}<strong>{e(m['name'])}</strong></span></td>"
                               f"<td class='n'>{datetime.date.fromisoformat(m['end']).strftime('%-d %b')}</td><td class='n'>{compact(m['earned']) if m['earned'] else '–'}</td>"
                               f"<td class='n opt'>{m['w']}-{m['d']}-{m['l']}</td><td class='n ppm'>{compact(per_pt(m)) if per_pt(m) else '–'}</td></tr>" for m in gone)
                     + "</tbody></table></div><p class='source'>Pay counts only the time in charge this season and excludes compensation.</p></section>")
    avg = sum(m["annual"] for m in paid) / len(paid)
    low = paid[-1]
    lows = [m["name"] for m in paid if m["annual"] == low["annual"]]
    qas = [("Who is the highest-paid Premier League manager?",
            f"{e(top['name'])} of {e(CLUB_NAMES[top['team']])}, on a reported {compact(top['annual'])} a year. Source: {e(top['source'])}."),
           ("How much do Premier League managers earn?",
            f"About {compact(avg)} a year on average across the {len(paid)} managers with a reported salary, from {compact(low['annual'])} up to {compact(top['annual'])}."),
           ("Who is the lowest-paid Premier League manager?",
            f"{', '.join(e(n) for n in lows)}, each on a reported {compact(low['annual'])} a year."),
           ("Which Premier League manager costs the most per point?",
            f"{e(dear['name'])}: {compact(dear['earned'])} paid so far this season for {dear['pts']} points, or {compact(per_pt(dear))} a point.")]
    missing = [m["name"] for m in cur if not m["annual"]]
    crumbs = [("Home", "/"), ("Premier League", "/premier-league/"), ("Manager salaries", "/premier-league/manager-salaries/")]
    body = (crumbs_html(crumbs)
            + f'<header class="ph"><div class="meta"><span>Premier League</span><span>{e(season)}</span><span>After gameweek {data["gameweek"]}</span></div>'
            + f"<h1>Premier League manager salaries</h1><p class='answer'>{answer}</p></header>"
            + "<section><h2>" + ic("whistle", "h-ic") + "Every manager, by salary</h2>" + table
            + (f"<p class='source'>No salary has been reported yet for {e(' or '.join(missing))}.</p>" if missing else "") + "</section>"
            + gone_html + faq_html(qas)
            + "<p class='source'>Salaries are reported annual figures and may include bonuses where the source says so (main source: Football Whispers, 2026-27). "
              "Paid so far runs from the season's first deadline or the appointment date. Results come from the Fantasy Premier League fixtures feed.</p>"
            + f'<a class="cta" href="/premier-league/#managers">{ic("whistle")}Measure it in meal deals in the app</a>')
    title = with_brand(f"Premier League manager salaries {season}: who earns most?")
    desc = (f"Every Premier League manager's reported salary for {season}, ranked. {top['name']} is the highest paid on {compact(top['annual'])} a year. "
            f"Plus what each manager has cost per point won.")
    return page(assets, path="/premier-league/manager-salaries/", title=title, description=desc, body=body,
                current="/premier-league/manager-salaries/", jsonld=[faq_ld(qas), crumbs_ld(crumbs)])


# ---------- north v south ----------

REGION = {"LIV": "North", "EVE": "North", "MCI": "North", "MUN": "North", "NEW": "North", "SUN": "North", "LEE": "North", "HUL": "North",
          "AVL": "Midlands", "NFO": "Midlands", "COV": "Midlands", "ARS": "London", "CHE": "London", "TOT": "London", "CRY": "London",
          "FUL": "London", "BRE": "London", "BOU": "South coast", "BHA": "South coast", "IPS": "East Anglia"}
DERBIES = [("Manchester derby", "MCI", "MUN"), ("Merseyside derby", "LIV", "EVE"), ("North London derby", "ARS", "TOT"),
           ("Tyne–Wear derby", "NEW", "SUN"), ("West London derby", "CHE", "FUL"), ("M23 derby", "BHA", "CRY"), ("Yorkshire derby", "LEE", "HUL")]


def side(team):
    return "North" if REGION.get(team) in ("North", "Midlands") else "South"


def poss(name):
    return f"{name}'" if name.endswith("s") else f"{name}'s"


def group(players, avail):
    earned = sum(p["earned"] for p in players)
    minutes = sum(p["minutes"] for p in players)
    goals = sum(p["goals"] for p in players)
    ga = sum(p["goals"] + p["assists"] for p in players)
    valued = [p for p in players if p.get("value") is not None]
    return {"n": len(players), "weekly": sum(p["weekly"] for p in players),
            "ppm": earned / minutes if minutes else None, "per_goal": earned / goals if goals else None,
            "per_ga": earned / ga if ga else None,
            "idle": sum(p["earned"] * max(0, 1 - p["minutes"] / avail) for p in players) if avail else 0,
            "value": sum(p["value"] for p in valued) / len(valued) if valued else None,
            "best": max(valued, key=lambda p: p["value"], default=None), "worst": min(valued, key=lambda p: p["value"], default=None),
            "top": max(players, key=lambda p: p["weekly"], default=None)}


def short_link(p):
    return f'<a href="/premier-league/players/{p["slug"]}/">{e(p["name"])}</a>'


def cmp_table(heads, stats, rows):
    out = "<tr><th></th>" + "".join(f"<th class='c'>{e(h)}</th>" for h in heads) + "</tr>"
    body = ""
    for label, fmt, better, key in rows:
        win = -1
        if better and all(key(st) is not None for st in stats):
            vals = [key(st) for st in stats]
            if len(set(vals)) > 1:
                win = vals.index(min(vals) if better == "low" else max(vals))
        body += f"<tr><td>{e(label)}</td>" + "".join(
            f"<td class='c{' win' if i == win else ''}'>{ic('tick') + ' ' if i == win else ''}{fmt(st)}</td>" for i, st in enumerate(stats)) + "</tr>"
    return f"<div class='tscroll'><table class='wtable'><thead>{out}</thead><tbody>{body}</tbody></table></div>"


CMP = [
    ("Tracked players", lambda s: str(s["n"]), None, None),
    ("Weekly wages", lambda s: compact(s["weekly"]), None, None),
    ("Average weekly wage", lambda s: compact(s["weekly"] / s["n"]) if s["n"] else "–", None, None),
    ("Pay per minute played", lambda s: money(s["ppm"]) if s["ppm"] else "–", "low", lambda s: s["ppm"]),
    ("Cost per goal", lambda s: compact(s["per_goal"]) if s["per_goal"] else "–", "low", lambda s: s["per_goal"]),
    ("Cost per goal or assist", lambda s: compact(s["per_ga"]) if s["per_ga"] else "–", "low", lambda s: s["per_ga"]),
    ("Idle pay (paid, not playing)", lambda s: compact(s["idle"]), None, None),
    ("Average value score", lambda s: f"{s['value']:.0f}/100" if s["value"] is not None else "–", "high", lambda s: s["value"]),
    ("Best value", lambda s: f"{short_link(s['best'])} ({s['best']['value']})" if s["best"] else "–", None, None),
    ("Most overpaid", lambda s: f"{short_link(s['worst'])} ({s['worst']['value']})" if s["worst"] else "–", None, None),
    ("Highest paid", lambda s: f"{short_link(s['top'])}, {compact(s['top']['weekly'])}/wk" if s["top"] else "–", None, None),
]


def render_divide(assets, data):
    players, season = data["players"], data["season"]
    avail = data["gameweek"] * 90
    N = group([p for p in players if side(p["team"]) == "North"], avail)
    S = group([p for p in players if side(p["team"]) == "South"], avail)
    dear, cheap, dn, cn = (N, S, "North", "South") if (N["ppm"] or 0) > (S["ppm"] or 0) else (S, N, "South", "North")
    pct = round((dear["ppm"] / cheap["ppm"] - 1) * 100) if dear["ppm"] and cheap["ppm"] else 0
    better_value = "North" if (N["value"] or 0) > (S["value"] or 0) else "South"
    answer = (f"The {dn}'s Premier League players cost <strong>{pct}% more per minute played</strong> than the {cn}'s: "
              f"{money(dear['ppm'])} against {money(cheap['ppm'])}. On value for money, the <strong>{better_value}</strong> comes out on top. "
              f"The line runs from the Severn to the Wash, so the Midlands count as the North.")
    regions = ["North", "Midlands", "London", "South coast", "East Anglia"]
    reg_rows = ""
    for r in regions:
        st = group([p for p in players if REGION.get(p["team"]) == r], avail)
        clubs = ", ".join(CLUB_NAMES[t] for t in REGION if REGION[t] == r)
        val_txt = f"{st['value']:.0f}" if st["value"] is not None else "–"
        reg_rows += (f"<tr><td><strong>{r}</strong><small class='opt' style='color:var(--muted);display:block'>{e(clubs)}</small></td><td class='n opt'>{st['n']}</td>"
                     f"<td class='n'>{compact(st['weekly'] / st['n']) if st['n'] else '–'}</td><td class='n ppm'>{money(st['ppm']) if st['ppm'] else '–'}</td>"
                     f"<td class='n opt'>{compact(st['per_goal']) if st['per_goal'] else '–'}</td><td class='n'>{val_txt}</td></tr>")
    region_html = ("<section><h2>" + ic("compass", "h-ic") + "Region by region</h2><div class='tscroll'><table class='wtable'><thead><tr><th>Region</th>"
                   "<th class='n opt'>Players</th><th class='n'>Avg wage</th><th class='n'>£ per min</th><th class='n opt'>Per goal</th><th class='n'>Value</th></tr></thead><tbody>"
                   + reg_rows + "</tbody></table></div></section>")
    drows = [r for r in CMP if r[0] in ("Weekly wages", "Pay per minute played", "Cost per goal", "Average value score", "Best value", "Most overpaid")]
    derby_html, derby_qas = "", []
    for title, a, b in DERBIES:
        A = group([p for p in players if p["team"] == a], avail)
        B = group([p for p in players if p["team"] == b], avail)
        verdict = "Not enough tracked players to call it."
        if A["ppm"] and B["ppm"]:
            hi, lo, hs, ls = (a, b, A, B) if A["ppm"] > B["ppm"] else (b, a, B, A)
            verdict = f"{poss(CLUB_NAMES[hi])} players cost {round((hs['ppm'] / ls['ppm'] - 1) * 100)}% more per minute than {poss(CLUB_NAMES[lo])}."
            derby_qas.append((f"Who pays more per minute in the {title}?", verdict))
        derby_html += (f"<section><h3 class='fact' style='font-size:clamp(20px,3vw,26px)'>{ic('swords')}{e(title)}: {e(CLUB_NAMES[a])} v {e(CLUB_NAMES[b])}</h3>"
                       f"<p class='lede'>{e(verdict)}</p>" + cmp_table([CLUB_NAMES[a], CLUB_NAMES[b]], [A, B], drows) + "</section>")
    qas = [("Do northern or southern Premier League clubs pay more?",
            f"Per minute actually played, the {dn} pays more: {money(dear['ppm'])} against {money(cheap['ppm'])} for the {cn}, {pct}% more."),
           ("Which half of the country gets better value from its footballers?",
            f"The {better_value}, with an average value score of {max(N['value'] or 0, S['value'] or 0):.0f} out of 100, which blends match rating with pay per minute.")] + derby_qas[:4]
    crumbs = [("Home", "/"), ("Premier League", "/premier-league/"), ("North v South", "/premier-league/north-south-divide/")]
    body = (crumbs_html(crumbs)
            + f'<header class="ph"><div class="meta"><span>Premier League</span><span>{e(season)}</span><span>After gameweek {data["gameweek"]}</span></div>'
            + f"<h1>North v South</h1><p class='answer'>{answer}</p></header>"
            + "<section><h2>" + ic("compass", "h-ic") + "The divide in numbers</h2>" + cmp_table(["The North", "The South"], [N, S], CMP) + "</section>"
            + region_html + "<section><h2>" + ic("swords", "h-ic") + "Derby day</h2></section>" + derby_html + faq_html(qas)
            + f'<a class="cta" href="/premier-league/#divide">{ic("compass")}Filter by position in the app</a>')
    title = with_brand(f"North v South: who pays more per minute? {season}")
    desc = (f"The football north–south divide in wages. The {dn}'s Premier League players cost {pct}% more per minute played in {season}. "
            f"Plus Manchester, Merseyside, North London and Tyne–Wear derbies head to head.")
    return page(assets, path="/premier-league/north-south-divide/", title=title, description=desc, body=body, current="/premier-league/north-south-divide/",
                jsonld=[faq_ld(qas), crumbs_ld(crumbs)])


# ---------- brand home and about ----------

HOME_CSS = """
.home-hero { display: grid; gap: 14px; padding-top: 8px; }
.home-hero h1 { font-size: clamp(56px, 11vw, 120px); }
.home-hero h1 span { color: var(--accent); }
.home-hero .tagline { font-size: clamp(18px, 2.4vw, 22px); max-width: 46ch; }
.sport { background: var(--sheet); border: 1px solid var(--line); border-radius: 10px; overflow: hidden; display: grid; }
.sport-head { padding: 18px 20px; display: flex; flex-wrap: wrap; gap: 10px 20px; justify-content: space-between; align-items: end; border-bottom: 1px solid var(--line); }
.sport-head h2 { font-size: clamp(30px, 4.6vw, 48px); }
.sport-body { padding: 18px 20px; display: grid; gap: 18px; }
.headline-stats { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 10px; }
.hs { background: var(--paper); border: 1px solid var(--line); border-radius: 8px; padding: 12px 14px; display: grid; gap: 4px; color: inherit; text-decoration: none; }
a.hs:hover { border-color: var(--ink); }
.hs .label { display: inline-flex; gap: 6px; align-items: center; }
.hs .label .ic { color: var(--accent); }
.hs b { font: 600 22px/1.15 var(--mono); font-variant-numeric: tabular-nums; }
.hs small { color: var(--muted); font-size: 13px; }
.btnrow { display: flex; flex-wrap: wrap; gap: 10px; }
.btn2 { display: inline-flex; align-items: center; gap: 8px; text-decoration: none; padding: 10px 16px; border-radius: 4px; font-weight: 600; border: 1px solid var(--ink); }
.btn2.solid { background: var(--ink); color: var(--paper); } .btn2.ghost { color: var(--ink); background: var(--sheet); border-color: var(--line); }
.games { display: grid; grid-template-columns: repeat(auto-fill, minmax(230px, 1fr)); gap: 10px; }
.game { background: var(--paper); border: 1px solid var(--line); border-radius: 8px; padding: 14px; display: grid; gap: 6px; color: inherit; text-decoration: none; align-content: start; }
.game:hover { border-color: var(--ink); }
.game h3 { margin: 0; font: 900 22px/1 var(--display); text-transform: uppercase; display: flex; gap: 8px; align-items: center; }
.game h3 .ic { color: var(--accent); }
.game p { color: var(--muted); font-size: 14px; }
.sport.soon-panel { border-style: dashed; }
.sport.soon-panel .sport-body p { color: var(--muted); max-width: 70ch; }
.method h2 { margin-top: 8px; }
.method p, .method li { max-width: 72ch; }
.method ul { margin: 0; padding-left: 20px; display: grid; gap: 6px; }
.formula { font-family: var(--mono); background: var(--sheet); border: 1px solid var(--line); border-radius: 6px; padding: 10px 12px; display: block; }
"""

GAME_BLURBS = {
    "/premier-league/daily/": "Five rounds, the same for everyone, new every day. Share your score.",
    "/premier-league/season-simulator/": "Sign an XI, play 38 games. Win the title on the cheap, or go down in style.",
    "/premier-league/daily-season/": "One draw a day, the same for everyone. One go at each aim, and today's leaderboard.",
    "/premier-league/draft/": "Build an XI under a £1m-a-week cap and see how close you get to the best.",
    "/premier-league/guess-the-wage/": "Read the stats, slide to a weekly wage, score up to 100 a player.",
    "/premier-league/imposter/": "Three players earn about the same. One is miles off. Spot them.",
    "/premier-league/higher-or-lower/": "Is the next player paid more or less per minute? Keep the streak going.",
    "/premier-league/what-costs-more/": "A Haaland goal or a house in Chelsea? Pick the dearer one.",
    "/salary-calculator/": "Enter your salary and commute. See how long any player takes to earn it.",
}

GAME_HOWTO = {  # crawlable how-to text for the games hub (the games themselves are JavaScript)
    "/premier-league/daily/": "Every day brings five new rounds, the same for every player in the UK, picked from the Premier League wage data. "
                              "Answer each one, then share your score as a grid of emoji without spoiling the answers.",
    "/premier-league/season-simulator/": "Sign eleven Premier League players from shortlists at their reported wages, then simulate a full 38-game season "
                                         "against the other 19 clubs. Try to win the league with the lowest wage bill, or to get relegated with the highest.",
    "/premier-league/daily-season/": "The season simulator with one draw a day: everyone gets the same shortlists, one go at winning the league on the lowest "
                                     "wage bill and one at getting relegated on the highest. The best seasons go on that day's anonymous leaderboard.",
    "/premier-league/draft/": "Pick a goalkeeper, defenders, midfielders and forwards without going over a £1m-a-week wage cap. "
                              "Your XI is scored on this season's real FPL points, then compared with the best team the cap allows.",
    "/premier-league/guess-the-wage/": "You see a player's stats but not his wage. Slide to your guess of his weekly salary: the closer you get, "
                                       "the more points you score, up to 100 a player.",
    "/premier-league/imposter/": "Four Premier League players: three are paid about the same, one is paid much more or much less. "
                                 "Use what you know about their wages to spot the odd one out.",
    "/premier-league/higher-or-lower/": "Is the next player paid more or less per minute played than the last one? Keep guessing right to build a streak.",
    "/premier-league/what-costs-more/": "A footballer's pay for one goal, one minute or one week against everyday prices, from a pint to a house in Chelsea. "
                                        "Pick the one that costs more.",
    "/salary-calculator/": "Type in your salary and how long your commute is. See how long any Premier League player takes to earn your year's pay, "
                           "what they earn while you travel to work, and your salary in a top golfer's shots.",
}


def render_games(assets, data):
    season = data["season"]
    cards = "".join(f'<a class="game" href="{h}"><h3>{ic(i)}{e(l)}</h3><p>{e(GAME_BLURBS.get(h, ""))}</p></a>' for h, i, l in GAMES_MENU)
    howto = "".join(f'<section><h2>{ic(i, "h-ic")}{e(l)}</h2><p class="lede">{e(GAME_HOWTO.get(h, ""))}</p>'
                    f'<a class="cta" href="{h}">{ic("sparkle")}Play {e(l)}</a></section>' for h, i, l in GAMES_MENU)
    qas = [("Are the Premier League quiz games free?", "Yes. Every game is free, with no sign-up or app to download. Scores are saved in your own browser."),
           ("Where does the wage data come from?",
            f"Reported {season} Premier League wages, divided by real minutes, goals and points from the Fantasy Premier League API. "
            "Wages are estimates, because clubs don't publish them. <a href='/about/'>How Price of Sport works</a>."),
           ("Is there a new quiz every day?", "Yes. The <a href='/premier-league/daily/'>daily challenge</a> changes at midnight UK time and is the same for everyone.")]
    crumbs = [("Home", "/"), ("Premier League", "/premier-league/"), ("Games", "/premier-league/games/")]
    body = (crumbs_html(crumbs)
            + f'<header class="ph"><div class="meta"><span>Premier League</span><span>{e(season)}</span><span>Free, no sign-up</span></div>'
            + "<h1>Premier League quiz games</h1><p class='answer'>Eight free football money games built on real Premier League wages and stats: "
              "a <strong>season simulator</strong> with a <strong>daily season</strong>, <strong>guess the wage</strong>, <strong>higher or lower</strong>, <strong>spot the imposter</strong>, a <strong>wage-cap draft</strong>, "
              "<strong>what costs more?</strong> and a <strong>daily challenge</strong>.</p></header>"
            + f'<div class="games">{cards}</div>' + signup_html() + howto + faq_html(qas))
    ld = [itemlist_ld("Premier League quiz games", [(l, h) for h, _, l in GAMES_MENU])]
    ld += [{"@context": "https://schema.org", "@type": "WebApplication", "name": l, "url": SITE_URL + h, "applicationCategory": "GameApplication",
            "operatingSystem": "Any", "description": GAME_HOWTO.get(h, ""), "offers": {"@type": "Offer", "price": "0", "priceCurrency": "GBP"}}
           for h, _, l in GAMES_MENU]
    ld += [faq_ld(qas), crumbs_ld(crumbs)]
    return page(assets, path="/premier-league/games/", title=with_brand("Premier League quiz games: guess the wage & more"),
                description="Free Premier League quiz games built on real wages: guess the wage, higher or lower, spot the imposter, a wage-cap draft and a daily challenge.",
                body=f"<style>{HOME_CSS}</style>" + body, current="/premier-league/games/", jsonld=ld)


# ---------- average salary ----------

UK_AVG = 37000


def render_average(assets, data):
    players, season = data["players"], data["season"]
    weekly = [p["weekly"] for p in players]
    mean, med = statistics.mean(weekly), statistics.median(weekly)
    med_sec = UK_AVG / (med / 604800)
    rows = []
    for pos in ("GK", "DEF", "MID", "FWD"):
        w = [p["weekly"] for p in players if p["pos"] == pos]
        if w:
            rows.append((POS_WORD[pos].capitalize() + "s", len(w), statistics.mean(w), statistics.median(w)))
    pos_table = ("<div class='tscroll'><table class='wtable'><thead><tr><th>Position</th><th class='n opt'>Players</th><th class='n'>Average a week</th>"
                 "<th class='n'>Median a week</th></tr></thead><tbody>"
                 + "".join(f"<tr><td>{e(n)}</td><td class='n opt'>{c}</td><td class='n'>{gbp(round(a))}</td><td class='n'>{gbp(round(m))}</td></tr>" for n, c, a, m in rows)
                 + "</tbody></table></div>")
    clubs = []
    for t in CLUB_NAMES:
        w = [p["weekly"] for p in players if p["team"] == t]
        if w:
            clubs.append((t, len(w), statistics.mean(w)))
    clubs.sort(key=lambda c: -c[2])
    club_table = ("<div class='tscroll'><table class='wtable'><thead><tr><th>#</th><th>Club</th><th class='n opt'>Players</th><th class='n'>Average a week</th></tr></thead><tbody>"
                  + "".join(f"<tr><td class='n'>{i + 1}</td><td><span class='who-cell'>{chip(t)}<a href='/premier-league/clubs/{slugify(CLUB_NAMES[t])}/'>{e(CLUB_NAMES[t])}</a></span></td>"
                            f"<td class='n opt'>{c}</td><td class='n'>{gbp(round(a))}</td></tr>" for i, (t, c, a) in enumerate(clubs))
                  + "</tbody></table></div>")
    answer = (f"The average Premier League salary is about <strong>{gbp(round(mean))} a week</strong> ({compact(mean * 52)} a year) across the {len(players)} "
              f"players with a reported wage in {e(season)}. The median, the middle player, earns <strong>{gbp(round(med))} a week</strong>, "
              f"and takes about {duration(med_sec)} to earn the average UK salary of £37,000.")
    caveat = ("<p class='source'>" + ic("note") + " These averages cover players with a reported wage, who lean towards the bigger earners. "
              "Young and fringe squad players on smaller deals are under-represented, so the true league-wide average is lower.</p>")
    qas = [("What is the average Premier League salary?",
            f"About {gbp(round(mean))} a week, or {compact(mean * 52)} a year, across the {len(players)} players we track in {season}. The median is {gbp(round(med))} a week."),
           ("How much do Premier League players earn a year?",
            f"The median tracked player earns about {compact(med * 52)} a year before tax. The highest paid earns {compact(max(weekly) * 52)}, the lowest {compact(min(weekly) * 52)}."),
           ("Which position is paid the most in the Premier League?",
            f"{max(rows, key=lambda r: r[2])[0]}, with an average of {gbp(round(max(rows, key=lambda r: r[2])[2]))} a week among the players we track."),
           ("Which club pays the highest average wage?",
            f"{e(CLUB_NAMES[clubs[0][0]])}, at about {gbp(round(clubs[0][2]))} a week across their {clubs[0][1]} tracked players.")]
    crumbs = [("Home", "/"), ("Premier League", "/premier-league/"), ("Average salary", "/premier-league/average-salary/")]
    body = (crumbs_html(crumbs)
            + f'<header class="ph"><div class="meta"><span>Premier League</span><span>{e(season)}</span></div>'
            + f"<h1>Average Premier League salary {e(season)}</h1><p class='answer'>{answer}</p></header>"
            + '<div class="tiles">' + "".join(f'<div class="tile"><span class="label">{ic(i)}{e(l)}</span><b>{e(v)}</b><small>{e(sm)}</small></div>' for i, l, v, sm in [
                ("wallet", "Average a week", gbp(round(mean)), f"{compact(mean * 52)} a year"),
                ("scale", "Median a week", gbp(round(med)), f"{compact(med * 52)} a year"),
                ("clock", "Median player earns £37k in", duration(med_sec), "the average UK salary")]) + "</div>"
            + f'<section><h2>{ic("users", "h-ic")}Average salary by position</h2>{pos_table}</section>'
            + f'<section><h2>{ic("shield", "h-ic")}Average salary by club</h2>{club_table}</section>'
            + caveat + faq_html(qas)
            + f'<a class="cta" href="/premier-league/highest-paid-players/">{ic("trophy")}Highest paid Premier League players</a>')
    desc = (f"The average Premier League salary in {season} is about {compact(mean)} a week (median {compact(med)}), by position and by club, "
            f"compared with the average UK wage.")
    return page(assets, path="/premier-league/average-salary/", title=with_brand(f"Average Premier League salary {season}"),
                description=desc, body=body, current="/premier-league/average-salary/", jsonld=[faq_ld(qas), crumbs_ld(crumbs)])


def golf_panel():
    import golf_pages
    g = golf_pages.load()
    if not g or not g["events"]:
        return ""
    evs = g["current"]
    links = "".join(f'<a class="game" href="{ev["path"]}"><h3>{ic("target")}{e(ev["name"])}</h3><p>{e(ev["players"][0]["name"])} won '
                    f'{golf_pages.usd_c(ev["players"][0]["money"])}: {golf_pages.usd(ev["players"][0]["per_shot"])} a shot.</p></a>' for ev in evs)
    return (f'<section class="sport" aria-labelledby="golf-h"><div class="sport-head"><div><span class="label">{evs[0]["year"]} majors</span><h2 id="golf-h">Golf</h2></div>'
            f'<div class="btnrow"><a class="btn2 solid" href="/golf/">{ic("ball")}Prize money per shot</a></div></div>'
            f'<div class="sport-body"><div class="games">{links}</div></div></section>')


# ---------- salary and commute calculator ----------

CALC_CSS = """
.calc { display: grid; gap: 14px; border: 1px solid var(--line); border-radius: 10px; background: var(--sheet); padding: 18px; }
.calc label { display: grid; gap: 6px; font-weight: 600; font-size: 14px; }
.calc input, .calc select { font: inherit; font-weight: 400; padding: 12px; border: 1px solid var(--line); border-radius: 6px; background: var(--paper); color: var(--ink); width: 100%; box-sizing: border-box; }
.calc .row { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
.calc small { color: var(--muted); font-weight: 400; }
.out { display: grid; gap: 10px; }
.out .big { font: 600 clamp(26px, 6vw, 40px)/1.1 var(--mono); color: var(--accent); }
.out .card2 { border: 1px solid var(--line); border-radius: 10px; background: var(--sheet); padding: 16px; display: grid; gap: 4px; }
.out .card2 p { margin: 0; }
.calc-actions { display: flex; gap: 8px; flex-wrap: wrap; }
.calc-actions button { font: 600 15px/1 inherit; padding: 12px 18px; border-radius: 6px; border: 0; background: var(--ink); color: var(--paper); cursor: pointer; }
@media (max-width: 560px) { .calc .row { grid-template-columns: 1fr; } }
"""

CALC_JS = """
(function () {
  const D = JSON.parse(document.getElementById('calc-data').textContent);
  const $ = id => document.getElementById(id);
  const gbp = v => '£' + (v >= 100 ? Math.round(v).toLocaleString('en-GB') : v.toFixed(2));
  const esc = s => String(s).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  function dur(sec) {
    if (sec < 1) return 'less than a second';
    if (sec < 90) return Math.round(sec) + ' second' + (Math.round(sec) === 1 ? '' : 's');
    if (sec < 5400) return Math.round(sec / 60) + ' minutes';
    if (sec < 172800) { const h = sec / 3600; return (h < 10 ? h.toFixed(1) : Math.round(h)) + ' hours'; }
    if (sec < 86400 * 60) return (sec / 86400).toFixed(1) + ' days';
    return (sec / 604800).toFixed(1) + ' weeks';
  }
  const sel = $('player');
  sel.innerHTML = D.players.map((p, i) => `<option value="${i}">${esc(p.n)} (${esc(p.c)}, £${p.w.toLocaleString('en-GB')}/wk)</option>`).join('');
  const q = new URLSearchParams(location.search);
  if (q.get('s')) $('salary').value = q.get('s');
  if (q.get('c')) $('commute').value = q.get('c');
  if (q.get('p')) { const i = D.players.findIndex(p => p.s === q.get('p')); if (i >= 0) sel.value = i; }
  function run() {
    const S = Math.max(0, +String($('salary').value).replace(/[^0-9.]/g, '') || 0);
    const C = Math.max(0, +$('commute').value || 0);
    const p = D.players[+sel.value];
    const ps = p.w / 604800;                       // £ per second, around the clock
    const hourly = S / (37.5 * 52);                // a full-time UK week
    const daily = C * 2 * 60 * ps;                 // both ways
    const g = D.golfer;
    const shots = g ? S / g.ps : 0;
    $('out').innerHTML = !S ? '<p class="lede">Enter your salary to see the comparison.</p>' :
      `<div class="card2"><p>${esc(p.n)} earns your <strong>${gbp(S)}</strong> salary in</p><div class="big">${dur(S / ps)}</div>
         <p><small>Based on a reported ${gbp(p.w)} a week, spread around the clock. <a href="${"/premier-league/players/" + p.s + "/"}">See ${esc(p.n)}'s salary</a></small></p></div>` +
      (C ? `<div class="card2"><p>While you commute (${C} minutes each way), ${esc(p.n)} earns</p><div class="big">${gbp(daily)}</div>
         <p><small>Every working day. Over a year of commuting (about 225 days) that's ${gbp(daily * 225)}.</small></p></div>` : '') +
      `<div class="card2"><p>An hour of your work (about ${gbp(hourly)}) takes ${esc(p.n)}</p><div class="big">${dur(hourly / ps)}</div></div>` +
      (g ? `<div class="card2"><p>In golf, your salary is worth</p><div class="big">${shots < 1 ? 'less than one' : Math.round(shots).toLocaleString('en-GB')} shot${Math.round(shots) === 1 ? '' : 's'}</div>
         <p><small>of ${esc(g.n)}'s golf at the majors (${gbp(g.ps)} a shot). <a href="${"/golf/players/" + g.s + "/"}">His prize money</a></small></p></div>` : '');
    const url = location.origin + location.pathname + '?s=' + Math.round(S) + (C ? '&c=' + C : '') + '&p=' + p.s;
    $('share').onclick = () => {
      const text = `${p.n} earns my salary in ${dur(S / ps)}. Try yours: ${url}`;
      (navigator.clipboard ? navigator.clipboard.writeText(text) : Promise.reject()).then(() => { $('copied').textContent = 'Copied. Paste it anywhere.'; }, () => { $('copied').textContent = text; });
    };
  }
  ['salary', 'commute', 'player'].forEach(id => $(id).addEventListener('input', run));
  run();
})();
"""


def render_calculator(assets, data, golfer=None):
    players = sorted(data["players"], key=lambda p: -p["weekly"])
    top = players[0]
    pool = [{"n": p["display"], "c": p["club"], "w": p["weekly"], "s": p["slug"]} for p in players]
    uk = 37000
    secs = lambda p, amount: amount / (p["weekly"] / 604800)
    examples = players[:3] + [p for p in players if p["weekly"] <= 60000][:1]
    rows = "".join(f"<tr><td>{player_link(p)}</td><td class='opt'>{e(p['club'])}</td><td class='n'>{gbp(p['weekly'])}</td><td class='n ppm'>{e(duration(secs(p, uk)))}</td></tr>" for p in examples)
    answer = (f"{player_link(top)} earns the average UK salary of £37,000 in about <strong>{duration(secs(top, uk))}</strong>, around the clock. "
              "Enter your own salary below to see how long any Premier League player takes to earn it, and what they earn while you're on your way to work.")
    form = ('<div class="calc"><div class="row"><label>Your salary (£ a year)<input id="salary" inputmode="numeric" value="37000" autocomplete="off"></label>'
            '<label>Your commute (minutes each way)<input id="commute" inputmode="numeric" value="30"><small>Optional</small></label></div>'
            '<label>Compare with<select id="player"></select></label></div>'
            '<div class="out" id="out" aria-live="polite"></div>'
            '<div class="calc-actions"><button id="share" type="button">Copy my result</button></div><p class="lede" id="copied" role="status"></p>')
    calc_data = {"players": pool, "golfer": golfer}
    qas = [("How long does it take Haaland to earn my salary?",
            f"At a reported {gbp(top['weekly'])} a week, {e(top['display'])} earns £37,000 in about {duration(secs(top, uk))} and £100,000 in about {duration(secs(top, 100000))}. Use the calculator for your exact figure."),
           ("How is it worked out?",
            "The player's reported weekly wage is spread evenly over every second of the week, day and night, then compared with your salary. "
            "Your hourly rate assumes a 37.5-hour week, 52 weeks a year. Wages are reported estimates before tax."),
           ("Does it include bonuses?", "No. Reported basic wages only, before tax. Bonuses and image rights would make the gap bigger.")]
    crumbs = [("Home", "/"), ("Salary calculator", "/salary-calculator/")]
    body = (crumbs_html(crumbs)
            + '<header class="ph"><div class="meta"><span>Calculator</span><span>Premier League</span><span>Golf</span></div>'
            + f"<h1>How long does a footballer take to earn your salary?</h1><p class='answer'>{answer}</p></header>"
            + f"<style>{CALC_CSS}</style>{form}"
            + f'<script type="application/json" id="calc-data">{json.dumps(calc_data, ensure_ascii=False).replace("</", "<\\/")}</script><script>{CALC_JS}</script>'
            + f'<section><h2>{ic("clock", "h-ic")}The average UK salary, in footballer time</h2>'
            "<div class='tscroll'><table class='wtable'><thead><tr><th>Player</th><th class='opt'>Club</th><th class='n'>Weekly</th><th class='n'>Earns £37k in</th></tr></thead>"
            f"<tbody>{rows}</tbody></table></div></section>" + faq_html(qas))
    ld = [{"@context": "https://schema.org", "@type": "WebApplication", "name": "Footballer salary calculator", "url": SITE_URL + "/salary-calculator/",
           "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "GBP"}},
          faq_ld(qas), crumbs_ld(crumbs)]
    return page(assets, path="/salary-calculator/", title=with_brand("How long does a footballer take to earn your salary?"),
                description=f"Enter your salary and commute: see how long {top['display']} or any Premier League player takes to earn it, and what they earn while you get to work.",
                body=body, current="/salary-calculator/", jsonld=ld)


def render_home(assets, data, ranks):
    players, season = data["players"], data["season"]
    top = max(players, key=lambda p: p["weekly"])
    playing = [p for p in players if p["minutes"] >= 90 and p["ppm"]]
    dear = max(playing, key=lambda p: p["ppm"])
    best = max((p for p in players if p.get("value") is not None), key=lambda p: p["value"])
    club = min(ranks, key=ranks.get)
    gws = data.get("gameweeks") or []
    mgr = [m for m in (data.get("managers") or []) if m["current"] and m["annual"] and m["pts"]]
    mdear = max(mgr, key=lambda m: m["earned"] / m["pts"]) if mgr else None
    stats = [
        ("/premier-league/highest-paid-players/", "note", "Highest paid", top["display"], f"{gbp(top['weekly'])} a week, {top['club']}"),
        (f"/premier-league/players/{dear['slug']}/", "flame", "Dearest minute", dear["display"], f"{money(dear['ppm'])} per minute played"),
        ("/premier-league/best-value-players/", "scale", "Best value", best["display"], f"value score {best['value']}/100"),
        (f"/premier-league/clubs/{slugify(CLUB_NAMES[club])}/", "shield", "Dearest club per minute", CLUB_NAMES[club], "wages ÷ minutes played"),
    ]
    if mdear:
        stats.append(("/premier-league/manager-salaries/", "whistle", "Dearest manager per point", mdear["name"], f"{compact(mdear['earned'] / mdear['pts'])} a point"))
    if gws:
        stats.append(("/premier-league/team-of-the-week/", "trophy", "Team of the week", f"Gameweek {gws[-1]['gw']}", "Value XI and Overpaid XI"))
    stat_html = "".join(f'<a class="hs" href="{h}"><span class="label">{ic(i)}{e(l)}</span><b>{e(v)}</b><small>{e(sub)}</small></a>' for h, i, l, v, sub in stats)
    games = "".join(f'<a class="game" href="{h}"><h3>{ic(i)}{e(l)}</h3><p>{e(GAME_BLURBS.get(h, ""))}</p></a>' for h, i, l in GAMES_MENU)
    body = (f'<header class="home-hero"><p class="label">Football and golf</p><h1>Price of <span>Sport</span></h1>'
            f'<p class="tagline">What sport really costs: per minute played, per goal, per save and per point. Real wages, real stats, updated after every match.</p></header>'
            f'<section class="sport" aria-labelledby="pl-h"><div class="sport-head"><div><span class="label">{e(season)} · after gameweek {data["gameweek"]}</span><h2 id="pl-h">Premier League</h2></div>'
            f'<div class="btnrow"><a class="btn2 solid" href="/premier-league/">{ic("clock")}Pay per minute</a><a class="btn2 ghost" href="/premier-league/wages/">{ic("note")}Wages table</a></div></div>'
            f'<div class="sport-body"><div class="headline-stats">{stat_html}</div>'
            f'<div><h3 class="label" style="margin:0 0 8px">Play</h3><div class="games">{games}</div></div></div></section>'
            + golf_panel())
    ld = [{"@context": "https://schema.org", "@type": "WebSite", "name": "Price of Sport", "url": SITE_URL + "/",
           "description": "What sport really costs: Premier League wages per minute played, per goal and per point."},
          {"@context": "https://schema.org", "@type": "Organization", "name": "Price of Sport", "url": SITE_URL + "/", "logo": SITE_URL + "/favicon.svg"}]
    title = "Price of Sport: what footballers and golfers really earn"
    desc = (f"What sport really costs: every Premier League player's wage per minute played and per goal in {season}, "
            f"and golf's prize money per shot at the majors. Plus games.")
    # Links from before the move under /premier-league/ (e.g. /#players) carry the view in the hash, which never reaches the server.
    shim = ("<script>(function(){var h=location.hash.slice(1);"
            "if(['players','value','actions','clubs','managers','divide','xi','team','bench','you'].indexOf(h)>-1)"
            "location.replace('/premier-league/#'+h);})();</script>")
    return page(assets, path="/", title=title, description=desc, body=shim + f"<style>{HOME_CSS}</style>" + body + signup_html(), current="/", jsonld=ld)


def render_404(assets):
    links = [("/premier-league/wages/", "note", "Premier League wages table"), ("/premier-league/highest-paid-players/", "trophy", "Highest paid players"),
             ("/premier-league/", "clock", "Pay per minute app"), ("/premier-league/daily/", "calendar", "Today's daily challenge")]
    body = ('<header class="ph"><h1>Page not found</h1><p class="answer">That page doesn\'t exist, or a player has left the Premier League. '
            "Try one of these instead:</p></header><div class='chips'>"
            + "".join(f'<a href="{h}">{ic(i)}{e(l)}</a>' for h, i, l in links) + "</div>")
    html_ = page(assets, path="/404/", title="Page not found | Price of Sport", description="This page doesn't exist on Price of Sport.", body=body)
    return html_.replace('<link rel="canonical"', '<meta name="robots" content="noindex">\n<link rel="canonical"', 1)


def render_about(assets, data):
    import csv as _csv, collections
    srcs = collections.Counter()
    with open(HERE / "wages.csv", newline="", encoding="utf-8") as f:
        for row in _csv.DictReader(f):
            name = re.split(r",|;| \(| 20\d\d", row["source"])[0].strip()
            name = re.sub(r"\s+estimate$", "", name) if name.lower() != "reported estimate" else name
            srcs["Press reports (our own estimates)" if name.lower().startswith("reported estimate") else name] += 1
    src_list = "".join(f"<li>{e(n)}: {c} player{'s' if c != 1 else ''}</li>" for n, c in srcs.most_common())
    built = datetime.date.fromisoformat(data["built_at"][:10]).strftime("%-d %B %Y")
    notes_count = sum(1 for k in (data.get("_notes") or {}) if not k.startswith("_"))
    body = (crumbs_html([("Home", "/"), ("About", "/about/")])
            + '<header class="ph"><h1>How Price of Sport works</h1>'
              '<p class="answer">Price of Sport divides what Premier League players and managers are paid by what they actually do on the pitch: '
              'minutes, goals, assists, saves, clean sheets and points. Here is where every number comes from and how it is worked out.</p></header>'
            + '<section class="method"><h2>' + ic("note", "h-ic") + 'Where the wages come from</h2>'
              '<p>Clubs do not publish salaries, so every wage on this site is a <strong>reported estimate</strong>: gross basic pay before tax, '
              'excluding bonuses, image rights and loan splits unless the source says otherwise. Each player page names its source. '
              f'We currently track {len(data["players"])} Premier League players:</p><ul>{src_list}</ul>'
              '<p>Where sources disagree we use the most recent 2026/27 figure. Manager salaries come from published reporting, mainly Football Whispers\' 2026/27 table.</p></section>'
            + '<section class="method"><h2>' + ic("clock", "h-ic") + 'Where the stats come from</h2>'
              f'<p>Minutes, goals, assists, saves, clean sheets, tackles and bonus points come from the official Fantasy Premier League API (Opta data). '
              f'The site rebuilds itself several times a day; this page was last generated on {built}, after gameweek {data["gameweek"]}. Only league matches count; cups and Europe do not.</p></section>'
            + '<section class="method"><h2>' + ic("receipt", "h-ic") + 'How the numbers are worked out</h2><ul>'
              '<li><strong>Paid so far</strong> <span class="formula">weekly wage ÷ 7 × days since the season\'s first deadline</span></li>'
              '<li><strong>Pay per minute played</strong> <span class="formula">paid so far ÷ league minutes played</span></li>'
              '<li><strong>Cost per goal, assist, save, clean sheet…</strong> <span class="formula">paid so far ÷ number of them</span></li>'
              '<li><strong>Match rating (4–10)</strong>: a player\'s FPL bonus points per 90 minutes, compared with every Premier League player in the same position with 270+ minutes. 6.5 is average.</li>'
              '<li><strong>Value score (0–100)</strong>: the average of how highly a player is rated and how cheap their minutes are, among tracked players.</li>'
              '<li><strong>Manager cost per point</strong> <span class="formula">salary paid during the spell ÷ league points won in it</span></li>'
              '<li><strong>Team of the week</strong>: 4-3-3 teams from each gameweek\'s match ratings; players need 60 minutes to be picked on merit.</li></ul></section>'
            + '<section class="method" id="checks"><h2>' + ic("tick", "h-ic") + 'How every wage is checked</h2><ul>'
              '<li><strong>A named source for every figure.</strong> Each player page names where its wage comes from and links to it. '
              'We only add or change a wage when a named source gives it with reasonable confidence.</li>'
              '<li><strong>No guessing.</strong> If no source reports a player\'s wage, he is left out rather than given an estimate of our own.</li>'
              '<li><strong>Sources we won\'t use.</strong> We don\'t take figures from sites whose terms forbid reuse, or from anonymous leaks.</li>'
              '<li><strong>Regular reviews.</strong> Every wage is re-checked against newer reporting every two months, and whenever a new contract or transfer is reported. '
              f'The last full review was in {e(WAGE_REVIEW)}.</li>'
              f'<li><strong>Contract write-ups.</strong> The most-searched players ({notes_count} so far) have a short write-up of how their current contract came about, '
              'with every claim sourced and the date it was last checked.</li></ul></section>'
            + '<section class="method" id="corrections"><h2>' + ic("sparkle", "h-ic") + 'Limitations and corrections</h2>'
              '<p>Wages are estimates and can be wrong; a contract change or a loan deal can move a player\'s figure. '
              'Real-world prices in the games (a pint, a house in Chelsea) are rounded 2026 UK figures for fun.</p>'
            + (f'<p>Spotted a wrong wage or a missing player? <a href="{e(CORRECTIONS_URL)}" rel="noopener">Send a correction</a> with a link to where the figure is reported. '
               'Every correction is checked against that source before anything on the site changes.</p>'
               if CORRECTIONS_URL else
               '<p>Spotted a wrong wage or a missing player? A corrections form is on its way. Every correction will be checked against a named source before anything on the site changes.</p>')
            + '</section>'
            + '<section class="method" id="who"><h2>' + ic("user", "h-ic") + 'Who runs Price of Sport</h2>'
              '<p>Price of Sport is an independent UK site. It isn\'t connected to any club, league, agent or betting company, and nobody pays to appear on it or to have a figure changed. '
              'It started in November 2026 to answer a simple question: what does a footballer\'s wage actually buy, minute by minute?</p></section>')
    qas = [("Are the wages on Price of Sport official?", "No. Clubs do not publish salaries, so every figure is a reported estimate from published sources, named on each player page."),
           ("How is pay per minute calculated?", "Pay so far this season (weekly wage ÷ 7 × days since the season started) divided by the league minutes a player has played."),
           ("How often is Price of Sport updated?", "Stats refresh from the Fantasy Premier League API several times a day. Wages are reviewed every two months and updated as soon as a new contract is reported."),
           ("How do I report a wrong wage?", "Send a correction with a link to where the figure is reported. It is checked against that source before anything changes." if CORRECTIONS_URL
            else "A corrections form is on its way. Corrections are checked against a named source before anything on the site changes."),
           ("Who runs Price of Sport?", "An independent UK site with no links to any club, league, agent or betting company. Nobody pays to appear on it or to have a figure changed.")]
    return page(assets, path="/about/", title="About Price of Sport: sources and methodology",
                description="Where Price of Sport's wage figures and stats come from, how pay per minute, cost per goal, ratings and value scores are calculated, and their limitations.",
                body=body + faq_html(qas), current="/about/", jsonld=[faq_ld(qas), crumbs_ld([("Home", "/"), ("About", "/about/")])])


# ---------- share cards ----------

def receipt_items(p):
    items = []
    if p["ppm"]:
        items.append(("1 x minute played", money(p["ppm"])))
    if p["pos"] == "GK":
        if p.get("saves"):
            items.append(("1 x save", compact(p["earned"] / p["saves"])))
        if p.get("cs"):
            items.append(("1 x clean sheet", compact(p["earned"] / p["cs"])))
    else:
        if p["goals"]:
            items.append(("1 x goal", compact(p["earned"] / p["goals"])))
        if p["assists"]:
            items.append(("1 x assist", compact(p["earned"] / p["assists"])))
    items.append(("1 x week", gbp(p["weekly"])))
    items.append(("Meal deal earned every", f"{4 / (p['weekly'] / 604800):.1f} sec"))
    return items[:6]


def receipt_html(path, name):
    return (f'<section><h2>{ic("receipt", "h-ic")}Share {e(name)}\'s receipt</h2>'
            f'<p class="lede">The bill, itemised. Save it and post it anywhere.</p>'
            f'<a href="{path}" download><img src="{path}" alt="Price of Sport receipt for {e(name)}" width="540" height="675" loading="lazy" '
            f'style="max-width:100%;height:auto;border-radius:8px;display:block"></a>'
            f'<a class="cta" href="{path}" download>{ic("receipt")}Download the receipt</a></section>')


def weekly_awards(data):
    """Square social cards for the latest gameweek: most overpaid and best value. Returns their paths."""
    gws = data.get("gameweeks") or []
    if not gws or not og.AVAILABLE:
        return {}
    g = gws[-1]
    by_id = {p["id"]: p for p in data["players"]}
    st = g["stats"]
    picks = {}
    for kind, badge, key in (("overpaid", "MOST OVERPAID", min), ("value", "BEST VALUE", max)):
        ids = [i for i in g["teams"].get(kind, []) if i in by_id and str(i) in st]
        if not ids:
            continue
        pid = key(ids, key=lambda i: st[str(i)]["v"])
        p, s_ = by_id[pid], st[str(pid)]
        per_min = p["weekly"] / max(1, s_["m"])
        path = f"/social/gameweek-{g['gw']}-{'most-overpaid' if kind == 'overpaid' else 'best-value'}.png"
        og.social(OUT / path.lstrip("/"), kicker=f"Premier League · gameweek {g['gw']}", name=p["display"], badge=badge,
                  big=money(per_min), big_label=f"per minute that week · rating {s_['r']:.1f}",
                  line=f"{p['club']} · {gbp(p['weekly'])} a week · {s_['m']} minutes", tint=CLUB_COLOURS.get(p["team"], "#D62F28"))
        picks[kind] = (path, p, s_)
    return picks


def make_cards(data, ranks):
    if not og.AVAILABLE:
        print("Pillow or fonts missing: share cards skipped", flush=True)
        return
    season, gw, players = data["season"], data["gameweek"], data["players"]
    C = lambda path, **kw: og.card(OUT / og_path(path).lstrip("/"), **kw)
    top = max(players, key=lambda p: p["weekly"])
    C("/", kicker=f"Premier League {season} · golf next", title="What sport really costs",
      big=f"£{top['weekly']:,}", big_label=f"a week: {top['display']}, the top earner", line="Pay per minute played, per goal and per point. Plus six games.")
    C("/about/", kicker="Sources and methodology", title="How Price of Sport works", line="Reported wages ÷ official FPL stats, explained.")
    C("/premier-league/", kicker=f"Premier League {season} · after gameweek {gw}", title="Pay per minute",
      line="Every player's wage divided by the minutes they actually play.")
    for p in players:
        og.receipt(OUT / "receipts" / "premier-league" / f"{p['slug']}.png", title=p["display"],
                   sub=f"{p['club']} · {season} · after GW{gw}", items=receipt_items(p),
                   total=("Paid so far", compact(p["earned"])), tint=CLUB_COLOURS.get(p["team"], "#D62F28"))
        C(f"/premier-league/players/{p['slug']}/", kicker=f"{p['club']} · {POS_WORD[p['pos']]} · {season}", title=f"{p['display']} salary",
          big=money(p["ppm"]) if p["ppm"] else compact(p["earned"]), big_label="per minute played" if p["ppm"] else "paid without a league minute",
          line=f"£{p['weekly']:,} a week · {p['minutes']:,} league minutes", tint=CLUB_COLOURS.get(p["team"], "#D62F28"))
    for team in ranks:
        squad, earned, minutes = club_stats(players, team)
        C(f"/premier-league/clubs/{slugify(CLUB_NAMES[team])}/", kicker=f"Premier League {season}", title=f"{CLUB_NAMES[team]} wages",
          big=money(earned / minutes) if minutes else "", big_label="per minute played",
          line=f"{compact(sum(p['weekly'] for p in squad))} a week across {len(squad)} tracked players", tint=CLUB_COLOURS.get(team, "#D62F28"))
    C("/premier-league/highest-paid-players/", kicker=f"Premier League {season}", title="Highest paid players", big=f"£{top['weekly']:,}",
      big_label=f"a week: {top['display']}", line="The top 20 Premier League earners, with pay per minute and per goal.")
    vbest = max((p for p in players if p.get("value") is not None), key=lambda p: (p["value"], -p["ppm"]))
    C("/premier-league/best-value-players/", kicker=f"Premier League {season}", title="Best value players", big=f"{vbest['value']}/100",
      big_label=f"value score: {vbest['display']}", line="Match rating against wages per minute. Plus the most overpaid.")
    C("/premier-league/games/", kicker="Free, no sign-up", title="Premier League quiz games", line="Guess the wage, higher or lower, spot the imposter and a daily challenge.")
    C("/premier-league/average-salary/", kicker=f"Premier League {season}", title="Average salary",
      line="What a typical Premier League player earns, by position and by club.")
    C("/premier-league/wages/", kicker=f"Premier League {season}", title="Premier League wages", big=f"£{top['weekly']:,}",
      big_label=f"a week: {top['display']}", line="Every player's salary, ranked, with pay per minute played.")
    mgr = sorted([m for m in (data.get("managers") or []) if m["current"] and m["annual"]], key=lambda m: -m["annual"])
    if mgr:
        C("/premier-league/manager-salaries/", kicker=f"Premier League {season}", title="Manager salaries", big=compact(mgr[0]["annual"]),
          big_label=f"a year: {mgr[0]['name']}", line="Every boss's salary and what they've cost per point won.")
    C("/premier-league/north-south-divide/", kicker=f"Premier League {season}", title="North v South", line="Who pays more per minute, who gets better value, and every big derby.")
    gws = data.get("gameweeks") or []
    for i, g in enumerate(gws):
        paths = [f"/premier-league/team-of-the-week/gameweek-{g['gw']}/"] + (["/premier-league/team-of-the-week/"] if i == len(gws) - 1 else [])
        for pth in paths:
            C(pth, kicker=f"Premier League {season} · gameweek {g['gw']}", title="Team of the week", line="Value XI, Overpaid XI and the best-paid players who didn't play.")
    top_th = take_home(top["weekly"] * 52)
    C("/premier-league/salary-after-tax/", kicker=f"Premier League {season}", title="Salary after tax", big=f"£{round(top_th['net'] / 52, -3):,.0f}",
      big_label=f"a week take-home: {top['display']}", line="What players keep after income tax and National Insurance.")
    C("/premier-league/transfers/january-2027/", kicker=f"Premier League {season}", title="January transfers",
      line="Every deal, the fee and the reported wage. Sourced, not rumoured.")
    if data.get("history"):
        X = season_xis(data)
        C("/premier-league/team-of-the-season/", kicker=f"Premier League {season} · after gameweek {gw}", title="Team of the season",
          big=compact(sum(p["weekly"] for p in X["value"])), big_label="a week: the whole Value XI",
          line="Value XI, Overpaid XI, Paid to watch XI and the best and worst value managers.")
    games = {"daily": ("Daily challenge", "Five rounds, same for everyone, new every day."), "draft": ("Wage-cap draft", "Build an XI under a £1m-a-week cap."),
             "season-simulator": ("Season simulator", "Win the league on the cheap. Or go down in style."),
             "daily-season": ("Daily season", "One draw a day. Same shortlists for everyone."),
             "guess-the-wage": ("Guess the wage", "Read the stats. Guess the weekly wage."), "imposter": ("Who's the imposter?", "Three earn the same. One is miles off."),
             "higher-or-lower": ("Higher or lower", "Who's paid more per minute played?"), "what-costs-more": ("What costs more?", "A Haaland goal or a house in Chelsea?")}
    for slug, (t, l) in games.items():
        C(f"/premier-league/{slug}/", kicker="Premier League game", title=t, line=l)


# ---------- write everything ----------

def write_favicon_ico(path):
    """favicon.ico for browsers and search results that don't use the SVG icon (Google shows it beside results)."""
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        return
    img = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, 63, 63], radius=14, fill=(20, 33, 61))
    d.polygon([(14, 30), (31, 13), (49, 13), (49, 31), (32, 48), (26, 48), (14, 36)], fill=(214, 47, 40))
    d.ellipse([37, 17, 45, 25], fill=(20, 33, 61))
    path.parent.mkdir(parents=True, exist_ok=True)
    img.save(path, sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(text, encoding="utf-8")
    tmp.replace(path)


def render(data=None):
    data = json.loads((HERE / "data.json").read_text(encoding="utf-8")) if data is None else json.loads(json.dumps(data))
    enrich(data)
    notes_file = HERE / "player_notes.json"
    data["_notes"] = json.loads(notes_file.read_text(encoding="utf-8")) if notes_file.exists() else {}
    assets = shared_assets()
    players = data["players"]

    per_min = {}
    for team in CLUB_NAMES:
        squad, earned, minutes = club_stats(players, team)
        if squad and minutes:
            per_min[team] = earned / minutes
    ranks = {t: i + 1 for i, t in enumerate(sorted(per_min, key=lambda t: -per_min[t]))}

    OUT.mkdir(exist_ok=True)
    PL = OUT / "premier-league"
    for legacy in LEGACY_DIRS:  # folders from the old flat layout; old URLs now redirect (see server.py)
        if (OUT / legacy).is_dir():
            shutil.rmtree(OUT / legacy, ignore_errors=True)
    if (OUT / "data.json").exists():
        (OUT / "data.json").unlink()
    write(PL / "index.html", brand_static((HERE / "index.html").read_text(encoding="utf-8"), "/premier-league/"))
    PL.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(HERE / "data.json", PL / "data.json.tmp"); (PL / "data.json.tmp").replace(PL / "data.json")
    write(OUT / "favicon.svg", FAVICON)
    write_favicon_ico(OUT / "favicon.ico")
    urls = ["/", "/premier-league/", "/about/"]
    for src, slug in GAMES:
        if (HERE / src).exists():
            write(PL / slug / "index.html", brand_static((HERE / src).read_text(encoding="utf-8"), f"/premier-league/{slug}/"))
            urls.append(f"/premier-league/{slug}/")
    if (HERE / "season.html").exists():  # the daily season is the same game with one draw a day
        write(PL / "daily-season" / "index.html", brand_static(daily_season((HERE / "season.html").read_text(encoding="utf-8")), "/premier-league/daily-season/"))
        urls.append("/premier-league/daily-season/")

    write(OUT / "index.html", render_home(assets, data, ranks))
    write(OUT / "about" / "index.html", render_about(assets, data))
    write(OUT / "404.html", render_404(assets))
    urls.append("/premier-league/wages/")
    write(PL / "wages" / "index.html", render_hub(assets, data, ranks))
    urls.append("/premier-league/highest-paid-players/")
    write(PL / "highest-paid-players" / "index.html", render_highest_paid(assets, data))
    write(PL / "average-salary" / "index.html", render_average(assets, data))
    write(PL / "games" / "index.html", render_games(assets, data))
    golfer = None
    try:
        import golf_pages
        gd = golf_pages.load()
        if gd:
            best = max((g for g in golf_pages.current_players(gd) if g["money"]), key=lambda g: g["money"])
            golfer = {"n": best["name"], "s": best["slug"], "ps": round(best["per_shot"] / golf_pages.USD_PER_GBP, 2)}
    except Exception:
        golfer = None
    write(OUT / "salary-calculator" / "index.html", render_calculator(assets, data, golfer))
    urls.append("/salary-calculator/")
    write(PL / "best-value-players" / "index.html", render_value(assets, data))
    write(PL / "paid-to-watch" / "index.html", render_paid_to_watch(assets, data))
    urls.append("/premier-league/paid-to-watch/")
    urls += ["/premier-league/average-salary/", "/premier-league/games/", "/premier-league/best-value-players/"]
    write(OUT / "llms.txt", llms_txt(data))
    for team in ranks:
        write(PL / "clubs" / slugify(CLUB_NAMES[team]) / "index.html", render_club(assets, data, team, ranks))
        urls.append(f"/premier-league/clubs/{slugify(CLUB_NAMES[team])}/")
    live = set()
    for p in players:
        write(PL / "players" / p["slug"] / "index.html", render_player(assets, data, p))
        urls.append(f"/premier-league/players/{p['slug']}/")
        live.add(p["slug"])
    for old in (PL / "players").iterdir():  # remove pages for players who have left
        if old.is_dir() and old.name not in live:
            shutil.rmtree(old, ignore_errors=True)
    if data.get("managers"):
        write(PL / "manager-salaries" / "index.html", render_managers(assets, data))
        urls.append("/premier-league/manager-salaries/")
    write(PL / "north-south-divide" / "index.html", render_divide(assets, data))
    urls.append("/premier-league/north-south-divide/")
    gws = data.get("gameweeks") or []
    if gws:
        data["_awards"] = weekly_awards(data)
        write(PL / "team-of-the-week" / "index.html", render_xi(assets, data, gws[-1], latest=True))
        urls.append("/premier-league/team-of-the-week/")
        for g in gws:
            write(PL / "team-of-the-week" / f"gameweek-{g['gw']}" / "index.html", render_xi(assets, data, g, latest=False))
            urls.append(f"/premier-league/team-of-the-week/gameweek-{g['gw']}/")
    write(PL / "salary-after-tax" / "index.html", render_after_tax(assets, data))
    urls.append("/premier-league/salary-after-tax/")
    write(PL / "transfers" / WINDOW["slug"] / "index.html", render_transfers(assets, data))
    urls.append(f"/premier-league/transfers/{WINDOW['slug']}/")
    if data.get("history"):
        past = [a for a in archived_seasons() if a["season"] != data["season"]]
        write(PL / "team-of-the-season" / "index.html", render_season_xi(assets, data, past=[a["season"] for a in past]))
        urls.append("/premier-league/team-of-the-season/")
        live_slugs, live_clubs = {p["slug"] for p in data["players"]}, {p["club_slug"] for p in data["players"]}
        for a in past:
            pth = f"/premier-league/team-of-the-season/{season_slug(a['season'])}/"
            html = render_season_xi(assets, a, archived=True, past=[x["season"] for x in past])
            write(PL / "team-of-the-season" / season_slug(a["season"]) / "index.html", unlink_missing(html, live_slugs, live_clubs))
            urls.append(pth)

    make_cards(data, ranks)

    write(OUT / "feed.xml", rss(data))
    import golf_pages  # imports this module, so load it late
    golf_dates = golf_pages.render(assets, OUT, players)
    urls += list(golf_dates)
    lastmod = page_dates(data, urls)
    lastmod.update(golf_dates)
    write(OUT / "sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join(f"  <url><loc>{e(SITE_URL + u)}</loc><lastmod>{lastmod[u]}</lastmod></url>\n" for u in urls) + "</urlset>\n")
    write(OUT / "robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")
    write(OUT / f"{INDEXNOW_KEY}.txt", INDEXNOW_KEY)
    print(f"Rendered {len(urls)} pages into {OUT.name}/", flush=True)
    return lastmod


def page_dates(data, urls):
    """When each page's numbers last really changed, for the sitemap.

    Stamping every page with the build date (several times a day) teaches Google to ignore the dates. Instead player and
    club pages change when that club last finished a match, a gameweek page when that gameweek ended, and the league-wide
    pages when the latest match finished. Older data.json files without these dates fall back to the build date.
    """
    gw_dates = data.get("gameweek_dates") or {}
    teams = data.get("team_dates") or {}
    latest = max(list(teams.values()) + list(gw_dates.values()), default=data["built_at"][:10])
    player_date = {p["slug"]: teams.get(p["team"], latest) for p in data["players"]}
    club_date = {slugify(CLUB_NAMES[t]): d for t, d in teams.items() if t in CLUB_NAMES}
    out = {}
    for u in urls:
        m = re.match(r"/premier-league/(players|clubs|team-of-the-week)/([^/]+)/$", u)
        if m and m.group(1) == "players":
            out[u] = player_date.get(m.group(2), latest)
        elif m and m.group(1) == "clubs":
            out[u] = club_date.get(m.group(2), latest)
        elif m and m.group(2).startswith("gameweek-"):
            out[u] = gw_dates.get(m.group(2)[9:], latest)
        else:
            out[u] = latest
    return out


if __name__ == "__main__":
    render()
