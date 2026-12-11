"""Krinmed Instagram highlight covers, 1080x1920.

Product covers: Hamid's real product photo in a circle on flat brand green.
Tips: real photo on brand red. News: flat red with type. Contact: dark with the Krinmed logo.
Usage: python3 make_covers.py [out_dir]
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
C = (540, 960)
D = 860  # photo circle diameter
GREEN, RED, DARK = (0x8D, 0xBF, 0x22), (0xE7, 0x34, 0x32), (0x1E, 0x1E, 0x1E)
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "products")
FONT = "/usr/share/fonts/opentype/inter/Inter-Black.otf"

# slug: (background, photo file, (centre x, centre y) as fraction, square side in px)
PHOTO = {
    "01-bowie-dick": (GREEN, "bowie-dick-test-pack-01.png", (0.55, 0.45), 900),
    "02-indicators": (GREEN, "chemical-indicator-krci-161l-01.png", (0.50, 0.50), 880),
    "03-pcd":        (GREEN, "pcd-indicator-kit-03.png", (0.52, 0.62), 1300),
    "04-tapes":      (GREEN, "tape-krtp104.webp", (0.60, 0.45), 400),
    "05-packaging":  (GREEN, "seal-check-krsl-101-dark-01.jpg", (0.50, 0.50), 1367),
    "06-tips":       (RED,   "bowie-dick-helix-strips-lab-01.png", (0.45, 0.50), 940),
}

def circle_photo(path, centre, side):
    im = Image.open(path).convert("RGB")
    cx, cy = centre[0] * im.width, centre[1] * im.height
    side = min(side, im.width, im.height)
    x0 = max(0, min(im.width - side, cx - side / 2))
    y0 = max(0, min(im.height - side, cy - side / 2))
    im = im.crop((int(x0), int(y0), int(x0 + side), int(y0 + side))).resize((D, D), Image.LANCZOS)
    m = Image.new("L", (D * 4, D * 4), 0)
    ImageDraw.Draw(m).ellipse((0, 0, D * 4 - 1, D * 4 - 1), fill=255)
    return im, m.resize((D, D), Image.LANCZOS)

def make_photo(slug, out):
    color, f, centre, side = PHOTO[slug]
    img = Image.new("RGB", (W, H), color)
    ph, mask = circle_photo(os.path.join(P, f), centre, side)
    img.paste(ph, (C[0] - D // 2, C[1] - D // 2), mask)
    img.save(os.path.join(out, slug + ".png"))

def make_news(out):
    img = Image.new("RGB", (W, H), RED)
    ImageDraw.Draw(img).text(C, "NEW", font=ImageFont.truetype(FONT, 250), fill="white", anchor="mm")
    img.save(os.path.join(out, "07-news.png"))

def make_contact(out):
    img = Image.new("RGB", (W, H), DARK)
    logo = Image.open(os.path.join(HERE, "..", "logos", "krinmed-logo.png")).convert("RGBA")
    logo = logo.crop(logo.getbbox())
    w = 680
    logo = logo.resize((w, int(logo.height * w / logo.width)), Image.LANCZOS)
    white = Image.new("RGB", logo.size, "white")
    img.paste(white, (C[0] - logo.width // 2, C[1] - logo.height // 2), logo.split()[3])
    img.save(os.path.join(out, "08-contact.png"))

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else HERE
    for slug in PHOTO:
        make_photo(slug, out)
    make_news(out)
    make_contact(out)
