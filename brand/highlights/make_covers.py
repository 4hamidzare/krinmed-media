"""Krinmed Instagram highlight covers (1080x1920, icon centred for the circle crop)."""
import math, os, sys
import cairocffi as cairo

W, H = 1080, 1920
CX, CY = 540, 900
GREEN = (0x8D/255, 0xBF/255, 0x22/255)
GREEN_D = (0x6A/255, 0x93/255, 0x12/255)
WHITE = (1, 1, 1)
LW = 24

def rrect(c, x, y, w, h, r):
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi/2, 0)
    c.arc(x + w - r, y + h - r, r, 0, math.pi/2)
    c.arc(x + r, y + h - r, r, math.pi/2, math.pi)
    c.arc(x + r, y + r, r, math.pi, 3*math.pi/2)
    c.close_path()

def line(c, *pts):
    c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.stroke()

def bowie_dick(c):
    rrect(c, CX-170, CY-170, 340, 340, 40); c.stroke()
    c.save(); rrect(c, CX-170, CY-170, 340, 340, 40); c.clip()
    c.set_line_width(12)
    for k in range(-4, 5):
        o = k * 85
        line(c, (CX-200+o, CY-200), (CX+200+o, CY+200))
        line(c, (CX+200+o, CY-200), (CX-200+o, CY+200))
    c.restore(); c.set_line_width(LW)

def indicators(c):
    rrect(c, CX-230, CY-70, 460, 140, 30); c.stroke()
    c.rectangle(CX-60, CY-70, 120, 140); c.fill()
    line(c, (CX-180, CY), (CX-110, CY)); line(c, (CX+110, CY), (CX+180, CY))

def pcd(c):
    line(c, (CX-230, CY-60), (CX-230, CY+60))
    c.move_to(CX-230, CY)
    for i in range(0, 361):
        x = CX - 230 + i * 1.1
        c.line_to(x, CY + 55 * math.sin(i / 360 * 6 * math.pi))
    c.stroke()
    rrect(c, CX+170, CY-80, 90, 160, 20); c.stroke()

def tapes(c):
    c.arc(CX-40, CY-20, 170, 0, 2*math.pi); c.stroke()
    c.arc(CX-40, CY-20, 70, 0, 2*math.pi); c.stroke()
    c.move_to(CX-40, CY+150); c.line_to(CX+230, CY+150); c.line_to(CX+230, CY+80); c.stroke()

def packaging(c):
    rrect(c, CX-160, CY-200, 320, 400, 24); c.stroke()
    c.set_line_width(14)
    zig = [(CX-160 + i*40, CY-140 + (0 if i % 2 else 22)) for i in range(9)]
    line(c, *zig)
    c.set_line_width(LW)
    line(c, (CX-90, CY+20), (CX-20, CY+90), (CX+100, CY-40))

def tips(c):
    c.arc(CX, CY-50, 150, math.radians(140), math.radians(40)); c.stroke()
    line(c, (CX-115, CY+45), (CX-75, CY+130), (CX+75, CY+130), (CX+115, CY+45))
    line(c, (CX-70, CY+185), (CX+70, CY+185))
    for a in (-150, -90, -30):
        r1, r2 = 200, 255
        t = math.radians(a)
        line(c, (CX + r1*math.cos(t), CY-50 + r1*math.sin(t)), (CX + r2*math.cos(t), CY-50 + r2*math.sin(t)))

def news(c):
    rrect(c, CX-210, CY-170, 420, 340, 30); c.stroke()
    c.rectangle(CX-150, CY-110, 120, 100); c.fill()
    for y in (CY-100, CY-40):
        line(c, (CX+10, y), (CX+150, y))
    for y in (CY+40, CY+100):
        line(c, (CX-150, y), (CX+150, y))

def contact(c):
    rrect(c, CX-220, CY-150, 440, 300, 30); c.stroke()
    line(c, (CX-200, CY-125), (CX, CY+30), (CX+200, CY-125))

COVERS = [
    ("01-bowie-dick", "Bowie-Dick", bowie_dick),
    ("02-indicators", "Indicators", indicators),
    ("03-pcd", "PCD", pcd),
    ("04-tapes", "Tapes", tapes),
    ("05-packaging", "Packaging", packaging),
    ("06-tips", "Tips", tips),
    ("07-news", "News", news),
    ("08-contact", "Contact", contact),
]

def render(slug, label, icon, out):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(s)
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, *GREEN); g.add_color_stop_rgb(1, *GREEN_D)
    c.set_source(g); c.paint()
    c.set_source_rgb(*WHITE)
    c.set_line_width(LW); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    icon(c)
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(72)
    ext = c.text_extents(label)
    c.move_to(CX - ext[2]/2 - ext[0], CY + 330)
    c.show_text(label)
    c.set_font_size(40)
    t = "@krin.med"; e2 = c.text_extents(t)
    c.set_source_rgba(1, 1, 1, 0.8)
    c.move_to(CX - e2[2]/2 - e2[0], H - 180); c.show_text(t)
    s.write_to_png(os.path.join(out, f"{slug}.png"))

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
    for slug, label, icon in COVERS:
        render(slug, label, icon, out)
