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
