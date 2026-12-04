"""Season simulator leaderboard: re-plays a submitted season and keeps the best ones.

The game itself runs in the browser (season.html). This module is a line-for-line copy of
its random numbers, shortlists and match simulation, so the server can check that a score
is real before it goes on the leaderboard. If you change the simulation in season.html,
change it here too (and the other way round), or every submission will be rejected.

Entries are anonymous: a manager is a four-character tag made from a hash of a random id
kept in the player's browser. No names, emails or IP addresses are stored.
"""
import datetime, hashlib, json, math, os, pathlib, re, threading, time, zoneinfo

HERE = pathlib.Path(__file__).parent
DATA = HERE / "data.json"
# On Railway, attach a volume to the service and scores survive deploys (Railway sets this variable itself).
STORE_DIR = pathlib.Path(os.environ.get("RAILWAY_VOLUME_MOUNT_PATH") or os.environ.get("LEADERBOARD_DIR") or HERE / "var")
STORE = STORE_DIR / "season_leaderboard.json"

FORMS = {"4-3-3": [1, 4, 3, 3], "4-4-2": [1, 4, 4, 2], "3-5-2": [1, 3, 5, 2], "3-4-3": [1, 3, 4, 3], "5-3-2": [1, 5, 3, 2]}
POSS = ["GK", "DEF", "MID", "FWD"]
AIMS = ("title", "drop")
RESHUFFLES, SHORTLIST, TOP = 2, 5, 20
M32 = 0xFFFFFFFF


def _imul(a, b):
    return (a * b) & M32


def rng(text):
    """The browser's seeded generator (string hash, then mulberry32), in unsigned 32-bit arithmetic."""
    h = (1779033703 ^ len(text)) & M32
    for ch in text:
        h = _imul(h ^ ord(ch), 3432918353)
        h = ((h << 13) | (h >> 19)) & M32
    state = [(h ^ (h >> 16)) & M32]

    def nxt():
        a = (state[0] + 0x6D2B79F5) & M32
        state[0] = a
        t = _imul(a ^ (a >> 15), 1 | a)
        t = ((t + _imul(t ^ (t >> 7), 61 | t)) & M32) ^ t
        return ((t ^ (t >> 14)) & M32) / 4294967296
    return nxt


def shuffle(arr, r):
    a = list(arr)
    for i in range(len(a) - 1, 0, -1):
        j = math.floor(r() * (i + 1))
        a[i], a[j] = a[j], a[i]
    return a


def poisson(lam, r):
    limit, n, p = math.exp(-lam), 0, 1.0
    while True:
        n += 1
        p *= r()
        if not p > limit:
            return n - 1


def units(ps):
    def part(pos):
        return [p for p in ps if p["pos"] == pos]

    def total(a):
        t = 0
        for p in a:
            t += p["rating"]
        return t
    g, d, m, f = part("GK"), part("DEF"), part("MID"), part("FWD")
    att = (total(f) + .5 * total(m)) / ((len(f) + .5 * len(m)) or 1)
    de = (1.5 * total(g) + total(d) + .4 * total(m)) / ((1.5 * len(g) + len(d) + .4 * len(m)) or 1)
    return att, de


class World:
    """The players and clubs from one data.json, laid out as the browser lays them out."""

    def __init__(self, data):
        mins = data.get("rating_min_minutes") or 270
        self.all = [p for p in data["players"] if p.get("rating") is not None and p["minutes"] >= mins]
        self.by_id = {p["id"]: p for p in self.all}
        self.clubs = []
        need = {"GK": 1, "DEF": 4, "MID": 4, "FWD": 2}
        for c in data.get("clubs") or []:
            xi = []
            for pos in POSS:
                xi += sorted([p for p in self.all if p["team"] == c["short"] and p["pos"] == pos], key=lambda p: -p["minutes"])[:need[pos]]
            if len(xi) >= 9:
                att, de = units(xi)
                self.clubs.append({"short": c["short"], "name": c["name"], "att": att, "def": de})

    def pool(self, pos, team):
        taken = set(team)
        return sorted([p for p in self.all if p["pos"] == pos and p["id"] not in taken], key=lambda p: (p["weekly"], p["id"]))

    def shortlist(self, base, slots, team, i, n):
        pool, r, out = self.pool(slots[i], team), rng(f"{base}|pick|{i}|{n}"), []
        for b in range(SHORTLIST):
            lo, hi = len(pool) * b // SHORTLIST, len(pool) * (b + 1) // SHORTLIST
            if hi > lo:
                out.append(pool[lo + math.floor(r() * (hi - lo))]["id"])
        return out

    def jan_list(self, base, slots, team, slot):
        pool = self.pool(slots[slot], team)
        return [p["id"] for p in shuffle(pool, rng(f"{base}|jan|{slot}"))[:3]]

    def simulate(self, base, ids, ids2=None):
        """Returns (position, points, won, drawn, lost) for the drafted eleven."""
        r = rng(f"{base}|season|{'-'.join(str(i) for i in ids)}")
        out = self.clubs[math.floor(rng(f"{base}|club")() * len(self.clubs))]

        def weigh(ps):
            return [{"FWD": 3, "MID": 1.4, "DEF": .35, "GK": 0}[p["pos"]]
                    + (0 if p["pos"] == "GK" else 10 * (p.get("xgi") or p.get("goals") or 0) / max(3, p["minutes"] / 90)) for p in ps]

        def wsum_of(w):
            t = 0
            for x in w:
                t += x
            return t
        mine = [self.by_id[i] for i in ids]
        att, de = units(mine)
        teams = [{"short": "YOU", "att": att, "def": de}] + [dict(c) for c in self.clubs if c is not out]
        n = len(teams)
        order, rounds = shuffle(range(n), r), []
        for w in range(n - 1):
            ms = []
            for i in range(n // 2):
                a, b = order[i], order[n - 1 - i]
                ms.append([a, b] if (w + i) % 2 else [b, a])
            rounds.append(ms)
            order.insert(1, order.pop())
        first = shuffle(rounds, r)
        every = first + shuffle([[[a, h] for h, a in ms] for ms in first], r)
        table = [{"short": t["short"], "w": 0, "d": 0, "l": 0, "gf": 0, "ga": 0, "pts": 0} for t in teams]

        def lam(a, b, home):
            return min(4.5, max(.15, 1.35 * (1.12 if home else .9) * math.exp(.5 * (a["att"] - b["def"]))))
        wts = weigh(mine)
        wsum = wsum_of(wts)
        for w, ms in enumerate(every):
            if w == 19 and ids2:
                m2 = [self.by_id[i] for i in ids2]
                teams[0]["att"], teams[0]["def"] = units(m2)
                wts = weigh(m2)
                wsum = wsum_of(wts)
            for h, a in ms:
                hg = poisson(lam(teams[h], teams[a], True), r)
                ag = poisson(lam(teams[a], teams[h], False), r)
                H, A = table[h], table[a]
                H["gf"] += hg; H["ga"] += ag; A["gf"] += ag; A["ga"] += hg
                if hg > ag:
                    H["w"] += 1; A["l"] += 1; H["pts"] += 3
                elif hg < ag:
                    A["w"] += 1; H["l"] += 1; A["pts"] += 3
                else:
                    H["d"] += 1; A["d"] += 1; H["pts"] += 1; A["pts"] += 1
                if h == 0 or a == 0:  # the browser draws a scorer and a minute for each of our goals
                    for _ in range(hg if h == 0 else ag):
                        x, j = r() * wsum, 0
                        while j < len(wts) - 1:
                            x -= wts[j]
                            if not x > 0:
                                break
                            j += 1
                        r()
        ranked = sorted(table, key=lambda t: (-t["pts"], -(t["gf"] - t["ga"]), -t["gf"], t["short"]))
        me = table[0]
        return ranked.index(me) + 1, me["pts"], me["w"], me["d"], me["l"]


_world = {"mtime": None, "world": None}
_lock = threading.Lock()
_hits = {}


def world():
    m = DATA.stat().st_mtime
    if _world["mtime"] != m:
        _world.update(mtime=m, world=World(json.loads(DATA.read_text(encoding="utf-8"))))
    return _world["world"]


def uk_today():
    try:
        return datetime.datetime.now(zoneinfo.ZoneInfo("Europe/London")).date().isoformat()
    except Exception:  # no time zone data on the machine: UTC is at most an hour out
        return datetime.datetime.now(datetime.timezone.utc).date().isoformat()


def check(body):
    """Re-play a submitted season. Returns (entry, None) if it is real and hit its aim, else (None, reason)."""
    aim, form, seed, ids, jan, cid = (body.get(k) for k in ("aim", "form", "seed", "ids", "jan", "cid"))
    if aim not in AIMS or form not in FORMS or not isinstance(seed, str) or not re.fullmatch(r"[a-z0-9-]{1,12}", seed):
        return None, "That season can't be checked."
    if not isinstance(cid, str) or not re.fullmatch(r"[0-9a-f]{16,64}", cid):
        return None, "That season can't be checked."
    if not (isinstance(ids, list) and len(ids) == 11 and all(isinstance(i, int) and not isinstance(i, bool) for i in ids) and len(set(ids)) == 11):
        return None, "That season can't be checked."
    daily = bool(re.fullmatch(r"\d{4}-\d\d-\d\d", seed))
    if daily and seed != uk_today():
        return None, "That draw has closed. Today's draw is open now."
    W = world()
    stale = "The player data has been updated since you loaded the game. Refresh the page and play again to get on the leaderboard."
    if any(i not in W.by_id for i in ids):
        return None, stale
    slots = [pos for pos, n in zip(POSS, FORMS[form]) for _ in range(n)]
    base, used, team = f"{seed}|{aim}|{form}", 0, []
    for i, pid in enumerate(ids):
        if W.by_id[pid]["pos"] != slots[i]:
            return None, "That season can't be checked."
        n = next((n for n in range(RESHUFFLES + 1) if pid in W.shortlist(base, slots, team, i, n)), None)
        if n is None:
            return None, stale
        used += n
        team.append(pid)
    if used > RESHUFFLES:
        return None, "That season can't be checked."
    ids2 = None
    if jan is not None:
        if not (isinstance(jan, dict) and isinstance(jan.get("slot"), int) and isinstance(jan.get("id"), int) and 0 <= jan["slot"] < 11):
            return None, "That season can't be checked."
        if jan["id"] not in W.jan_list(base, slots, ids, jan["slot"]):
            return None, stale
        ids2 = list(ids)
        ids2[jan["slot"]] = jan["id"]
    pos, pts, w, d, l = W.simulate(base, ids, ids2)
    if not (pos == 1 if aim == "title" else pos >= 18):
        return None, "Only seasons that hit the aim go on the leaderboard."
    final = ids2 or ids
    wage = lambda xs: sum(W.by_id[i]["weekly"] for i in xs)
    sha = hashlib.sha256(("price-of-sport-season|" + cid).encode()).hexdigest()
    return {"aim": aim, "form": form, "seed": seed, "daily": daily, "bill": (wage(ids) + wage(final)) / 2, "pos": pos, "pts": pts,
            "w": w, "d": d, "l": l, "names": [W.by_id[i]["name"] for i in final], "key": f"{base}|{ids}|{jan and (jan['slot'], jan['id'])}",
            "who": sha[:24], "tag": "Manager " + sha[:4].upper(), "at": int(time.time())}, None


def _load():
    try:
        return json.loads(STORE.read_text(encoding="utf-8"))["entries"]
    except (OSError, ValueError, KeyError):
        return []


def _order(aim):
    return (lambda x: (x["bill"], -x["pts"], x["at"])) if aim == "title" else (lambda x: (-x["bill"], x["pts"], x["at"]))


def _best(entries, aim):
    """One row per manager: their best season, best first."""
    seen, rows = set(), []
    for x in sorted((x for x in entries if x["aim"] == aim), key=_order(aim)):
        if x["who"] not in seen:
            seen.add(x["who"])
            rows.append(x)
    return rows


def _public(rows):
    return [{k: x[k] for k in ("tag", "bill", "pos", "pts", "form", "names")} for x in rows[:TOP]]


def board(entries=None):
    entries = _load() if entries is None else entries
    today = uk_today()
    return {"day": today, **{aim: {"all": _public(_best(entries, aim)), "today": _public(_best([x for x in entries if x["daily"] and x["seed"] == today], aim))}
                             for aim in AIMS}}


def allowed(ip, limit=30, window=600):
    """A light brake on one address posting again and again. Kept in memory only."""
    now = time.time()
    with _lock:
        hits = [t for t in _hits.get(ip, []) if now - t < window]
        ok = len(hits) < limit
        hits.append(now)
        _hits[ip] = hits
        if len(_hits) > 5000:
            _hits.clear()
        return ok


def submit(body):
    entry, why = check(body)
    if not entry:
        return {"ok": False, "error": why}
    with _lock:
        entries = _load()
        if not any(x["key"] == entry["key"] and x["who"] == entry["who"] for x in entries):
            entries.append(entry)
        today, keep = uk_today(), []
        for aim in AIMS:  # keep each manager's best all-time and today's seasons; drop the rest
            keep += _best(entries, aim)[:500] + _best([x for x in entries if x["daily"] and x["seed"] == today], aim)[:500]
        entries = list({id(x): x for x in keep}.values())
        STORE_DIR.mkdir(parents=True, exist_ok=True)
        tmp = STORE.with_suffix(".tmp")
        tmp.write_text(json.dumps({"entries": entries}), encoding="utf-8")
        tmp.replace(STORE)
    b = board(entries)
    rows = b[entry["aim"]]["today" if entry["daily"] else "all"]
    rank = next((i + 1 for i, x in enumerate(rows) if x["tag"] == entry["tag"]), None)
    return {"ok": True, "tag": entry["tag"], "rank": rank, "board": b}
