"""Share images (Open Graph cards, 1200x630 PNG) for Price of Sport pages.

Used by site_pages.py. Needs Pillow; if it isn't installed, cards are skipped and pages fall back to no image.
Fonts are bundled in fonts/ under the SIL Open Font License.
"""
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
FONTS = HERE / "fonts"
W, H = 1200, 630
NAVY, WHITE, MUTED, RED, SOFT = (20, 33, 61), (255, 255, 255), (154, 164, 185), (255, 91, 79), (201, 209, 224)

try:
    from PIL import Image, ImageDraw, ImageFont
    AVAILABLE = (FONTS / "BigShouldersDisplay_900Black.ttf").exists()
except ImportError:  # pragma: no cover
    AVAILABLE = False

_cache = {}


def _font(name, size):
    key = (name, size)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(str(FONTS / name), size)
    return _cache[key]


DISPLAY, MONO, SANS = "BigShouldersDisplay_900Black.ttf", "IBMPlexMono_600SemiBold.ttf", "IBMPlexSans_500Medium.ttf"


def _hex(c):
    c = c.lstrip("#")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def _fit(draw, text, font_name, start, max_w, min_size=40):
    size = start
    while size > min_size and draw.textlength(text, font=_font(font_name, size)) > max_w:
        size -= 4
    return _font(font_name, size)


def card(out_path, *, kicker, title, big=None, big_label="", line="", tint="#D62F28"):
    """Draw one card. big is the headline number (e.g. '£7,498'), shown in red with its label."""
    if not AVAILABLE:
        return False
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 18, H], fill=_hex(tint))
    # brand: price tag + wordmark
    x0, y0 = 70, 56
    d.polygon([(x0, y0 + 20), (x0 + 20, y0), (x0 + 44, y0), (x0 + 44, y0 + 24), (x0 + 24, y0 + 44), (x0 + 4, y0 + 24)], fill=RED)
    d.ellipse([x0 + 31, y0 + 7, x0 + 38, y0 + 14], fill=NAVY)
    f_brand = _font(DISPLAY, 46)
    d.text((x0 + 60, y0 - 4), "PRICE OF", font=f_brand, fill=WHITE)
    d.text((x0 + 60 + d.textlength("PRICE OF ", font=f_brand), y0 - 4), "SPORT", font=f_brand, fill=RED)
    # kicker and title
    d.text((70, 150), kicker.upper(), font=_font(MONO, 26), fill=MUTED)
    f_title = _fit(d, title.upper(), DISPLAY, 124, W - 140)
    d.text((66, 186), title.upper(), font=f_title, fill=WHITE)
    y = 186 + f_title.size + 26
    if big:
        f_big = _fit(d, big, MONO, 96, 640, 48)
        d.text((70, y), big, font=f_big, fill=RED)
        lx = 70 + d.textlength(big, font=f_big) + 22
        f_lab = _font(SANS, 34)
        if lx + d.textlength(big_label, font=f_lab) < W - 60:
            d.text((lx, y + f_big.size - 44), big_label, font=f_lab, fill=WHITE)
            y += f_big.size + 24
        else:
            y += f_big.size + 8
            d.text((70, y), big_label, font=f_lab, fill=WHITE)
            y += 48
    if line:
        d.text((70, min(y, H - 120)), line, font=_fit(d, line, SANS, 32, W - 140, 22), fill=SOFT)
    d.text((W - 60, H - 52), "priceofsport.com", font=_font(MONO, 24), fill=MUTED, anchor="ra")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    tmp = out_path.with_name(out_path.name + ".tmp")
    img.save(tmp, "PNG", optimize=True)
    tmp.replace(out_path)
    return True


RW, RH = 1080, 1350  # portrait, the shape Instagram and phones show best
PAPER, INK, FAINT = (250, 248, 242), (24, 24, 28), (120, 120, 128)


def receipt(out_path, *, title, sub, items, total, footer="priceofsport.com", tint="#D62F28"):
    """A shop-receipt share image: items is [(label, amount_text)], total is (label, amount_text).

    Skipped when the same receipt was already drawn (a .key file beside it records what it shows), so the 6-hourly
    refresh only redraws receipts whose numbers moved.
    """
    if not AVAILABLE:
        return False
    import hashlib
    key = hashlib.sha1(repr((title, sub, items, total, footer, tint)).encode()).hexdigest()
    key_path = out_path.with_name(out_path.name + ".key")
    if out_path.exists() and key_path.exists() and key_path.read_text() == key:
        return True
    img = Image.new("RGB", (RW, RH), _hex(tint))
    d = ImageDraw.Draw(img)
    x0, x1, y0, y1 = 150, RW - 150, 90, RH - 90
    # paper with torn (zig-zag) top and bottom edges
    d.rectangle([x0, y0 + 14, x1, y1 - 14], fill=PAPER)
    for x in range(x0, x1, 28):
        d.polygon([(x, y0 + 14), (x + 14, y0), (x + 28, y0 + 14)], fill=PAPER)
        d.polygon([(x, y1 - 14), (x + 14, y1), (x + 28, y1 - 14)], fill=PAPER)
    mono = lambda size: _font(MONO, size)
    cx = RW // 2
    y = y0 + 60
    d.text((cx, y), "PRICE OF SPORT", font=_font(DISPLAY, 64), fill=INK, anchor="ma"); y += 80
    d.text((cx, y), "*** RECEIPT ***", font=mono(26), fill=FAINT, anchor="ma"); y += 56
    tfont = _fit(d, title.upper(), DISPLAY, 72, x1 - x0 - 80, 36)
    d.text((cx, y), title.upper(), font=tfont, fill=INK, anchor="ma"); y += tfont.size + 14
    d.text((cx, y), sub, font=mono(24), fill=FAINT, anchor="ma"); y += 54
    dash = lambda yy: d.text((cx, yy), "-" * 38, font=mono(26), fill=FAINT, anchor="ma")
    dash(y); y += 50
    for label, amount in items:
        lf = _fit(d, label, MONO, 30, (x1 - x0) * 0.62, 20)
        d.text((x0 + 50, y), label, font=lf, fill=INK)
        d.text((x1 - 50, y), amount, font=mono(30), fill=INK, anchor="ra")
        y += 56
    dash(y); y += 50
    d.text((x0 + 50, y), total[0].upper(), font=mono(34), fill=INK)
    d.text((x1 - 50, y), total[1], font=mono(40), fill=_hex(tint), anchor="ra"); y += 80
    dash(y); y += 56
    for line in ("THANK YOU FOR WATCHING", "NO REFUNDS ON MISSED SITTERS" if "per goal" in " ".join(i[0] for i in items).lower() else "PLEASE KEEP YOUR SCORECARD"):
        d.text((cx, y), line, font=mono(24), fill=FAINT, anchor="ma"); y += 40
    # barcode
    bx, by = cx - 230, y1 - 200
    import hashlib
    bits = hashlib.md5(title.encode()).digest() * 8
    xx = bx
    for byte in bits:
        w = 2 + byte % 5
        if xx + w > cx + 230:
            break
        if byte % 3:
            d.rectangle([xx, by, xx + w, by + 80], fill=INK)
        xx += w + 2
    d.text((cx, by + 96), footer, font=mono(24), fill=FAINT, anchor="ma")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    tmp = out_path.with_name(out_path.name + ".tmp")
    img.save(tmp, "PNG")
    tmp.replace(out_path)
    key_path.write_text(key)
    return True


def social(out_path, *, kicker, name, big, big_label, line, tint="#D62F28", badge="MOST OVERPAID"):
    """A square (1080x1080) weekly award card for social posts."""
    if not AVAILABLE:
        return False
    S_ = 1080
    img = Image.new("RGB", (S_, S_), NAVY)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, S_, 22], fill=_hex(tint))
    x0, y0 = 80, 80
    d.polygon([(x0, y0 + 20), (x0 + 20, y0), (x0 + 44, y0), (x0 + 44, y0 + 24), (x0 + 24, y0 + 44), (x0 + 4, y0 + 24)], fill=RED)
    d.ellipse([x0 + 31, y0 + 7, x0 + 38, y0 + 14], fill=NAVY)
    fb = _font(DISPLAY, 46)
    d.text((x0 + 60, y0 - 4), "PRICE OF", font=fb, fill=WHITE)
    d.text((x0 + 60 + d.textlength("PRICE OF ", font=fb), y0 - 4), "SPORT", font=fb, fill=RED)
    d.rounded_rectangle([80, 200, 80 + d.textlength(badge, font=_font(MONO, 34)) + 48, 262], radius=8, fill=RED)
    d.text((104, 210), badge, font=_font(MONO, 34), fill=WHITE)
    d.text((80, 300), kicker.upper(), font=_font(MONO, 30), fill=MUTED)
    nf = _fit(d, name.upper(), DISPLAY, 190, S_ - 160, 70)
    d.text((76, 350), name.upper(), font=nf, fill=WHITE)
    y = 350 + nf.size + 40
    bf = _fit(d, big, MONO, 120, S_ - 160, 60)
    d.text((80, y), big, font=bf, fill=RED); y += bf.size + 16
    d.text((80, y), big_label, font=_font(SANS, 40), fill=WHITE); y += 80
    d.text((80, min(y, S_ - 170)), line, font=_fit(d, line, SANS, 34, S_ - 160, 22), fill=SOFT)
    d.text((S_ - 80, S_ - 90), "priceofsport.com", font=_font(MONO, 30), fill=MUTED, anchor="ra")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    tmp = out_path.with_name(out_path.name + ".tmp")
    img.save(tmp, "PNG")
    tmp.replace(out_path)
    return True
