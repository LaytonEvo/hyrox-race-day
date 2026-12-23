#!/usr/bin/env python3
"""Serve the Pay Per Minute site and keep it fresh from the FPL API.

Railway runs this with PORT set. On start, and then every REFRESH_HOURS (default 6), it
rebuilds data.json and re-renders every page into site/. If a refresh fails, the pages from
the last good build keep being served; on a cold start it renders from the committed data.json.
"""
import functools, http.server, json, os, pathlib, threading, time, traceback, urllib.request

import build
import season_sim
import site_pages

HERE = pathlib.Path(__file__).resolve().parent
SITE = HERE / "site"
PORT = int(os.environ.get("PORT", "8080"))
REFRESH_SECONDS = float(os.environ.get("REFRESH_HOURS", "6")) * 3600


_dates = {}  # url -> lastmod from the previous refresh in this process


def ping_indexnow(lastmod):
    """Tell Bing (and the other IndexNow engines) which pages changed, so they re-crawl within minutes.

    Only runs on the real domain. Pages count as changed when their sitemap date moved since the last refresh; on a fresh
    start (every deploy) we only send pages whose numbers changed in the last two days, to avoid resending the whole site.
    """
    global _dates
    site = site_pages.SITE_URL
    if not lastmod or "priceofsport.com" not in site:
        return
    if _dates:
        changed = [u for u, d in lastmod.items() if _dates.get(u) != d]
    else:
        cutoff = time.strftime("%Y-%m-%d", time.gmtime(time.time() - 2 * 86400))
        changed = [u for u, d in lastmod.items() if d >= cutoff]
    _dates = dict(lastmod)
    if not changed:
        return
    body = json.dumps({"host": site.split("//", 1)[1], "key": site_pages.INDEXNOW_KEY,
                       "keyLocation": f"{site}/{site_pages.INDEXNOW_KEY}.txt",
                       "urlList": [site + u for u in changed][:10000]}).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body, method="POST",
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print(f"IndexNow: sent {len(changed)} changed pages ({r.status})", flush=True)
    except Exception as exc:
        print(f"IndexNow ping failed: {exc}", flush=True)


def refresh_once():
    try:
        ping_indexnow(build.main([], render=True))
        return True
    except Exception:
        traceback.print_exc()
        return False


def refresh_forever():
    while True:
        time.sleep(REFRESH_SECONDS)
        refresh_once()


CANONICAL_HOST = os.environ.get("CANONICAL_HOST", "").strip().lower()

# Old flat URLs (before the move under /premier-league/) -> new homes, kept so shared links and bookmarks still work.
OLD_PREFIXES = [
    ("/premier-league-wages/", "/premier-league/wages/"),
    ("/premier-league-manager-salaries/", "/premier-league/manager-salaries/"),
    ("/team-of-the-week/", "/premier-league/team-of-the-week/"),
    ("/north-south-divide/", "/premier-league/north-south-divide/"),
    ("/players/", "/premier-league/players/"),
    ("/clubs/", "/premier-league/clubs/"),
    ("/game/", "/premier-league/higher-or-lower/"),
    ("/what-costs-more/", "/premier-league/what-costs-more/"),
    ("/daily/", "/premier-league/daily/"),
    ("/guess-the-wage/", "/premier-league/guess-the-wage/"),
    ("/draft/", "/premier-league/draft/"),
    ("/imposter/", "/premier-league/imposter/"),
    ("/data.json", "/premier-league/data.json"),
]


# Folder addresses with no page of their own: send them to the listing that covers them.
FOLDERS = {"/premier-league/transfers": "/premier-league/transfers/january-2027/", "/premier-league/players": "/premier-league/wages/", "/premier-league/clubs": "/premier-league/wages/",
           "/golf/players": "/golf/", "/premier-league/team-of-the-week/gameweek": "/premier-league/team-of-the-week/"}


def moved(path):
    """New location for an old URL, keeping the rest of the path and any query string, or None."""
    bare, q = (path.split("?", 1) + [""])[:2]
    if bare.rstrip("/") in FOLDERS:
        return FOLDERS[bare.rstrip("/")]
    for old, new in OLD_PREFIXES:
        if bare == old.rstrip("/") or bare.startswith(old):
            target = new + bare[len(old):] if bare.startswith(old) else new
            return target + ("?" + q if q else "")
    return None


def with_slash(path):
    """Add the trailing slash a folder page needs, so the host redirect lands on the final URL in one hop."""
    bare, q = (path.split("?", 1) + [""])[:2]
    if not bare.endswith("/") and (SITE / bare.lstrip("/")).is_dir():
        bare += "/"
    return bare + ("?" + q if q else "")


class Handler(http.server.SimpleHTTPRequestHandler):
    def redirect_host(self):
        """Send the other form of the domain (with or without www.) to the canonical one, so search engines see one site."""
        host = (self.headers.get("Host") or "").split(":")[0].lower()
        base = CANONICAL_HOST[4:] if CANONICAL_HOST.startswith("www.") else CANONICAL_HOST
        alias = host in (base, "www." + base) or host.endswith(".up.railway.app")  # Railway's own address too
        if CANONICAL_HOST and host != CANONICAL_HOST and alias and not self.path.startswith("/health"):
            self.send_response(301)  # straight to the final page, so an old link on another host is one hop, not two
            self.send_header("Location", f"https://{CANONICAL_HOST}{with_slash(moved(self.path) or self.path)}")
            self.end_headers()
            return True
        return False

    def redirect_old(self):
        target = moved(self.path)
        if target:
            self.send_response(301); self.send_header("Location", target); self.end_headers()
            return True
        return False

    def do_GET(self):
        if self.redirect_host() or self.redirect_old():
            return
        if self.path.split("?", 1)[0] == "/health":
            self.send_response(200); self.send_header("Content-Type", "text/plain"); self.end_headers()
            self.wfile.write(b"ok"); return
        if self.path.split("?", 1)[0] == "/api/season/leaderboard":
            return self.send_json(200, season_sim.board())
        super().do_GET()

    def send_json(self, code, obj):
        body = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        """The season simulator's leaderboard: the season is re-played here before it is accepted."""
        if self.path.split("?", 1)[0] != "/api/season/score":
            return self.send_error(404)
        ip = (self.headers.get("CF-Connecting-IP") or self.client_address[0] or "").strip()
        try:
            size = int(self.headers.get("Content-Length") or 0)
            if not 0 < size <= 2000:
                return self.send_json(400, {"ok": False, "error": "That season can't be checked."})
            if not season_sim.allowed(ip):
                return self.send_json(429, {"ok": False, "error": "Too many seasons from this address. Try again in a few minutes."})
            body = json.loads(self.rfile.read(size))
            res = season_sim.submit(body if isinstance(body, dict) else {})
        except Exception:
            traceback.print_exc()
            res = {"ok": False, "error": "Couldn't add your season to the leaderboard."}
        self.send_json(200, res)

    def do_HEAD(self):
        if self.redirect_host() or self.redirect_old():
            return
        super().do_HEAD()

    def send_error(self, code, message=None, explain=None):
        """Missing pages get a real 404 status with a helpful page, rather than the bare default."""
        page = SITE / "404.html"
        if code != 404 or not page.exists():
            return super().send_error(code, message, explain)
        body = page.read_bytes()
        self.send_response(404)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def end_headers(self):
        path = self.path.split("?", 1)[0]
        if path == "/data.json":
            self.send_header("Cache-Control", "no-cache")
        elif path.endswith("/") or path.endswith(".html"):
            self.send_header("Cache-Control", "public, max-age=300")
        super().end_headers()

    def log_message(self, fmt, *args):  # keep Railway logs readable: skip health checks
        if "/health" not in str(args[0] if args else ""):
            super().log_message(fmt, *args)


if __name__ == "__main__":
    if not refresh_once():
        site_pages.render()  # FPL unreachable: serve pages built from the committed data.json
    threading.Thread(target=refresh_forever, daemon=True).start()
    handler = functools.partial(Handler, directory=str(SITE))
    with http.server.ThreadingHTTPServer(("0.0.0.0", PORT), handler) as httpd:
        print(f"Serving on :{PORT}", flush=True)
        httpd.serve_forever()
