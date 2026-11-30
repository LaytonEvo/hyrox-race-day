#!/usr/bin/env python3
"""Build golf/majors.json from the published final leaderboards of the men's majors.

Source: each tournament's Wikipedia article (final leaderboard with round scores and official prize money), which in
turn cites the tournament's own results. Facts only (scores, places, payouts); every event keeps its source URL.

Run by hand after each major:  python3 golf_data.py 2026
The output is committed, so the live site never needs to reach Wikipedia.
"""
import json, pathlib, re, sys, time, urllib.parse, urllib.request

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "golf" / "majors.json"
# Gaps in a source page's infobox, filled from the course's published card (checked by hand).
OVERRIDES = {("us-open", 2026): {"par": 70, "yardage": 7372}}
MAJORS = [  # (key, short name, Wikipedia title pattern)
    ("masters", "The Masters", "{y}_Masters_Tournament"),
    ("pga-championship", "PGA Championship", "{y}_PGA_Championship"),
    ("us-open", "US Open", "{y}_U.S._Open_(golf)"),
    ("the-open", "The Open", "{y}_Open_Championship"),
]


def fetch(title):
    url = "https://en.wikipedia.org/w/index.php?" + urllib.parse.urlencode({"title": title, "action": "raw"})
    req = urllib.request.Request(url, headers={"User-Agent": "PriceOfSport/1.0 (golf prize money pages)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8")


def infobox(text, field):
    m = re.search(r"^\|\s*" + field + r"\s*=\s*(.+)$", text, re.M)
    return m.group(1).strip() if m else ""


def plain(s):
    s = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", s)
    s = re.sub(r"<!--.*?-->", "", s)
    s = re.sub(r"\{\{(?:convert|cvt)\|([\d,]+)\|yd[^}]*\}\}", r"\1", s)
    s = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]+)\]\]", r"\1", s)
    s = re.sub(r"\{\{[^}]*\}\}", "", s)
    return re.sub(r"<[^>]+>", " ", s).strip()


def num(s):
    s = re.sub(r"[^\d]", "", s or "")
    return int(s) if s else 0


def money_cell(cells):
    """A prize-money figure in this row's own cells (after the score), or None."""
    for c in reversed(cells[1:]):
        t = plain(re.sub(r"rowspan=\d+|align=center|style=\"[^\"]*\"|\|", " ", c))
        if re.fullmatch(r"[\d,]{4,}", t.replace(" ", "")):
            return num(t)
    return None


def leaderboard(text):
    """Rows of every player who completed four rounds: place, name, rounds, total, money (USD).

    Wikipedia tables share a place and a payout across tied players with rowspan; a row can also carry its own
    payout (e.g. an amateur's expense allowance inside a group of professionals), which then applies to that row only.
    """
    rows, place, money = [], None, 0
    for line in text.splitlines():
        m = re.search(r"\[\[(?:([^|\]]+)\|)?([^\]]+)\]\][^|]*\|\|\s*((?:\d{2,3}-){3}\d{2,3})=(\d{3})", line)
        if not m:
            continue
        cells = [c.strip() for c in line.lstrip("|").split("||")]
        name = m.group(2).strip()
        amateur = "(a)" in line
        head = re.sub(r'style="[^"]*"\s*\|?', "", cells[0])
        pm = re.match(r"\s*(?:rowspan=(\d+)\s*)?(?:align=center\s*)?\|?\s*(T?\d+)\s*$", head)
        after = cells[cells.index(next(c for c in cells if "=" + m.group(4) in c)):]
        own = money_cell(after)
        if pm:  # first row of a place group: its payout is shared down the group
            place = pm.group(2)
            if own is not None and not amateur:
                money = own
            elif amateur:
                money = 0 if own is None else money
        row_money = 0 if amateur else (own if own is not None else money)
        rounds = [int(x) for x in m.group(3).split("-")]
        flag = re.search(r"\{\{flagicon\|([A-Z]{3})", line)
        rows.append({"place": place, "name": name, "wiki": (m.group(1) or name).strip(), "amateur": amateur, "country": flag.group(1) if flag else "",
                     "rounds": rounds, "total": int(m.group(4)), "money": row_money})
    return rows


def build(year):
    events = []
    for key, short, pattern in MAJORS:
        title = pattern.format(y=year)
        text = fetch(title)
        time.sleep(1)
        rows = leaderboard(text)
        if not rows:
            print(f"{title}: no leaderboard found, skipped")
            continue
        events.append({
            "key": key, "name": short, "year": year,
            "dates": plain(infobox(text, "dates")), "course": plain(infobox(text, "course")),
            "location": plain(infobox(text, "location")),
            "par": num(plain(infobox(text, "par"))), "yardage": num(plain(infobox(text, "yardage"))),
            "purse": num(plain(infobox(text, "purse"))),
            "source": "https://en.wikipedia.org/wiki/" + urllib.parse.quote(title),
            "players": rows,
        })
        events[-1].update(OVERRIDES.get((key, year), {}))
        paid = sum(r["money"] for r in rows)
        print(f"{short} {year}: {len(rows)} finishers, ${paid:,} of ${events[-1]['purse']:,} purse listed, par {events[-1]['par']}, {events[-1]['yardage']} yd")
    return events


if __name__ == "__main__":
    year = int(sys.argv[1]) if len(sys.argv) > 1 else 2026
    data = json.loads(OUT.read_text()) if OUT.exists() else {"events": []}
    keep = [e for e in data["events"] if e["year"] != year]
    data["events"] = keep + build(year)
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"wrote {OUT}")
