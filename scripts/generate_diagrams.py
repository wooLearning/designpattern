from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets"
OUT.mkdir(exist_ok=True)

W, H = 1400, 788

PAPER = "#f6f7f4"
SURFACE = "#ffffff"
INK = "#172027"
MUTED = "#64717d"
LINE = "#dfe4de"
FOREST = "#0d6244"
BLUE = "#145ca8"
AMBER = "#a96708"
RED = "#a23b32"
SOFT_GREEN = "#e4f0ea"
SOFT_BLUE = "#e8f0f7"
SOFT_AMBER = "#f5ead9"
SOFT_RED = "#f7e7e4"

FONT_DIR = Path("C:/Windows/Fonts")


def font(size, bold=False):
    name = "segoeuib.ttf" if bold else "segoeui.ttf"
    return ImageFont.truetype(str(FONT_DIR / name), size)


F = {
    "eyebrow": font(18, True),
    "title": font(48, True),
    "note": font(22),
    "h2": font(36, True),
    "h3": font(30, True),
    "body": font(22),
    "small": font(18),
    "tiny": font(15, True),
    "label": font(24, True),
}


def text_size(draw, text, fnt):
    box = draw.textbbox((0, 0), text, font=fnt)
    return box[2] - box[0], box[3] - box[1]


def center_text(draw, box, text, fnt, fill=INK):
    x1, y1, x2, y2 = box
    tw, th = text_size(draw, text, fnt)
    draw.text((x1 + (x2 - x1 - tw) / 2, y1 + (y2 - y1 - th) / 2 - 2), text, font=fnt, fill=fill)


def base():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((44, 44, W - 44, H - 44), radius=26, fill=SURFACE, outline=LINE, width=2)
    return img, d


def header(d, eyebrow, title, note=None, badge=None):
    d.text((78, 78), eyebrow.upper(), font=F["eyebrow"], fill=FOREST)
    d.text((78, 110), title, font=F["title"], fill=INK)
    if note:
        d.multiline_text((900, 88), note, font=F["note"], fill=MUTED, spacing=8)
    if badge:
        x, y = 1088, 82
        d.rounded_rectangle((x, y, x + 210, y + 46), radius=23, fill=SOFT_GREEN)
        center_text(d, (x, y, x + 210, y + 46), badge, F["small"], FOREST)


def arrow(d, start, end, color, width=6):
    x1, y1 = start
    x2, y2 = end
    d.line((x1, y1, x2, y2), fill=color, width=width)
    if x2 >= x1:
        pts = [(x2, y2), (x2 - 16, y2 - 10), (x2 - 16, y2 + 10)]
    else:
        pts = [(x2, y2), (x2 + 16, y2 - 10), (x2 + 16, y2 + 10)]
    d.polygon(pts, fill=color)


def draw_gof():
    img, d = base()
    header(d, "Pattern Map", "Three Questions Before 23 Names", "Object creation, object composition,\nand responsibility flow are the first anchors.")
    cards = [
        ("Creational", "Who creates objects?", FOREST, SOFT_GREEN),
        ("Structural", "How do objects fit?", BLUE, SOFT_BLUE),
        ("Behavioral", "Where does behavior flow?", AMBER, SOFT_AMBER),
    ]
    x0, y0, cw, ch, gap = 78, 220, 398, 470, 24
    for i, (title, subtitle, color, soft) in enumerate(cards):
        x = x0 + i * (cw + gap)
        d.rounded_rectangle((x, y0, x + cw, y0 + ch), radius=22, fill="#fbfcfa", outline=LINE, width=2)
        d.rounded_rectangle((x, y0, x + cw, y0 + 10), radius=6, fill=color)
        d.text((x + 28, y0 + 42), title, font=F["h2"], fill=INK)
        d.text((x + 28, y0 + 92), subtitle, font=F["body"], fill=MUTED)
        field = (x + 34, y0 + 148, x + cw - 34, y0 + ch - 34)
        d.rounded_rectangle(field, radius=18, fill=soft, outline=color, width=2)
        cx = x + cw / 2
        if title == "Creational":
            d.rounded_rectangle((cx - 45, y0 + 206, cx + 45, y0 + 270), radius=12, fill=SURFACE, outline=color, width=5)
            d.line((cx, y0 + 270, cx, y0 + 326), fill=color, width=5)
            d.line((cx - 118, y0 + 326, cx + 118, y0 + 326), fill=color, width=5)
            for bx in (cx - 146, cx - 44, cx + 58):
                d.line((bx + 28, y0 + 326, bx + 28, y0 + 358), fill=color, width=5)
                d.rounded_rectangle((bx, y0 + 358, bx + 90, y0 + 415), radius=10, fill=SURFACE, outline=color, width=4)
        elif title == "Structural":
            d.rounded_rectangle((cx - 58, y0 + 215, cx + 58, y0 + 285), radius=12, fill=SURFACE, outline=color, width=5)
            d.ellipse((cx - 18, y0 + 312, cx + 18, y0 + 348), fill=color)
            d.line((cx, y0 + 285, cx, y0 + 312), fill=color, width=5)
            d.line((cx, y0 + 348, cx, y0 + 382), fill=color, width=5)
            d.line((cx - 92, y0 + 382, cx + 92, y0 + 382), fill=color, width=5)
            for bx in (cx - 142, cx + 52):
                d.rounded_rectangle((bx, y0 + 394, bx + 90, y0 + 434), radius=9, fill=SURFACE, outline=color, width=4)
        else:
            for bx in (x + 72, x + 170, x + 268):
                d.rounded_rectangle((bx, y0 + 218, bx + 64, y0 + 270), radius=10, fill=SURFACE, outline=color, width=4)
            arrow(d, (x + 138, y0 + 244), (x + 168, y0 + 244), color, 4)
            arrow(d, (x + 236, y0 + 244), (x + 266, y0 + 244), color, 4)
            d.line((x + 300, y0 + 270, x + 300, y0 + 344, x + 168, y0 + 344), fill=color, width=5)
            arrow(d, (x + 170, y0 + 344), (x + 148, y0 + 344), color, 4)
            d.rounded_rectangle((x + 74, y0 + 318, x + 148, y0 + 380), radius=10, fill=SURFACE, outline=color, width=4)
    img.save(OUT / "gof-pattern-categories-clean.png")


def draw_creational():
    img, d = base()
    header(d, "Creational Patterns", "Five Ways to Control Object Birth", badge="Java + UVM lens")
    rows = [
        ("Factory Method", "Keep construction call stable.", "choose type", FOREST, SOFT_GREEN),
        ("Abstract Factory", "Select compatible products together.", "family", BLUE, SOFT_BLUE),
        ("Builder", "Assemble complex configuration safely.", "step-by-step", AMBER, SOFT_AMBER),
        ("Prototype", "Start from an existing object.", "clone", BLUE, SOFT_BLUE),
        ("Singleton", "Expose one global access point.", "one instance", RED, SOFT_RED),
    ]
    x, y, rw, rh, gap = 78, 182, 1244, 96, 16
    for idx, (name, desc, label, color, soft) in enumerate(rows):
        yy = y + idx * (rh + gap)
        d.rounded_rectangle((x, yy, x + rw, yy + rh), radius=19, fill="#fbfcfa", outline=LINE, width=2)
        d.rounded_rectangle((x + 22, yy + 16, x + 96, yy + 90), radius=18, fill=soft)
        icon_x, icon_y = x + 59, yy + 53
        if idx == 0:
            d.rounded_rectangle((icon_x - 22, icon_y - 16, icon_x + 22, icon_y + 18), radius=8, outline=color, width=4)
            d.line((icon_x - 12, icon_y - 16, icon_x - 12, icon_y - 26, icon_x + 12, icon_y - 26, icon_x + 12, icon_y - 16), fill=color, width=4)
        elif idx == 1:
            d.rectangle((icon_x - 26, icon_y + 4, icon_x - 8, icon_y + 22), outline=color, width=4)
            d.rectangle((icon_x + 8, icon_y + 4, icon_x + 26, icon_y + 22), outline=color, width=4)
            d.line((icon_x - 17, icon_y + 4, icon_x - 17, icon_y - 20, icon_x + 17, icon_y - 20, icon_x + 17, icon_y + 4), fill=color, width=4)
        elif idx == 2:
            for ox, oy in [(-24, 10), (-4, -4), (18, -24)]:
                d.rectangle((icon_x + ox, icon_y + oy, icon_x + ox + 18, icon_y + oy + 18), outline=color, width=4)
            arrow(d, (icon_x - 4, icon_y + 19), (icon_x + 14, icon_y + 5), color, 3)
        elif idx == 3:
            d.rounded_rectangle((icon_x - 26, icon_y - 24, icon_x + 4, icon_y + 16), radius=5, outline=color, width=4)
            d.rounded_rectangle((icon_x - 2, icon_y - 8, icon_x + 28, icon_y + 32), radius=5, outline=color, width=4)
        else:
            d.rounded_rectangle((icon_x - 26, icon_y - 10, icon_x + 26, icon_y + 28), radius=9, outline=color, width=4)
            d.arc((icon_x - 16, icon_y - 36, icon_x + 16, icon_y), start=180, end=360, fill=color, width=4)
            d.ellipse((icon_x - 4, icon_y + 5, icon_x + 4, icon_y + 13), fill=color)
        d.text((x + 136, yy + 22), name, font=F["h3"], fill=INK)
        d.text((x + 136, yy + 62), desc, font=F["small"], fill=MUTED)
        d.text((x + 910, yy + 34), label, font=F["label"], fill=color)
    img.save(OUT / "creational-patterns-map-clean.png")


def draw_uvm():
    img, d = base()
    header(d, "UVM Lens", "Creation, Configuration, and Phases", "Read patterns through hierarchy,\nlifecycle, and scoped configuration.")
    hx, hy, hw, hh = 78, 188, 880, 510
    d.rounded_rectangle((hx, hy, hx + hw, hy + hh), radius=22, fill="#fbfcfa", outline=LINE, width=2)

    def box(x, y, w, h, title, sub=None, outline=LINE, fill=SURFACE):
        d.rounded_rectangle((x, y, x + w, y + h), radius=14, fill=fill, outline=outline, width=2)
        tw, th = text_size(d, title, F["label"])
        d.text((x + (w - tw) / 2, y + 16), title, font=F["label"], fill=INK)
        if sub:
            sw, sh = text_size(d, sub, F["tiny"])
            d.text((x + (w - sw) / 2, y + 50), sub, font=F["tiny"], fill=MUTED)

    test = (430, 222, 210, 78)
    env = (290, 350, 500, 92)
    agent = (210, 502, 300, 124)
    driver = (236, 548, 114, 54)
    monitor = (374, 548, 114, 54)
    scoreboard = (660, 516, 210, 102)
    dut = (410, 652, 210, 58)
    box(*test, "Test", "selects variation", outline="#b9d2c5", fill="#f4faf6")
    box(*env, "Env", "builds structure", outline="#d9c9ad", fill="#fffaf1")
    box(*agent, "Agent", outline="#b8cfe2", fill="#f4f8fc")
    box(*driver, "Driver")
    box(*monitor, "Monitor")
    box(*scoreboard, "Scoreboard", outline="#d4c8e8", fill="#f8f5fd")
    box(*dut, "DUT", outline="#efc1bb", fill="#fff5f3")
    d.line((535, 300, 535, 350), fill=MUTED, width=3)
    d.line((535, 442, 535, 502), fill=MUTED, width=3)
    d.line((360, 626, 360, 652), fill=MUTED, width=3)
    d.line((510, 577, 660, 577), fill=MUTED, width=3)
    arrow(d, (150, 275), (426, 255), FOREST, 6)
    d.rounded_rectangle((128, 220, 326, 262), radius=21, fill=SOFT_GREEN)
    center_text(d, (128, 220, 326, 262), "factory override", F["small"], FOREST)
    arrow(d, (680, 272), (520, 500), BLUE, 6)
    d.rounded_rectangle((666, 222, 792, 264), radius=21, fill=SOFT_BLUE)
    center_text(d, (666, 222, 792, 264), "config_db", F["small"], BLUE)

    px, py = 990, 188
    for i, phase in enumerate(["build_phase", "connect_phase", "run_phase"]):
        yy = py + i * 170
        d.rounded_rectangle((px, yy, px + 332, yy + 146), radius=20, fill=SURFACE, outline=LINE, width=2)
        center_text(d, (px, yy, px + 332, yy + 146), phase, font(30, True), AMBER)
    img.save(OUT / "uvm-factory-config-flow-clean.png")


if __name__ == "__main__":
    draw_gof()
    draw_creational()
    draw_uvm()
    print("generated clean diagram PNGs")
