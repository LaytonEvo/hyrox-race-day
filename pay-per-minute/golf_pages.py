"""Golf pages for Price of Sport: prize money per shot, per hole, per round and per minute at the men's majors.

Data: golf/majors.json, built by golf_data.py from each major's published final leaderboard (scores and official
payouts). Prize money is paid in US dollars; pounds are shown at a fixed, labelled rate.

The "fun" numbers (balls, gloves, caddie's cut, distance walked) are estimates from stated assumptions, shown as such.
"""
import datetime, json, re

import og
import site_pages as S
from site_pages import e, ic

GOLF = S.HERE / "golf" / "majors.json"
USD_PER_GBP = 1.32  # mid-November 2026 mid-market rate
RATE_NOTE = "Pounds converted at $1.32 to £1 (mid-November 2026 rate)."
TINT = "#1F6F43"  # golf green for share cards

# Assumptions behind the estimates, shown on every page that uses them.
MIN_PER_ROUND = 285          # about 4 hours 45 minutes for a tour round
WALK_FACTOR = 1.4            # walking distance vs the course's official yardage (tee walks, zig-zags)
BALLS_PER_ROUND = 6          # tour pros typically switch to a new ball every few holes
BALL_GBP = 4.60              # a premium tour ball at about £55 a dozen
GLOVES_PER_ROUND = 1
GLOVE_GBP = 25.0
CADDIE = [(1, 0.10), (10, 0.07), (999, 0.05)]  # typical caddie share: 10% for a win, 7% for a top 10, 5% otherwise
# Paying their own way: rough, clearly labelled estimates (all USD).
REGION = {**{c: "na" for c in ("USA", "CAN", "MEX")},
          **{c: "eu" for c in ("ENG", "SCO", "WAL", "NIR", "IRL", "SWE", "ESP", "DNK", "NOR", "DEU", "AUT", "BEL", "FIN", "FRA", "ITA", "NLD", "POL")},
          **{c: "oc" for c in ("AUS", "NZL")}, **{c: "as" for c in ("JPN", "KOR", "CHN", "PHL", "THA", "IND", "TWN")},
          **{c: "af" for c in ("ZAF", "ZIM")}, **{c: "sa" for c in ("CHL", "COL", "VEN", "ARG", "PAR", "BRA")}}
FARE = {  # typical economy return fare from a player's home region to a venue region
    "na": {"us": 450, "uk": 1000}, "eu": {"us": 750, "uk": 250}, "oc": {"us": 1800, "uk": 1700},
    "as": {"us": 1300, "uk": 1000}, "af": {"us": 1400, "uk": 900}, "sa": {"us": 900, "uk": 1200}}
VENUE = {  # venue region and a typical hotel night during the event week (major weeks push prices up)
    "masters": ("us", 600, "Augusta"), "pga-championship": ("us", 350, "Philadelphia"),
    "us-open": ("us", 700, "the Hamptons"), "the-open": ("uk", 330, "Southport")}
NIGHTS = 7
PIMENTO = 1.50  # Augusta National's pimento cheese sandwich, famously priced at $1.50
KIT = [("Driver", 549), ("Fairway wood", 329), ("Hybrid", 279), ("Irons, 4 to PW", 1399), ("Three wedges", 537),
       ("Putter", 399), ("Tour bag", 349), ("Shoes", 180)]  # retail, GBP
KIT_GBP = sum(v for _, v in KIT)
COSTS_NOTE = ("Flights are a typical economy return from the player's home country; hotels are a typical room for the week "
              f"({NIGHTS} nights) at event-week prices; kit is a full bag at UK retail prices. Tour pros usually get kit free and travel far better. All estimates.")


def shots_txt(x):
    return "less than one shot" if x < 1 else f"{round(x)} shot{'s' if round(x) != 1 else ''}"


def week_cost(ev, country):
    region, night, _ = VENUE.get(ev["key"], ("us", 400, ""))
    fare = FARE.get(REGION.get(country, "na"), FARE["na"])[region]
    return fare, night * NIGHTS


ASSUMPTIONS = ("Estimates assume a tour round takes about 4 hours 45 minutes, players walk about 1.4 times the course's yardage, "
               f"use {BALLS_PER_ROUND} balls a round at about £{BALL_GBP:.2f} each and a new £{GLOVE_GBP:.0f} glove each round, and that "
               "caddies take the customary share of prize money: about 10% for a win, 7% for a top 10 and 5% otherwise. Real deals vary.")


def usd(v):
    return f"${v:,.0f}" if v >= 100 else f"${v:,.2f}"


def usd_c(v):
    if v >= 1e6:
        return f"${v / 1e6:.2f}".rstrip("0").rstrip(".") + "m"
    if v >= 1e3:
        return f"${int(v / 1e3 + 0.5):,}k"
    return f"${v:,.0f}"


def gbp_of(v):
    return S.compact(v / USD_PER_GBP) if v >= 1000 else S.money(v / USD_PER_GBP)


def place_num(p):
    return int(re.sub(r"\D", "", p) or 999)


def par_txt(p):
    v = p.get("to_par")
    return "" if v is None else " (E)" if v == 0 else f" ({v:+d})".replace("-", "−")


def caddie_share(place):
    n = place_num(place)
    return next(share for top, share in CADDIE if n <= top)


ORDER = [("masters",), ("pga-championship",), ("us-open",), ("the-open",)]


def load():
    if not GOLF.exists():
        return None
    data = json.loads(GOLF.read_text(encoding="utf-8"))
    data["events"].sort(key=lambda ev: (ev["year"], [k for k, *_ in ORDER].index(ev["key"]) if ev["key"] in [k for k, *_ in ORDER] else 9))
    latest_of = {}
    for ev in data["events"]:
        latest_of[ev["key"]] = max(latest_of.get(ev["key"], 0), ev["year"])
    for ev in data["events"]:
        ev["slug"] = ev["key"]
        ev["short"] = ev["name"][4:] if ev["name"].startswith("The ") else ev["name"]  # "the 2026 Masters", not "the 2026 The Masters"
        # The latest year of each major lives at the main URL; earlier years move to /<year>/ beneath it.
        ev["path"] = f"/golf/{ev['key']}/prize-money/" + ("" if ev["year"] == latest_of[ev["key"]] else f"{ev['year']}/")
        ev["miles_per_round"] = ev["yardage"] * WALK_FACTOR / 1760 if ev["yardage"] else 0
        for p in ev["players"]:
            p["slug"] = S.slugify(p["name"])
            p["holes"] = 18 * len(p["rounds"])
            p["per_shot"] = p["money"] / p["total"] if p["money"] else 0
            p["per_hole"] = p["money"] / p["holes"] if p["money"] else 0
            p["per_round"] = p["money"] / len(p["rounds"]) if p["money"] else 0
            p["per_min"] = p["money"] / (len(p["rounds"]) * MIN_PER_ROUND) if p["money"] else 0
            p["to_par"] = p["total"] - ev["par"] * len(p["rounds"]) if ev["par"] else None
    import csv
    birdies = {}
    for bfile in sorted((S.HERE / "golf").glob("birdies_*.csv")):
        year = int(bfile.stem.split("_")[1])
        birdies.update({(year, r["major"], r["player"]): r for r in csv.DictReader(open(bfile, encoding="utf-8"))})
    for ev in data["events"]:
        for p in ev["players"]:
            b = birdies.get((ev["year"], ev["key"], p["name"]))
            if b and p["money"]:
                p["birdies"] = {"n": int(b["birdies"]), "eagles": int(b["eagles"] or 0), "source": b["source_name"], "url": b["source_url"],
                                "per": p["money"] / int(b["birdies"])}
    # Golfer pages show each golfer's most recent year of majors.
    players = {}
    for ev in sorted(data["events"], key=lambda ev: -ev["year"]):
        for p in ev["players"]:
            g = players.setdefault(p["slug"], {"slug": p["slug"], "name": p["name"], "year": ev["year"], "results": []})
            if g["year"] == ev["year"]:
                g["results"].append((ev, p))
    for g in players.values():
        g["results"].sort(key=lambda r: data["events"].index(r[0]))
    for g in players.values():
        g["money"] = sum(p["money"] for _, p in g["results"])
        g["shots"] = sum(p["total"] for _, p in g["results"])
        g["rounds"] = sum(len(p["rounds"]) for _, p in g["results"])
        g["holes"] = g["rounds"] * 18
        g["miles"] = sum(ev["miles_per_round"] * len(p["rounds"]) for ev, p in g["results"])
        g["per_shot"] = g["money"] / g["shots"] if g["shots"] else 0
    data["players"] = players
    data["year"] = max(ev["year"] for ev in data["events"])
    data["current"] = [ev for ev in data["events"] if ev["year"] == data["year"]]
    return data


def shot_prices(ev):
    """Money between consecutive scores: what one shot was worth at each point of the leaderboard."""
    groups = []
    for p in ev["players"]:
        if p["amateur"]:
            continue
        if not groups or groups[-1]["total"] != p["total"]:
            groups.append({"total": p["total"], "money": p["money"], "names": [p["name"]], "place": p["place"]})
        else:
            groups[-1]["names"].append(p["name"])
    out = []
    for a, b in zip(groups, groups[1:]):
        strokes = b["total"] - a["total"]
        if strokes > 0 and a["money"] > b["money"]:
            out.append({"a": a, "b": b, "strokes": strokes, "worth": (a["money"] - b["money"]) / strokes})
    return out


def current_players(data):
    return [g for g in data["players"].values() if g["year"] == data["year"]]


def glink(p):
    return f'<a href="/golf/players/{p["slug"]}/">{e(p["name"])}</a>'


def stat_tiles(items):
    return '<div class="tiles">' + "".join(
        f'<div class="tile"><span class="label">{ic(i)}{e(l)}</span><b>{e(v)}</b><small>{e(s)}</small></div>' for i, l, v, s in items) + "</div>"


def golf_crumbs(*extra):
    return [("Home", "/"), ("Golf", "/golf/")] + list(extra)


def birdie_html(ev):
    ps = [p for p in ev["players"] if p.get("birdies")]
    if not ps:
        return ""
    rows = "".join(f"<tr><td>{glink(p)}</td><td>{e(p['place'])}</td><td class='n'>{p['birdies']['n']}</td><td class='n'>{usd(p['money'])}</td>"
                   f"<td class='n ppm'>{usd(p['birdies']['per'])}</td></tr>" for p in ps)
    srcs = sorted({(p["birdies"]["source"], p["birdies"]["url"]) for p in ps})
    return (f'<section><h2>{ic("star", "h-ic")}Cost per birdie</h2><p class="lede">Prize money divided by birdies made over all four rounds, for the players whose totals have been published.</p>'
            "<div class='tscroll'><table class='wtable'><thead><tr><th>Player</th><th>Pos</th><th class='n'>Birdies</th><th class='n'>Prize money</th><th class='n'>Per birdie</th></tr></thead>"
            f"<tbody>{rows}</tbody></table></div><p class='source'>Birdie counts: "
            + " · ".join(f'<a href="{e(u)}" rel="nofollow noopener">{e(n)}</a>' for n, u in srcs) + ".</p></section>")


def eagle_txt(t):
    return f" + {t['eagles']} eagle{'s' if t['eagles'] > 1 else ''}" if t["eagles"] else ""


def sunday_html(ev):
    """Final-round birdies for the leaders, and what each shot saved was worth at their finishing spot."""
    cards = [p for p in ev["players"] if p.get("final_round") and p["money"]]
    if not cards:
        return ""
    worth = {x["a"]["total"]: x["worth"] for x in shot_prices(ev)}
    rows, best = [], None
    for p in cards:
        t = p["final_round"]
        w = worth.get(p["total"], 0)
        gained = (t["birdies"] + 2 * t["eagles"]) * w
        rows.append(f"<tr><td>{glink(p)}</td><td class='n'>{t['birdies']}{eagle_txt(t)}</td>"
                    f"<td class='n opt'>{t['bogeys'] + t['doubles'] + t.get('worse', 0)}</td><td class='n'>{p['rounds'][3]}</td>"
                    f"<td class='n ppm'>{usd(w) if w else '–'}</td></tr>")
        if w and (best is None or w > best[1]):
            best = (p, w)
    lede = ("How the leaders played the last 18 holes, and what one shot was worth at the score each finished on: "
            "every birdie on Sunday was worth about that much in prize money.")
    if best:
        lede += f" The most valuable Sunday birdies belonged to {e(best[0]['name'])}: about <strong>{usd(best[1])}</strong> each."
    return (f'<section><h2>{ic("star", "h-ic")}Sunday\'s birdies: what each one was worth</h2><p class="lede">{lede}</p>'
            "<div class='tscroll'><table class='wtable'><thead><tr><th>Player</th><th class='n'>Birdies</th><th class='n opt'>Bogeys+</th>"
            f"<th class='n'>Round</th><th class='n'>One shot worth</th></tr></thead><tbody>{''.join(rows)}</tbody></table></div>"
            "<p class='source'>From the published final-round scorecard (leaders only). Cumulative scores were checked against each round total.</p></section>")


# ---------- a major's prize money page ----------

def render_event(assets, data, ev):
    ps = ev["players"]
    win = ps[0]
    pros = [p for p in ps if not p["amateur"]]
    prices = shot_prices(ev)
    top_gap = prices[0] if prices else None
    paid = sum(p["money"] for p in ps)
    search_name = {"us-open": "US Open golf", "the-open": "The Open"}.get(ev["key"], ev["short"])
    title_name = f"{search_name} prize money {ev['year']}"
    answer = (f"The {e(ev['year'])} {e(ev['short'])} paid <strong>{usd(paid)}</strong> to the {len(pros)} professionals who made the cut. "
              f"{glink(win)} won <strong>{usd(win['money'])}</strong> (about {gbp_of(win['money'])}) for {win['total']} shots: "
              f"<strong>{usd(win['per_shot'])} a shot</strong>, or {usd(win['per_hole'])} for every hole he played.")
    if top_gap:
        answer += (f" One shot between first and second was worth {usd(top_gap['worth'])}.")
    if win.get("birdies"):
        answer += (f" He made {win['birdies']['n']} birdies, so each one came with <strong>{usd(win['birdies']['per'])}</strong> of prize money.")
    tiles = stat_tiles([
        ("trophy", "Winner's share", usd_c(win["money"]), f"{win['name']}, {gbp_of(win['money'])}"),
        ("ball", "Winner per shot", usd(win["per_shot"]), f"{win['total']} shots, {gbp_of(win['per_shot'])}"),
        ("clock", "Winner per minute", usd(win["per_min"]), f"about {round(len(win['rounds']) * MIN_PER_ROUND / 60)} hours on the course"),
        ("coins", "Paid out", usd_c(paid), f"to {len(pros)} players who made the cut"),
    ])
    head = ("<tr><th>Pos</th><th>Player</th><th class='n'>Score</th><th class='n'>Prize money</th>"
            "<th class='n'>Per shot</th><th class='n opt'>Per hole</th><th class='n opt'>In pounds</th></tr>")
    body = "".join(
        f"<tr><td>{e(p['place'])}</td><td>{glink(p)}{' <small>(amateur)</small>' if p['amateur'] else ''}</td>"
        f"<td class='n'>{p['total']}{par_txt(p)}</td>"
        f"<td class='n'>{usd(p['money']) if p['money'] else '–'}</td><td class='n ppm'>{usd(p['per_shot']) if p['money'] else '–'}</td>"
        f"<td class='n opt'>{usd(p['per_hole']) if p['money'] else '–'}</td><td class='n opt'>{gbp_of(p['money']) if p['money'] else '–'}</td></tr>"
        for p in ps)
    table = f"<div class='tscroll'><table class='wtable'><thead>{head}</thead><tbody>{body}</tbody></table></div>"
    price_rows = "".join(
        f"<tr><td>{e(x['a']['place'])} ({x['a']['total']}) v {e(x['b']['place'])} ({x['b']['total']})</td>"
        f"<td class='n ppm'>{usd(x['worth'])}</td></tr>" for x in prices[:8])
    price_html = ""
    if prices:
        price_html = (f'<section><h2>{ic("ball", "h-ic")}The price of one shot</h2>'
                      f"<p class='lede'>How much more each finishing score paid than the next one down. At the top, a single stroke was worth "
                      f"{usd(prices[0]['worth'])}: that's what {e(prices[0]['b']['names'][0])} lost by one shot.</p>"
                      "<div class='tscroll'><table class='wtable'><thead><tr><th>Places (score)</th><th class='n'>One shot worth</th></tr></thead>"
                      f"<tbody>{price_rows}</tbody></table></div></section>")
    miles = ev["miles_per_round"] * len(win["rounds"])
    course = (f'<section><h2>{ic("compass", "h-ic")}The course</h2><p class="lede">{e(ev["course"])}, {e(ev["location"])}: par {ev["par"]}, '
              f"{ev['yardage']:,} yards. Over four rounds a player walks roughly {miles:.0f} miles, so {e(win['name'])} earned about "
              f"{usd(win['money'] / miles)} for every mile he walked.</p></section>") if ev["yardage"] else ""
    region, night, town = VENUE.get(ev["key"], ("us", 400, ""))
    fare_home, hotel = week_cost(ev, win["country"])
    week = fare_home + hotel
    cheapest = min(pros, key=lambda p: p["money"])
    cost_html = (f'<section><h2>{ic("house", "h-ic")}If they paid their own way</h2>'
                 f"<p class='lede'>A week in {e(town)} at {e(ev['name'].replace('The ', ''))}-week prices: about {usd(night)} a night for {NIGHTS} nights ({usd(hotel)}), plus an economy flight. "
                 f"For {e(win['name'])}, flying from home, that's about <strong>{usd(week)}</strong>, which his prize money covered in "
                 f"<strong>{shots_txt(week / win['per_shot'])}</strong>. "
                 f"Even last place, {e(cheapest['name'])}, cleared it in {max(1, round(sum(week_cost(ev, cheapest['country'])) / cheapest['per_shot']))} shots. "
                 f"A player who missed the cut went home with no prize money and a bill of roughly {usd_c(FARE['na'][region] + hotel)} to {usd_c(FARE['oc'][region] + hotel)}.</p>"
                 f"<p class='source'>{e(COSTS_NOTE)}</p></section>")
    if ev["key"] == "masters":
        cost_html += (f'<section><h2>{ic("sandwich", "h-ic")}The pimento cheese index</h2><p class="lede">Augusta\'s famous pimento cheese sandwich costs '
                      f"{usd(PIMENTO)}. {e(win['name'])}'s winnings would buy <strong>{win['money'] / PIMENTO:,.0f}</strong> of them, and each of his shots was worth "
                      f"<strong>{win['per_shot'] / PIMENTO:,.0f} sandwiches</strong>. Last place, {e(pros[-1]['name'])}, still earned {pros[-1]['per_shot'] / PIMENTO:,.0f} "
                      "sandwiches a shot.</p></section>")
    qas = [(f"How much does the {ev['short']} winner get?",
            f"In {ev['year']} the winner, {e(win['name'])}, took {usd(win['money'])} of a {usd(ev['purse'])} purse, about {gbp_of(win['money'])}."),
           (f"How much did the winner of the {ev['year']} {ev['short']} get?",
            f"{e(win['name'])} won {usd(win['money'])} (about {gbp_of(win['money'])}), which works out at {usd(win['per_shot'])} for each of his {win['total']} shots."),
           (f"What was the total prize money at the {ev['year']} {ev['short']}?",
            f"The advertised purse was {usd(ev['purse'])}. The payouts to players who made the cut listed here add up to {usd(paid)}."),
           (f"How much did last place get at the {ev['year']} {ev['short']}?",
            f"The lowest-placed professional who made the cut, {e(pros[-1]['name'])}, earned {usd(pros[-1]['money'])}: {usd(pros[-1]['per_shot'])} a shot."),
           ("Do amateurs get prize money?",
            "No. Amateurs can't accept prize money; at the US Open the USGA can cover their expenses instead."),
           ("Where do these figures come from?",
            f"The final leaderboard and official payouts as published for the tournament (<a href='{e(ev['source'])}' rel='nofollow noopener'>source</a>). {RATE_NOTE}")]
    crumbs = golf_crumbs((title_name, ev["path"]))
    others = "".join(f'<a href="{o["path"]}">{ic("trophy")}{e(o["name"])} {o["year"]}</a>' for o in data["events"] if o is not ev)
    body = (S.crumbs_html(crumbs)
            + f'<header class="ph"><div class="meta"><span>Golf</span><span>{e(ev["dates"])}</span><span>{e(ev["course"])}</span></div>'
            + f"<h1>{e(title_name)}</h1><p class='answer'>{answer}</p></header>" + tiles
            + f'<section><h2>{ic("list", "h-ic")}Every payout, per shot and per hole</h2>{table}</section>'
            + price_html + birdie_html(ev) + sunday_html(ev) + course + cost_html + S.faq_html(qas)
            + f'<section><h2>{ic("trophy", "h-ic")}The other majors</h2><div class="chips">{others}</div></section>'
            + f"<p class='source'>{ic('note')} Scores and payouts: <a href='{e(ev['source'])}' rel='nofollow noopener'>published final leaderboard</a>. {RATE_NOTE}</p>")
    title = S.with_brand(f"{search_name} prize money {ev['year']}: every payout per shot")
    desc = (f"{ev['name']} {ev['year']} prize money: {win['name']} won {usd(win['money'])}, {usd(win['per_shot'])} a shot. "
            f"Every player's payout per shot and per hole, and what one shot was worth.")
    event_ld = {"@context": "https://schema.org", "@type": "SportsEvent", "name": f"{ev['year']} {ev['short']}", "sport": "Golf",
                "endDate": end_date(ev), "eventStatus": "https://schema.org/EventScheduled",
                "location": {"@type": "Place", "name": ev["course"], "address": ev["location"]},
                "competitor": [{"@type": "Person", "name": p["name"]} for p in ps[:10]], "url": S.SITE_URL + ev["path"]}
    ld = [event_ld, S.itemlist_ld(title_name, [(p["name"], f"/golf/players/{p['slug']}/") for p in ps[:20]]), S.faq_ld(qas), S.crumbs_ld(crumbs)]
    return S.page(assets, path=ev["path"], title=title, description=desc, body=body, current="/golf/", jsonld=ld)


# ---------- a golfer's page ----------

def render_golfer(assets, data, g):
    name = g["name"]
    rows = "".join(
        f"<tr><td><a href='{ev['path']}'>{e(ev['name'])}</a></td><td>{e(p['place'])}</td><td class='n'>{p['total']}</td>"
        f"<td class='n'>{usd(p['money']) if p['money'] else '–'}</td><td class='n ppm'>{usd(p['per_shot']) if p['money'] else '–'}</td></tr>"
        for ev, p in g["results"])
    table = ("<div class='tscroll'><table class='wtable'><thead><tr><th>Major</th><th>Pos</th><th class='n'>Shots</th>"
             f"<th class='n'>Prize money</th><th class='n'>Per shot</th></tr></thead><tbody>{rows}</tbody></table></div>")
    n = len(g["results"])
    amateur = all(p["amateur"] for _, p in g["results"])
    year = g["results"][0][0]["year"]
    if amateur or not g["money"]:
        answer = f"{e(name)} played {n} major{'s' if n != 1 else ''} to the finish in {year} as an amateur, so took home no prize money."
    else:
        answer = (f"{e(name)} earned <strong>{usd(g['money'])}</strong> (about {gbp_of(g['money'])}) from {n} major{'s' if n != 1 else ''} in {year}. "
                  f"Over {g['shots']:,} shots that's <strong>{usd(g['per_shot'])} a shot</strong>, or {usd(g['money'] / g['holes'])} a hole.")
    est = []
    if g["money"]:
        caddie = sum(p["money"] * caddie_share(p["place"]) for _, p in g["results"])
        minutes = g["rounds"] * MIN_PER_ROUND
        est = [("Per minute on the course", usd(g["money"] / minutes), f"over about {round(minutes / 60)} hours of golf"),
               ("Per round", usd(g["money"] / g["rounds"]), f"{g['rounds']} rounds"),
               ("Per mile walked", usd(g["money"] / g["miles"]) if g["miles"] else "–", f"about {g['miles']:.0f} miles"),
               ("Caddie's cut", usd(caddie), "at the customary share")]
    balls = g["rounds"] * BALLS_PER_ROUND
    fun = [("ball", f"About <strong>{balls} balls</strong> used across those rounds, worth about £{balls * BALL_GBP:,.0f}."),
           ("glove", f"About <strong>{g['rounds'] * GLOVES_PER_ROUND} gloves</strong>, about £{g['rounds'] * GLOVES_PER_ROUND * GLOVE_GBP:,.0f}.")]
    if g["money"]:
        balls_bought = g["money"] / USD_PER_GBP / BALL_GBP
        fun.append(("coins", f"The prize money would buy about <strong>{balls_bought:,.0f} premium golf balls</strong>."))
        pl = [p for p in (data.get("_pl") or []) if p.get("ppm")]
        if pl:
            gpm = g["money"] / USD_PER_GBP / (g["rounds"] * MIN_PER_ROUND)
            near = min(pl, key=lambda p: abs(p["ppm"] - gpm))
            fun.append(("clock", f"At about {S.money(gpm)} a minute on the course, he earns at a similar rate per minute to "
                                 f"<a href='/premier-league/players/{near['slug']}/'>{e(near['display'])}</a> on the pitch ({S.money(near['ppm'])} a Premier League minute)."))
    trips = [(ev, *week_cost(ev, p["country"])) for ev, p in g["results"]]
    travel = sum(f + h for _, f, h in trips)
    kit_usd = KIT_GBP * USD_PER_GBP
    own_rows = "".join(f"<tr><td>{e(ev['name'])}</td><td class='n'>{usd(f)}</td><td class='n'>{usd(h)}</td><td class='n'>{usd(f + h)}</td></tr>" for ev, f, h in trips)
    own_html = (f'<section><h2>{ic("house", "h-ic")}If he paid his own way</h2>'
                "<div class='tscroll'><table class='wtable'><thead><tr><th>Major</th><th class='n'>Flight</th><th class='n'>Hotel</th><th class='n'>Week</th></tr></thead>"
                f"<tbody>{own_rows}</tbody></table></div><p class='lede'>Flights and hotels for his {n} major{'s' if n != 1 else ''} come to about <strong>{usd(travel)}</strong>, "
                f"and a full bag of kit at retail prices about {usd(kit_usd)} (£{KIT_GBP:,})."
                + (f" His prize money covered the lot in about <strong>{max(1, round((travel + kit_usd) / g['per_shot']))} shots</strong>." if g["money"] else "")
                + f"</p><p class='source'>{e(COSTS_NOTE)}</p></section>")
    fun_html = own_html + ('<section><h2>' + ic("sparkle", "h-ic") + 'In numbers</h2><div class="facts"><ul class="facts">'
                + "".join(f"<li>{ic(i)}<span>{t}</span></li>" for i, t in fun) + f"</ul></div><p class='source'>{e(ASSUMPTIONS)}</p></section>")
    crumbs = golf_crumbs((name, f"/golf/players/{g['slug']}/"))
    best = max(g["results"], key=lambda r: r[1]["money"])
    qas = [(f"How much prize money did {name} win in the {year} majors?",
            f"{usd(g['money'])} from {n} major{'s' if n != 1 else ''} where he made the cut." if g["money"] else "None: he played as an amateur."),
           (f"How much does {name} earn per shot?",
            f"{usd(g['per_shot'])} a shot across his {year} majors, {g['shots']:,} shots in all." if g["money"] else "Nothing: amateurs can't take prize money."),
           (f"What was {name}'s best major of {year}?",
            f"The {best[0]['name']}, where he finished {best[1]['place']} and earned {usd(best[1]['money'])}." if best[1]["money"] else f"The {best[0]['name']}, finishing {best[1]['place']}.")]
    body = (S.crumbs_html(crumbs)
            + f'<header class="ph"><div class="meta"><span>Golf</span><span>{year} majors</span></div>'
            + f"<h1>{e(name)} prize money {year}</h1><p class='answer'>{answer}</p></header>"
            + (stat_tiles([("trophy", "Majors prize money", usd_c(g["money"]), gbp_of(g["money"])),
                           ("ball", "Per shot", usd(g["per_shot"]), f"{g['shots']:,} shots")]
                          + [(i, l, v, s) for i, (l, v, s) in zip(["clock", "calendar", "compass", "users"], est)]) if g["money"] else "")
            + f'<section><h2>{ic("list", "h-ic")}Majors in {year}</h2>{table}<p class="source">Majors where he made the cut and finished four rounds.</p></section>'
            + fun_html + (S.receipt_html(f"/receipts/golf/{g['slug']}.png", name) if g["money"] else "") + S.faq_html(qas)
            + f"<p class='source'>{ic('note')} Prize money in US dollars as published by each tournament. {RATE_NOTE}</p>")
    title = S.with_brand(f"{name} prize money {year}: earnings per shot")
    desc = (f"{name}'s {year} majors prize money: {usd(g['money'])}, {usd(g['per_shot'])} a shot. Per hole, per round and per minute, plus balls, gloves and the caddie's cut."
            if g["money"] else f"{name} at the {year} majors: scores and what amateurs get.")
    person = {"@context": "https://schema.org", "@type": "ProfilePage", "mainEntity": {"@type": "Person", "name": name, "jobTitle": "Professional golfer",
                                                                                     "url": S.SITE_URL + f"/golf/players/{g['slug']}/"}}
    return S.page(assets, path=f"/golf/players/{g['slug']}/", title=title, description=desc, body=body, current="/golf/",
                  jsonld=[person, S.faq_ld(qas), S.crumbs_ld(crumbs)])


# ---------- golf hub ----------

def render_hub(assets, data):
    evs = data["current"]
    year = data["year"]
    top = sorted((g for g in current_players(data) if g["money"]), key=lambda g: -g["money"])
    dearest = max((p for ev in evs for p in ev["players"]), key=lambda p: p["per_shot"])
    dearest_ev = next(ev for ev in evs if dearest in ev["players"])
    gaps = sorted(((ev, x) for ev in evs for x in shot_prices(ev)), key=lambda t: -t[1]["worth"])
    gap_ev, gap = gaps[0]
    scope = (f"At the {year} {evs[0]['short']}" if len(evs) == 1 else f"Across the {'four' if len(evs) == 4 else len(evs)} {year} majors{' so far' if len(evs) < 4 else ''}")
    answer = (f"{scope}, the most expensive shots belonged to {glink(dearest)}: <strong>{usd(dearest['per_shot'])} a shot</strong> "
              f"winning the {e(dearest_ev['short'])}. The most valuable single stroke came at the {e(gap_ev['short'])}, where one shot between "
              f"{e(gap['a']['place'])} and {e(gap['b']['place'])} was worth <strong>{usd(gap['worth'])}</strong>.")
    cards = "".join(
        f'<a class="game" href="{ev["path"]}"><h3>{ic("trophy")}{e(ev["name"])} {ev["year"]}</h3>'
        f'<p>{e(ev["players"][0]["name"])} won {usd_c(ev["players"][0]["money"])}: {usd(ev["players"][0]["per_shot"])} a shot.</p></a>' for ev in evs)
    rows = "".join(
        f"<tr><td class='n'>{i + 1}</td><td>{glink(g)}</td><td class='n opt'>{len(g['results'])}</td><td class='n'>{usd(g['money'])}</td>"
        f"<td class='n ppm'>{usd(g['per_shot'])}</td><td class='n opt'>{gbp_of(g['money'])}</td></tr>" for i, g in enumerate(top[:25]))
    table = ("<div class='tscroll'><table class='wtable'><thead><tr><th class='n'>#</th><th>Player</th><th class='n opt'>Majors</th>"
             f"<th class='n'>Prize money</th><th class='n'>Per shot</th><th class='n opt'>In pounds</th></tr></thead><tbody>{rows}</tbody></table></div>")
    qas = [(f"Who earned the most from the {year} golf majors?",
            f"{e(top[0]['name'])}, with {usd(top[0]['money'])} from {len(top[0]['results'])} majors: {usd(top[0]['per_shot'])} a shot."),
           ("How is prize money per shot worked out?",
            "Each player's official prize money divided by the strokes he took over four rounds. Only players who made the cut earn prize money."),
           ("What's coming next?", "Season money lists for the PGA Tour, DP World Tour and LIV Golf, LIV signing fees per round, and the 2027 majors as they're played.")]
    crumbs = [("Home", "/"), ("Golf", "/golf/")]
    body = (S.crumbs_html(crumbs)
            + f'<header class="ph"><div class="meta"><span>Golf</span><span>{year} majors</span></div>'
            + f"<h1>Golf prize money per shot</h1><p class='answer'>{answer}</p></header>"
            + f'<style>{S.HOME_CSS}</style><div class="games">{cards}'
              f'<a class="game" href="/golf/money-list/"><h3>{ic("coins")}Money lists 2026</h3><p>PGA Tour, LIV and DP World Tour prize money, per event.</p></a>'
              f'<a class="game" href="/golf/liv-signing-fees/"><h3>{ic("wallet")}LIV signing fees</h3><p>The reported fees, per season and per day.</p></a>'
              f'<a class="game" href="/golf-v-football/"><h3>{ic("clock")}Golfers v footballers</h3><p>Who earns more per minute of work?</p></a>'
              f'<a class="game" href="/golf/caddies/"><h3>{ic("briefcase")}Caddie leaderboard</h3><p>The best-paid bags at the majors, per shot carried.</p></a>'
              f'<a class="game" href="/golf/daily/"><h3>{ic("calendar")}Golf daily challenge</h3><p>Five rounds, new every day. Who earned more?</p></a>'
              f'<a class="game" href="/golf/higher-or-lower/"><h3>{ic("shuffle")}Golf higher or lower</h3><p>Who earned more per shot? Keep the streak going.</p></a></div>'
            + f'<section><h2>{ic("trophy", "h-ic")}Top earners across the {year} majors</h2>{table}</section>'
            + (f'<section><h2>{ic("calendar", "h-ic")}Earlier years</h2><div class="chips">'
               + "".join(f'<a href="{ev["path"]}">{ic("trophy")}{e(ev["name"])} {ev["year"]}</a>' for ev in data["events"] if ev["year"] != year)
               + "</div></section>" if any(ev["year"] != year for ev in data["events"]) else "")
            + S.faq_html(qas)
            + f"<p class='source'>{ic('note')} Scores and payouts from each major's published final leaderboard. {RATE_NOTE}</p>")
    ld = [S.itemlist_ld(f"Golf majors prize money {year}", [(f"{ev['name']} prize money {ev['year']}", ev["path"]) for ev in evs]),
          S.faq_ld(qas), S.crumbs_ld(crumbs)]
    return S.page(assets, path="/golf/", title=S.with_brand(f"Golf prize money per shot: the {year} majors"),
                  description=f"What golf's {year} majors paid per shot, per hole and per minute: every payout at the Masters, PGA Championship, US Open and The Open.",
                  body=body, current="/golf/", jsonld=ld)


# ---------- season money lists and LIV fees ----------

def read_csv(name):
    import csv
    p = S.HERE / "golf" / name
    return list(csv.DictReader(open(p, encoding="utf-8"))) if p.exists() else []


def gname(data, name):
    slug = S.slugify(name)
    return f'<a href="/golf/players/{slug}/">{e(name)}</a>' if slug in data["players"] else e(name)


def render_money_list(assets, data, rows):
    tours = [("PGA Tour", "USD"), ("LIV Golf", "USD"), ("DP World Tour", "EUR")]
    sections, top = [], {}
    for tour, cur in tours:
        rs = [r for r in rows if r["tour"] == tour]
        if not rs:
            continue
        top[tour] = rs[0]
        fmt = (lambda v: f"€{v:,.0f}") if cur == "EUR" else usd
        body = "".join(
            f"<tr><td class='n'>{r['position']}</td><td>{gname(data, r['player'])}</td><td class='n'>{fmt(int(r['prize_money']))}</td>"
            f"<td class='n opt'>{usd(int(r['bonus_usd'])) if r['bonus_usd'] else '–'}</td>"
            f"<td class='n opt'>{r['events'] or '–'}</td><td class='n ppm'>{fmt(int(r['prize_money']) / int(r['events'])) if r['events'] else '–'}</td></tr>" for r in rs)
        note = {"LIV Golf": "Individual prize money; the season-end bonus is shown separately. Team winnings aren't included. LIV announced on 5 November 2026 that it was shutting down.",
                "DP World Tour": "Official money in euros for the Race to Dubai's top 10, ordered by money; bonuses from the season-end pool are in US dollars.",
                "PGA Tour": "Official money. Places 11 to 25 come from mid-October earnings tables that match the final rounded totals."}[tour]
        srcs = sorted({(r["source_name"], r["source_url"]) for r in rs})
        heading = "Race to Dubai prize money 2026 (DP World Tour)" if tour == "DP World Tour" else f"{tour} money list 2026"
        sections.append(f'<section><h2>{ic("trophy", "h-ic")}{e(heading)}</h2>'
                        "<div class='tscroll'><table class='wtable'><thead><tr><th class='n'>#</th><th>Player</th><th class='n'>Prize money</th>"
                        "<th class='n opt'>Bonus</th><th class='n opt'>Events</th><th class='n'>Per event</th></tr></thead>"
                        f"<tbody>{body}</tbody></table></div><p class='source'>{e(note)} Sources: "
                        + " · ".join(f'<a href="{e(u)}" rel="nofollow noopener">{e(n)}</a>' for n, u in srcs) + ".</p></section>")
    pga, liv = top.get("PGA Tour"), top.get("LIV Golf")
    answer = ""
    if pga:
        answer = (f"{gname(data, pga['player'])} topped the 2026 PGA Tour money list with <strong>{usd(int(pga['prize_money']))}</strong>"
                  + (f", about <strong>{usd(int(pga['prize_money']) / int(pga['events']))} for each of his {pga['events']} events</strong>" if pga["events"] else "") + ".")
    if liv:
        answer += (f" On LIV, {gname(data, liv['player'])} led with {usd(int(liv['prize_money']))} plus a {usd(int(liv['bonus_usd'] or 0))} season bonus.")
    qas = [("Who earned the most prize money in golf in 2026?",
            f"{e(pga['player'])}, with {usd(int(pga['prize_money']))} of official PGA Tour money." if pga else ""),
           ("Do these figures include LIV signing fees or sponsorship?",
            "No. They're prize money only. Sponsorship and appearance fees are private, and LIV signing fees are on <a href='/golf/liv-signing-fees/'>their own page</a>."),
           ("Why do some players appear on more than one list?",
            "Majors and some other events count on more than one tour, so the same prize money can appear on both the PGA Tour and DP World Tour lists.")]
    crumbs = golf_crumbs(("Money lists 2026", "/golf/money-list/"))
    body = (S.crumbs_html(crumbs)
            + '<header class="ph"><div class="meta"><span>Golf</span><span>2026 season</span></div>'
            + f"<h1>Golf money list 2026</h1><p class='answer'>{answer}</p></header>" + "".join(sections) + S.faq_html(qas)
            + f"<p class='source'>{ic('note')} {RATE_NOTE}</p>")
    return S.page(assets, path="/golf/money-list/", title=S.with_brand("Golf money list 2026: PGA Tour, Race to Dubai, LIV"),
                  description="2026 golf prize money: the PGA Tour, LIV Golf and DP World Tour money lists, with prize money per event where it's known.",
                  body=body, current="/golf/", jsonld=[S.faq_ld(qas), S.crumbs_ld(crumbs)])


def render_liv(assets, data, fees, season):
    today = datetime.date(2026, 11, 30)
    left = {"Brooks Koepka": datetime.date(2025, 12, 1)}
    liv_money = {r["player"]: int(r["prize_money"]) + int(r["bonus_usd"] or 0) for r in season if r["tour"] == "LIV Golf"}
    rows = []
    for f in fees:
        fee = int(f["reported_fee_usd"])
        y, m = map(int, f["signed"].split("-"))
        days = ((left.get(f["player"]) or today) - datetime.date(y, m, 1)).days
        rows.append((f, fee, fee / int(f["seasons"]), fee / days, liv_money.get(f["player"])))
    rows.sort(key=lambda r: -r[1])
    body_rows = "".join(
        f"<tr><td>{gname(data, f['player'])}</td><td class='n'>{usd_c(fee)}</td><td class='n opt'>{e(f['signed'][:4])}</td>"
        f"<td class='n opt'>{usd_c(per_season)}</td><td class='n ppm'>{usd(per_day)}</td>"
        f"<td class='n opt'>{usd_c(won) if won else '–'}</td></tr>" for f, fee, per_season, per_day, won in rows)
    table = ("<div class='tscroll'><table class='wtable'><thead><tr><th>Player</th><th class='n'>Reported fee</th><th class='n opt'>Signed</th>"
             "<th class='n opt'>Per season</th><th class='n'>Per day</th><th class='n opt'>2026 LIV prize money</th></tr></thead>"
             f"<tbody>{body_rows}</tbody></table></div>")
    notes = "".join(f"<li>{ic('note')}<span><b>{e(f['player'])}</b>: {e(f['note'])}. <a href='{e(f['source_url'])}' rel='nofollow noopener'>{e(f['source_name'])}</a></span></li>" for f, *_ in rows)
    top = rows[0]
    answer = (f"The biggest reported LIV Golf signing fee was {gname(data, top[0]['player'])}'s, at more than <strong>{usd_c(top[1])}</strong>. "
              f"Spread over his {top[0]['seasons']} LIV seasons, that's about <strong>{usd_c(top[2])} a season</strong>, or {usd(top[3])} for every day since he signed. "
              "LIV announced on 5 November 2026 that it was shutting down.")
    rahm = next((r for r in rows if r[0]["player"] == "Jon Rahm"), None)
    qas = ([("How much was Jon Rahm's LIV contract?",
             f"Reported at more than {usd_c(rahm[1])} when he joined in December 2023 (other reports go up to $600m), about {usd_c(rahm[2])} a season. "
             "LIV announced in November 2026 that it was shutting down.")] if rahm else []) + [("How much did LIV Golf pay its players to join?",
            "Upfront fees were never published. Press reports put the biggest at $100m to $300m or more; every figure here is a reported estimate, with its source."),
           ("Is LIV Golf still going?", "No. LIV Golf announced on 5 November 2026 that it was shutting down (reported by CBS News)."),
           ("How is 'per day' worked out?", "The reported fee divided by the days from the month he signed to 30 November 2026, or to when he left LIV.")]
    crumbs = golf_crumbs(("LIV signing fees", "/golf/liv-signing-fees/"))
    body = (S.crumbs_html(crumbs)
            + '<header class="ph"><div class="meta"><span>Golf</span><span>LIV Golf 2022 to 2026</span></div>'
            + f"<h1>LIV Golf contracts: what every signing fee cost per season and per day</h1><p class='answer'>{answer}</p></header>"
            + f'<section><h2>{ic("wallet", "h-ic")}Reported signing fees</h2>{table}</section>'
            + f'<section><h2>{ic("note", "h-ic")}Where each figure comes from</h2><div class="facts"><ul class="facts">{notes}</ul></div></section>'
            + S.faq_html(qas))
    return S.page(assets, path="/golf/liv-signing-fees/", title=S.with_brand("LIV Golf contracts: Rahm, Mickelson and every fee"),
                  description="LIV Golf's reported signing fees, from Rahm's $300m+ to Mickelson's $200m, worked out per season and per day, next to what each won on LIV in 2026.",
                  body=body, current="/golf/", jsonld=[S.faq_ld(qas), S.crumbs_ld(crumbs)])


# ---------- golf higher or lower ----------

GAME_CSS = """
.hol { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
.hol .card { border: 1px solid var(--line); border-radius: 10px; background: var(--sheet); padding: 18px; display: grid; gap: 8px; align-content: start; min-height: 190px; }
.hol .card h2 { font-size: clamp(24px, 6vw, 40px); }
.hol .card .v { font: 600 clamp(26px, 6vw, 40px)/1 var(--mono); color: var(--accent); }
.hol .card small { color: var(--muted); }
.hol-actions { display: flex; gap: 10px; flex-wrap: wrap; }
.hol-actions button { font: 600 16px/1 var(--sans, inherit); padding: 14px 20px; border-radius: 6px; border: 1px solid var(--ink); background: var(--ink); color: var(--paper); cursor: pointer; }
.hol-actions button.ghost { background: transparent; color: var(--ink); }
.hol-score { font: 600 14px/1 var(--mono); color: var(--muted); }
.hol-msg { min-height: 1.5em; font-weight: 600; }
.seen-chips { display: flex; flex-wrap: wrap; gap: 6px; } .seen-chips a { padding: 5px 10px; border: 1px solid var(--line); border-radius: 999px; text-decoration: none; color: var(--ink); background: var(--sheet); font-size: 13px; }
@media (max-width: 520px) { .hol { grid-template-columns: 1fr; } .hol .card { min-height: 0; } }
"""

GAME_JS = """
(function () {
  const P = JSON.parse(document.getElementById('golf-data').textContent);
  const $ = id => document.getElementById(id);
  const usd = v => '$' + Math.round(v).toLocaleString('en-US');
  const esc = s => String(s).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  let cur, next, score = 0, best = 0, seen = [], busy = false;
  try { best = +localStorage.getItem('pos-golf-hol-best') || 0; } catch (e) {}
  const pick = () => { let q; do { q = P[Math.floor(Math.random() * P.length)]; } while (q === cur || Math.abs(q.v - cur.v) < 1); return q; };
  const card = (p, show) => `<small>${esc(p.e)}</small><h2>${esc(p.n)}</h2><div class="v">${show ? usd(p.v) : '?'}</div><small>${show ? 'per shot' : 'per shot: higher or lower?'}</small>`;
  function render() {
    $('a').innerHTML = card(cur, true); $('b').innerHTML = card(next, false);
    $('score').textContent = `Streak ${score} · best ${best}`; $('msg').textContent = '';
    $('again').hidden = true; $('hi').hidden = $('lo').hidden = false; busy = false;
  }
  function guess(higher) {
    if (busy) return; busy = true;
    const right = higher ? next.v >= cur.v : next.v <= cur.v;
    $('b').innerHTML = card(next, true);
    if (!seen.includes(next)) seen.push(next);
    if (right) {
      score++; if (score > best) { best = score; try { localStorage.setItem('pos-golf-hol-best', best); } catch (e) {} }
      $('msg').textContent = `Yes: ${next.n} earned ${usd(next.v)} a shot.`;
      setTimeout(() => { cur = next; next = pick(); render(); }, 1100);
    } else {
      $('msg').textContent = `No: ${next.n} earned ${usd(next.v)} a shot. Final streak: ${score}.`;
      $('hi').hidden = $('lo').hidden = true; $('again').hidden = false;
      $('seen').innerHTML = '<h3 class="label">See their prize money</h3><div class="seen-chips">' +
        seen.slice(-12).map(p => `<a href="${"/golf/players/" + p.s + "/"}">${esc(p.n)}</a>`).join('') + '</div>';
    }
  }
  function start() { score = 0; cur = P[Math.floor(Math.random() * P.length)]; seen = [cur]; next = pick(); $('seen').innerHTML = ''; render(); }
  $('hi').onclick = () => guess(true); $('lo').onclick = () => guess(false); $('again').onclick = start;
  start();
})();
"""


def render_game(assets, data):
    pool = [{"n": g["name"], "s": g["slug"], "v": round(g["per_shot"], 2),
             "e": ", ".join(f"{p['place']} {ev['name']}" for ev, p in g["results"])} for g in current_players(data) if g["money"]]
    crumbs = golf_crumbs(("Higher or lower", "/golf/higher-or-lower/"))
    qas = [("How does golf higher or lower work?",
            "You see one golfer's prize money per shot from the majors. Guess whether the next golfer earned more or less per shot. Keep going for a streak."),
           ("Where do the numbers come from?", "Official prize money from each major divided by the shots each player took. <a href='/golf/'>All the figures</a>.")]
    body = (S.crumbs_html(crumbs)
            + '<header class="ph"><div class="meta"><span>Golf</span><span>Game</span></div>'
            + "<h1>Golf higher or lower</h1><p class='answer'>Who earned more <strong>per shot</strong> at the majors? Keep the streak going.</p></header>"
            + f"<style>{GAME_CSS}</style>"
            + '<p class="hol-score" id="score"></p><div class="hol"><div class="card" id="a"></div><div class="card" id="b"></div></div>'
            + '<div class="hol-actions"><button id="hi" type="button">Higher</button><button id="lo" type="button" class="ghost">Lower</button>'
              '<button id="again" type="button" hidden>Play again</button></div><p class="hol-msg" id="msg" role="status"></p><div id="seen"></div>'
            + f'<script type="application/json" id="golf-data">{json.dumps(pool, ensure_ascii=False).replace("</", "<\\/")}</script>'
            + f"<script>{GAME_JS}</script>" + S.faq_html(qas))
    return S.page(assets, path="/golf/higher-or-lower/", title=S.with_brand("Golf higher or lower: prize money per shot"),
                  description="Who earned more per shot at golf's majors? A free higher-or-lower game built on official prize money.",
                  body=body, current="/golf/", jsonld=[S.faq_ld(qas), S.crumbs_ld(crumbs)])


# ---------- golfer v footballer ----------

def render_versus(assets, data):
    pl = [p for p in (data.get("_pl") or []) if p.get("ppm") and p["minutes"] >= 270]
    if not pl:
        return None
    golfers = []
    for g in current_players(data):
        if g["money"]:
            gpm = g["money"] / USD_PER_GBP / (g["rounds"] * MIN_PER_ROUND)
            golfers.append((g, gpm, min(pl, key=lambda p: abs(p["ppm"] - gpm))))
    golfers.sort(key=lambda t: -t[1])
    top_g, top_gpm, _ = golfers[0]
    top_f = max(pl, key=lambda p: p["ppm"])
    haaland = next((p for p in pl if p["slug"] == "erling-haaland"), top_f)
    need_round = haaland["ppm"] * MIN_PER_ROUND * USD_PER_GBP
    beats = sum(1 for p in pl if p["ppm"] < top_gpm)
    flink = lambda p: f'<a href="/premier-league/players/{p["slug"]}/">{e(p["display"])}</a>'
    answer = (f"The best-paid golfer per minute of work was {glink(top_g)}: about <strong>{S.money(top_gpm)} a minute</strong> on the "
              f"course at the {top_g['results'][0][0]['year']} majors. That's more than {beats} of the {len(pl)} regular Premier League players we track earn per minute played. "
              f"{flink(haaland)} costs {S.money(haaland['ppm'])} per league minute; to match that, a golfer would need about {usd_c(need_round)} for every round.")
    rows = "".join(
        f"<tr><td class='n'>{i + 1}</td><td>{glink(g)}</td><td class='n ppm'>{S.money(gpm)}</td><td>{flink(f)}</td><td class='n'>{S.money(f['ppm'])}</td></tr>"
        for i, (g, gpm, f) in enumerate(golfers[:25]))
    table = ("<div class='tscroll'><table class='wtable'><thead><tr><th class='n'>#</th><th>Golfer</th><th class='n'>£ per minute</th>"
             f"<th>Paid like</th><th class='n'>£ per minute</th></tr></thead><tbody>{rows}</tbody></table></div>")
    qas = [("Who earns more per minute, golfers or footballers?",
            f"Mostly footballers. The best-paid golfer per minute, {e(top_g['name'])}, earned about {S.money(top_gpm)} a minute at the majors, more than {beats} of {len(pl)} "
            "regular Premier League players. But footballers are paid every week whether they play or not, while golfers only earn prize money when they make the cut."),
           ("How is a golfer's pay per minute worked out?",
            f"Prize money from the majors divided by the time on the course, at about 4 hours 45 minutes a round, converted to pounds. {RATE_NOTE}"),
           ("How is a footballer's pay per minute worked out?",
            "Reported wages paid so far this season divided by Premier League minutes played. <a href='/premier-league/'>See every player</a>.")]
    crumbs = [("Home", "/"), ("Golfers v footballers", "/golf-v-football/")]
    body = (S.crumbs_html(crumbs)
            + '<header class="ph"><div class="meta"><span>Golf</span><span>Premier League</span><span>Per minute</span></div>'
            + f"<h1>Golfers v footballers: who earns more per minute?</h1><p class='answer'>{answer}</p></header>"
            + f'<section><h2>{ic("clock", "h-ic")}Top golfers and the footballer paid like them</h2>{table}'
            + f"<p class='source'>Golfers: majors prize money per minute on the course. Footballers: wages per Premier League minute, {e(str(len(pl)))} players with 270+ minutes. {RATE_NOTE}</p></section>"
            + S.faq_html(qas))
    return S.page(assets, path="/golf-v-football/", title=S.with_brand("Golfers v footballers: who earns more per minute?"),
                  description=f"{top_g['name']} earned about {S.money(top_gpm)} a minute at golf's majors. How the top golfers compare with Premier League footballers, per minute of work.",
                  body=body, current="/golf/", jsonld=[S.faq_ld(qas), S.crumbs_ld(crumbs)])


# ---------- caddie leaderboard ----------

def render_caddies(assets, data):
    rows = []
    for g in current_players(data):
        if g["money"]:
            cut = sum(p["money"] * caddie_share(p["place"]) for _, p in g["results"])
            rows.append((g, cut, cut / g["shots"]))
    rows.sort(key=lambda r: -r[1])
    top = rows[0]
    body_rows = "".join(
        f"<tr><td class='n'>{i + 1}</td><td>{glink(g)}'s caddie</td><td class='n'>{usd(cut)}</td><td class='n ppm'>{usd(per)}</td>"
        f"<td class='n opt'>{gbp_of(cut)}</td></tr>" for i, (g, cut, per) in enumerate(rows[:30]))
    table = ("<div class='tscroll'><table class='wtable'><thead><tr><th class='n'>#</th><th>Bag</th><th class='n'>Estimated cut</th>"
             f"<th class='n'>Per shot carried</th><th class='n opt'>In pounds</th></tr></thead><tbody>{body_rows}</tbody></table></div>")
    year = top[0]["results"][0][0]["year"]
    answer = (f"Carrying {glink(top[0])}'s bag was the best-paid job in golf's {year} majors: an estimated <strong>{usd(top[1])}</strong> at the customary "
              f"caddie's share, or <strong>{usd(top[2])} for every shot</strong> he carried the clubs for. Caddies usually also get a weekly fee and expenses, not counted here.")
    qas = [("How much do caddies make?",
            "Typically a weekly fee plus a share of prize money: about 10% of a win, 7% of a top-10 finish and 5% otherwise. Deals are private and vary."),
           (f"Which caddie earned the most at the {year} majors?",
            f"{e(top[0]['name'])}'s, with an estimated {usd(top[1])} from the four majors.")]
    crumbs = golf_crumbs(("Caddie leaderboard", "/golf/caddies/"))
    body = (S.crumbs_html(crumbs)
            + f'<header class="ph"><div class="meta"><span>Golf</span><span>{year} majors</span><span>Estimates</span></div>'
            + f"<h1>The caddie leaderboard</h1><p class='answer'>{answer}</p></header>"
            + f'<section><h2>{ic("briefcase", "h-ic")}Best-paid bags at the {year} majors</h2>{table}<p class="source">{e(ASSUMPTIONS)}</p></section>'
            + S.faq_html(qas))
    return S.page(assets, path="/golf/caddies/", title=S.with_brand(f"How much do caddies make? The {year} majors"),
                  description=f"Estimated caddie earnings at golf's {year} majors: {top[0]['name']}'s caddie made about {usd_c(top[1])}, {usd(top[2])} per shot carried.",
                  body=body, current="/golf/", jsonld=[S.faq_ld(qas), S.crumbs_ld(crumbs)])


# ---------- golf daily challenge ----------

DAILY_JS = """
(function () {
  const P = JSON.parse(document.getElementById('golf-data').textContent);
  const $ = id => document.getElementById(id);
  const usd = v => '$' + Math.round(v).toLocaleString('en-US');
  const esc = s => String(s).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const today = new Intl.DateTimeFormat('en-CA', { timeZone: 'Europe/London' }).format(new Date());
  const hash = s => { let h = 2166136261; for (const c of s) { h ^= c.charCodeAt(0); h = Math.imul(h, 16777619) >>> 0; } return h; };
  const order = (arr, salt) => arr.map(x => [hash(salt + '|' + x.n), x]).sort((a, b) => a[0] - b[0]).map(t => t[1]);
  const KINDS = [['s', 'per shot'], ['h', 'per hole'], ['t', 'from the majors in total']];
  const rounds = [], used = new Set();
  for (let r = 0; r < 5; r++) {
    const [k, label] = KINDS[r % 3], list = order(P, today + '#' + r);
    for (const a of list) {
      if (used.has(a.n)) continue;
      const b = list.find(x => x !== a && !used.has(x.n) && Math.max(x[k], a[k]) / Math.min(x[k], a[k]) > 1.3);
      if (!b) continue;
      used.add(a.n); used.add(b.n); rounds.push({ k, label, items: [a, b] }); break;
    }
  }
  const KEY = 'pos-golf-daily-' + today;
  let i = 0, answers = [];
  try { const saved = JSON.parse(localStorage.getItem(KEY)); if (saved && saved.length === rounds.length) { answers = saved; i = rounds.length; } } catch (e) {}
  function show() {
    if (i >= rounds.length) return finish();
    const r = rounds[i];
    $('q').textContent = `Round ${i + 1} of ${rounds.length}: who earned more ${r.label}?`;
    $('a').innerHTML = `<h2>${esc(r.items[0].n)}</h2><small>${esc(r.items[0].e)}</small>`;
    $('b').innerHTML = `<h2>${esc(r.items[1].n)}</h2><small>${esc(r.items[1].e)}</small>`;
    $('msg').textContent = ''; $('next').hidden = true; $('a').disabled = $('b').disabled = false;
  }
  function pick(side) {
    const r = rounds[i], [x, y] = r.items, win = x[r.k] >= y[r.k] ? 0 : 1, ok = side === win;
    answers.push(ok);
    const fmt = v => usd(v);
    $('a').innerHTML += `<div class="v">${fmt(x[r.k])}</div>`; $('b').innerHTML += `<div class="v">${fmt(y[r.k])}</div>`;
    $('a').disabled = $('b').disabled = true;
    $('msg').textContent = ok ? 'Correct.' : 'Not this time.'; $('next').hidden = false; i++;
    if (i >= rounds.length) { try { localStorage.setItem(KEY, JSON.stringify(answers)); } catch (e) {} }
  }
  function finish() {
    const score = answers.filter(Boolean).length, grid = answers.map(a => a ? '🟩' : '🟥').join('');
    $('play').hidden = true; $('done').hidden = false;
    $('final').textContent = `You scored ${score}/${rounds.length} today. ${grid}`;
    $('players').innerHTML = rounds.flatMap(r => r.items).map(p => `<a href="${"/golf/players/" + p.s + "/"}">${esc(p.n)}</a>`).join('');
    $('share').onclick = () => {
      const text = `Price of Sport Golf Daily ${today} ${score}/${rounds.length}\\n${grid}\\n${location.origin}/golf/daily/`;
      (navigator.clipboard ? navigator.clipboard.writeText(text) : Promise.reject()).then(() => { $('copied').textContent = 'Copied. Paste it anywhere.'; },
        () => { $('copied').textContent = text; });
    };
  }
  $('a').onclick = () => pick(0); $('b').onclick = () => pick(1); $('next').onclick = show;
  show();
})();
"""


def render_daily(assets, data):
    pool = [{"n": g["name"], "slug": g["slug"], "e": ", ".join(f"{p['place']} {ev['short']}" for ev, p in g["results"]),
             "s": round(g["per_shot"], 2), "h": round(g["money"] / g["holes"], 2), "t": g["money"]}
            for g in current_players(data) if g["money"]]
    js = DAILY_JS.replace("p.s}/", "p.slug}/")
    crumbs = golf_crumbs(("Golf daily", "/golf/daily/"))
    css = GAME_CSS + ".hol button.card { text-align: left; cursor: pointer; font: inherit; color: inherit; } .hol button.card:disabled { cursor: default; }"
    body = (S.crumbs_html(crumbs)
            + '<header class="ph"><div class="meta"><span>Golf</span><span>Daily game</span><span>New every day</span></div>'
            + "<h1>Daily golf quiz</h1><p class='answer'>Five rounds, the same for everyone today. Who earned more at golf's majors?</p></header>"
            + f"<style>{css}</style><div id='play'><p class='hol-score' id='q'></p><div class='hol'><button class='card' id='a' type='button'></button>"
              "<button class='card' id='b' type='button'></button></div><p class='hol-msg' id='msg' role='status'></p>"
              "<div class='hol-actions'><button id='next' type='button' hidden>Next</button></div></div>"
              "<div id='done' hidden><h2>Full time</h2><p class='hol-msg' id='final'></p><div class='hol-actions'><button id='share' type='button'>Copy result</button></div>"
              "<p class='hol-msg' id='copied' role='status'></p><h3 class='label'>See their prize money</h3><div class='seen-chips' id='players'></div></div>"
            + f'<script type="application/json" id="golf-data">{json.dumps(pool, ensure_ascii=False).replace("</", "<\\/")}</script>'
            + f"<script>{js}</script>" + S.signup_html())
    return S.page(assets, path="/golf/daily/", title=S.with_brand("Golf quiz: the daily prize money challenge"),
                  description="A free daily golf game: five rounds comparing what players earned per shot, per hole and in total at the majors. New every day.",
                  body=body, current="/golf/", jsonld=[S.crumbs_ld(crumbs)])


def end_date(ev):
    """Last day of the event from strings like 'April 9–12, 2026' or '16–19 July 2026'."""
    txt = ev["dates"].replace("–", "-")
    for fmt_re, order in ((r"(\w+) \d+-(\d+), (\d{4})", "mdy"), (r"\d+-(\d+) (\w+) (\d{4})", "dmy"), (r"(\w+) \d+ - \w+ (\d+), (\d{4})", "mdy")):
        m = re.search(fmt_re, txt)
        if m:
            a, b, y = m.groups()
            mon, day = (a, b) if order == "mdy" else (b, a)
            try:
                return datetime.datetime.strptime(f"{day} {mon} {y}", "%d %B %Y").date().isoformat()
            except ValueError:
                pass
    return f"{ev['year']}-12-31"


def render(assets, out, pl_players=None):
    """Write every golf page. Returns {url: lastmod}."""
    data = load()
    if not data or not data["events"]:
        return {}
    data["_pl"] = pl_players or []
    dates = {}
    S.write(out / "golf" / "index.html", render_hub(assets, data))
    dates["/golf/"] = max(end_date(ev) for ev in data["events"])
    for ev in data["events"]:
        S.write(out / ev["path"].strip("/") / "index.html", render_event(assets, data, ev))
        dates[ev["path"]] = end_date(ev)
    S.write(out / "golf" / "higher-or-lower" / "index.html", render_game(assets, data))
    S.write(out / "golf" / "caddies" / "index.html", render_caddies(assets, data))
    S.write(out / "golf" / "daily" / "index.html", render_daily(assets, data))
    dates["/golf/daily/"] = dates["/golf/"]
    dates["/golf/caddies/"] = dates["/golf/"]
    vs = render_versus(assets, data)
    if vs:
        S.write(out / "golf-v-football" / "index.html", vs)
        dates["/golf-v-football/"] = dates["/golf/"]
    dates["/golf/higher-or-lower/"] = dates["/golf/"]
    season, fees = read_csv("season_2026.csv"), read_csv("liv_fees.csv")
    if season:
        S.write(out / "golf" / "money-list" / "index.html", render_money_list(assets, data, season))
        dates["/golf/money-list/"] = "2026-11-24"
    if fees:
        S.write(out / "golf" / "liv-signing-fees" / "index.html", render_liv(assets, data, fees, season))
        dates["/golf/liv-signing-fees/"] = "2026-11-30"
    for g in data["players"].values():
        S.write(out / "golf" / "players" / g["slug"] / "index.html", render_golfer(assets, data, g))
        dates[f"/golf/players/{g['slug']}/"] = max(end_date(ev) for ev, _ in g["results"])
    if og.AVAILABLE:
        C = lambda path, **kw: og.card(out / S.og_path(path).lstrip("/"), tint=TINT, **kw)
        evs = data["events"]
        C("/golf/", kicker=f"Golf · {evs[0]['year']} majors", title="Prize money per shot", line="Every payout at the four majors, per shot and per hole.")
        for ev in evs:
            w = ev["players"][0]
            C(ev["path"], kicker=f"Golf · {ev['course']}", title=f"{ev['name']} prize money", big=usd(w["per_shot"]),
              big_label=f"a shot: {w['name']}", line=f"{usd(w['money'])} for {w['total']} shots · {ev['year']}")
        for g in data["players"].values():
            if g["money"]:
                og.receipt(out / "receipts" / "golf" / f"{g['slug']}.png", title=g["name"], tint=TINT,
                           sub=f"{g['results'][0][0]['year']} majors · {len(g['results'])} played",
                           items=[("1 x shot", usd(g["per_shot"])), ("1 x hole", usd(g["money"] / g["holes"])),
                                  ("1 x round", usd_c(g["money"] / g["rounds"])), ("1 x mile walked", usd_c(g["money"] / g["miles"]) if g["miles"] else "-"),
                                  ("Caddie's cut", usd_c(sum(p["money"] * caddie_share(p["place"]) for _, p in g["results"])))],
                           total=("Majors total", usd_c(g["money"])))
                C(f"/golf/players/{g['slug']}/", kicker=f"Golf · {g['results'][0][0]['year']} majors", title=f"{g['name']}",
                  big=usd(g["per_shot"]), big_label="per shot", line=f"{usd(g['money'])} from {len(g['results'])} majors")
    return dates
