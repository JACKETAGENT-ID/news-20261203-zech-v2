#!/usr/bin/env python3
"""Draw the front page for news-image-20261203 (zech v2).

Classic white-paper newspaper front page: masthead, numbers strip,
3 big lead cards, 10 small cards, world map with numbered pins,
16 more briefs, a DATE CHECK box and a footer.
Everything is drawn with PIL shapes and system fonts -- no photos.
Run: python3 draw_frontpage.py  -> writes entry.png (1024x1024).
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (253, 252, 246)
INK = (17, 17, 17)
RED = (176, 30, 30)
GRAY = (85, 85, 85)
LIGHT = (237, 234, 224)
MID = (200, 196, 184)
BLUE = (220, 232, 240)
SEA = (214, 228, 238)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, leading, color=INK, max_lines=None):
    lines = wrap(draw, text, fnt, max_w)
    if max_lines:
        lines = lines[:max_lines]
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=color)
        y += leading
    return y


def hrule(draw, x0, x1, y, width=1, color=INK):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


def badge(draw, x, y, label, fill):
    f = font(SANS_B, 9)
    w = int(draw.textlength(label, font=f)) + 10
    draw.rounded_rectangle([x, y, x + w, y + 14], radius=3, fill=fill)
    draw.text((x + 5, y + 2), label, font=f, fill=(255, 255, 255))
    return w


def _scene(draw, box, kind):
    """Small drawn illustration inside box (x0, y0, x1, y1)."""
    x0, y0, x1, y1 = box
    cx = (x0 + x1) // 2
    if kind == "kyiv":
        draw.rectangle(box, fill=(58, 62, 80))
        draw.polygon([(x0 + 20, y1), (x0 + 20, y0 + 28), (x0 + 60, y0 + 28),
                      (x0 + 60, y1)], fill=(120, 122, 140))
        draw.polygon([(x0 + 70, y1), (x0 + 70, y0 + 16), (x0 + 110, y0 + 16),
                      (x0 + 110, y1)], fill=(150, 152, 168))
        draw.polygon([(x0 + 120, y1), (x0 + 120, y0 + 34), (x0 + 170, y0 + 34),
                      (x0 + 170, y1)], fill=(96, 98, 116))
        for sx in (x0 + 150, x0 + 175, x0 + 95):
            draw.ellipse([sx, y0 + 4, sx + 16, y0 + 20], fill=(255, 190, 60))
            draw.ellipse([sx + 4, y0 + 8, sx + 12, y0 + 16], fill=(255, 120, 30))
        draw.rectangle([x0, y1 - 6, x1, y1], fill=(30, 30, 38))
    elif kind == "beijing":
        draw.rectangle(box, fill=(150, 30, 30))
        draw.rectangle([x0, y0 + 18, x1, y0 + 24], fill=(212, 175, 55))
        draw.rectangle([x0, y1 - 10, x1, y1], fill=(90, 16, 16))
        for i in range(5):
            px = x0 + 18 + i * 52
            draw.rectangle([px, y0 + 34, px + 26, y1 - 10], fill=(212, 175, 55))
        draw.ellipse([cx - 26, y0 + 30, cx + 26, y0 + 82], fill=(255, 215, 0))
        draw.text((cx - 8, y0 + 48), "*", font=font(SANS_B, 28),
                  fill=(150, 30, 30))
    elif kind == "climate":
        draw.rectangle(box, fill=(30, 90, 130))
        draw.ellipse([cx - 34, y0 + 12, cx + 34, y0 + 80], fill=(255, 200, 60))
        draw.rectangle([x0, y0 + 62, x1, y1], fill=(20, 60, 90))
        for i in range(4):
            px = x0 + 14 + i * 60
            draw.polygon([(px, y0 + 62), (px + 12, y0 + 30),
                          (px + 24, y0 + 62)], fill=(200, 60, 40))
        draw.line([(x0 + 10, y0 + 22), (x1 - 10, y0 + 10)], fill=(255, 255, 255),
                  width=2)
    elif kind == "boat":
        draw.rectangle(box, fill=(40, 90, 130))
        draw.polygon([(x0 + 60, y0 + 40), (x0 + 200, y0 + 40),
                      (x0 + 180, y0 + 62), (x0 + 80, y0 + 62)], fill=(120, 70, 40))
        draw.line([(x0 + 130, y0 + 40), (x0 + 130, y0 + 12)], fill=(255, 255, 255),
                  width=3)
        draw.polygon([(x0 + 130, y0 + 12), (x0 + 165, y0 + 36), (x0 + 130, y0 + 36)],
                     fill=(240, 240, 240))
        for i in range(3):
            draw.arc([x0 + 20 + i * 80, y0 + 64, x0 + 70 + i * 80, y0 + 84],
                     0, 180, fill=(255, 255, 255), width=2)
    elif kind == "riyadh":
        draw.rectangle(box, fill=(70, 60, 90))
        draw.polygon([(x0 + 90, y1), (x0 + 90, y0 + 14), (x0 + 150, y0 + 14),
                      (x0 + 150, y1)], fill=(170, 170, 185))
        draw.polygon([(x0 + 160, y1), (x0 + 160, y0 + 30), (x0 + 205, y0 + 30),
                      (x0 + 205, y1)], fill=(140, 140, 155))
        draw.ellipse([x0 + 168, y0 + 6, x0 + 196, y0 + 34], fill=(255, 170, 40))
        draw.polygon([(x0 + 40, y0 + 20), (x0 + 70, y0 + 34), (x0 + 40, y0 + 48)],
                     fill=(255, 220, 120))
    elif kind == "senate":
        draw.rectangle(box, fill=(40, 50, 90))
        for i in range(5):
            px = x0 + 14 + i * 44
            draw.rectangle([px, y0 + 46, px + 30, y1 - 8], fill=(200, 200, 210))
            draw.ellipse([px + 4, y0 + 28, px + 26, y0 + 50], fill=(230, 200, 160))
        draw.rectangle([x0, y1 - 8, x1, y1], fill=(120, 30, 30))
    elif kind == "iran":
        draw.rectangle(box, fill=(30, 70, 60))
        draw.polygon([(x0 + 40, y0 + 50), (x0 + 150, y0 + 50), (x0 + 130, y0 + 68),
                      (x0 + 60, y0 + 68)], fill=(90, 90, 95))
        draw.rectangle([x0 + 80, y0 + 20, x0 + 110, y0 + 50], fill=(120, 120, 125))
        draw.ellipse([x0 + 165, y0 + 10, x0 + 195, y0 + 40], fill=(255, 210, 80))
        draw.line([(x0 + 10, y0 + 70), (x1 - 10, y0 + 70)], fill=(255, 255, 255),
                  width=2)
    elif kind == "church":
        draw.rectangle(box, fill=(120, 100, 70))
        draw.polygon([(x0 + 80, y1), (x0 + 80, y0 + 22), (x0 + 100, y0 + 8),
                      (x0 + 120, y0 + 22), (x0 + 120, y1)], fill=(240, 235, 220))
        draw.rectangle([x0 + 60, y0 + 40, x0 + 140, y1], fill=(225, 218, 200))
        draw.ellipse([cx - 8, y0 + 52, cx + 8, y0 + 68], fill=(150, 30, 30))
        draw.rectangle([x0, y1 - 6, x1, y1], fill=(80, 65, 45))
    elif kind == "haiti":
        draw.rectangle(box, fill=(60, 90, 60))
        for i in range(3):
            px = x0 + 30 + i * 60
            draw.ellipse([px, y0 + 26, px + 22, y0 + 48], fill=(230, 200, 160))
            draw.rectangle([px + 2, y0 + 48, px + 20, y1 - 10], fill=(40, 70, 40))
        draw.rectangle([x0, y1 - 10, x1, y1], fill=(50, 50, 50))
    elif kind == "space":
        draw.rectangle(box, fill=(10, 12, 40))
        for sx, sy in [(x0 + 20, y0 + 12), (x0 + 90, y0 + 30), (x0 + 160, y0 + 10),
                       (x0 + 60, y0 + 44), (x0 + 130, y0 + 48)]:
            draw.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))
        draw.ellipse([cx - 26, y0 + 22, cx + 26, y0 + 74], fill=(200, 200, 210))
        draw.ellipse([cx - 18, y0 + 30, cx + 2, y0 + 50], fill=(160, 160, 175))
        draw.ellipse([cx + 6, y0 + 52, cx + 18, y0 + 64], fill=(160, 160, 175))
    elif kind == "hunger":
        draw.rectangle(box, fill=(190, 160, 110))
        draw.ellipse([cx - 30, y0 + 14, cx + 30, y0 + 74], fill=(255, 220, 120))
        draw.rectangle([x0, y0 + 58, x1, y1], fill=(150, 110, 60))
        for i in range(4):
            px = x0 + 16 + i * 48
            draw.line([(px, y0 + 58), (px + 10, y0 + 40)], fill=(120, 80, 30),
                      width=3)
    elif kind == "sea":
        draw.rectangle(box, fill=(50, 100, 140))
        draw.polygon([(x0 + 40, y0 + 44), (x0 + 120, y0 + 44), (x0 + 100, y0 + 62),
                      (x0 + 60, y0 + 62)], fill=(120, 120, 125))
        draw.rectangle([x0 + 70, y0 + 16, x0 + 90, y0 + 44], fill=(150, 150, 155))
        draw.ellipse([x0 + 150, y0 + 8, x0 + 180, y0 + 38], fill=(255, 200, 80))
        for i in range(2):
            draw.arc([x0 + 20 + i * 90, y0 + 62, x0 + 70 + i * 90, y0 + 82],
                     0, 180, fill=(255, 255, 255), width=2)
    else:  # markets
        draw.rectangle(box, fill=(20, 60, 50))
        pts = [(x0 + 10, y0 + 50), (x0 + 50, y0 + 30), (x0 + 90, y0 + 44),
               (x0 + 130, y0 + 20), (x0 + 170, y0 + 36), (x0 + 205, y0 + 62)]
        draw.line(pts, fill=(255, 80, 60), width=3, joint="curve")
        draw.line([(x0 + 10, y0 + 62), (x1 - 10, y0 + 62)], fill=(255, 255, 255),
                  width=1)


def mini_scene(draw, box, kind):
    """Render the scene at fixed size, then scale into the target box."""
    tmp = Image.new("RGB", (260, 84), (255, 255, 255))
    td = ImageDraw.Draw(tmp)
    _scene(td, (0, 0, 260, 84), kind)
    x0, y0, x1, y1 = box
    tmp = tmp.resize((max(1, x1 - x0), max(1, y1 - y0)), Image.LANCZOS)
    _BASE.paste(tmp, (x0, y0))


_BASE = None  # base PIL image, set in main() so scenes can paste into it


LEADS = [
    dict(n="1", kick="UKRAINE · WAR", scene="kyiv",
         head="Ukraine counts 25 dead from Wednesday's strikes",
         body="German embassy and National Opera hit in Kyiv; 90+ hurt. Obolon mall strike kills 4 more.",
         why="Strikes now hit embassies; NATO warns the war could spread.",
         src="BBC · REUTERS", conf=("CONFIRMED", RED)),
    dict(n="2", kick="CHINA · NORTH KOREA", scene="beijing",
         head="Kim Jong Un ends China state visit, heads home",
         body="Seoul's spy agency expected him back Thursday after talks with Xi; his first trip billed a 'state visit'.",
         why="Closer Beijing–Pyongyang ties before the G20 in Miami.",
         src="YONHAP · NIS", conf=("REPORTED", (150, 110, 20))),
    dict(n="3", kick="GLOBAL · CLIMATE", scene="climate",
         head="November is first month past 2°C of warming",
         body="AFP analysis of Copernicus data; daily record of 2.24°C above 1850–1900 on 23 November.",
         why="A month, not the long-term average Paris counts.",
         src="AFP · COPERNICUS", conf=("REPORTED", (150, 110, 20))),
]

NUMBERS = [
    ("25", "killed across Ukraine"),
    ("224", "feared dead off Mauritania"),
    ("2°C+", "November above pre-industrial"),
    ("20:14", "UTC Europa Clipper passes Earth"),
    ("19 mn", "acutely hungry in Sudan"),
    ("−208", "Dow futures, points"),
]


def draw_masthead(d):
    d.text((512, 10), "THE WORLD IN ONE DAY", font=font(SANS_B, 13),
           fill=RED, anchor="ma")
    d.text((512, 28), "Thursday 3 December 2026", font=font(SERIF_B, 42),
           fill=INK, anchor="ma")
    hrule(d, 12, 1012, 78, 2)
    d.text((512, 84), "29 STORIES  ·  20+ COUNTRIES  ·  EVERY STORY SOURCED  ·  TIMES UTC UNLESS MARKED",
           font=font(SANS_B, 11), fill=GRAY, anchor="ma")
    hrule(d, 12, 1012, 102, 1)


def draw_numbers(d):
    d.text((12, 108), "THURSDAY IN NUMBERS", font=font(SANS_B, 11), fill=INK)
    y = 124
    bw = (1000 - 5 * 6) // 6
    for i, (num, label) in enumerate(NUMBERS):
        x = 12 + i * (bw + 6)
        d.rectangle([x, y, x + bw, y + 30], outline=MID, fill=LIGHT)
        d.text((x + 6, y + 1), num, font=font(SERIF_B, 15), fill=RED)
        d.text((x + 6, y + 17), label, font=font(SANS, 9), fill=INK)


def draw_lead(d, x, y, w, h, card):
    d.rectangle([x, y, x + w, y + h], outline=INK, width=1, fill=(255, 255, 255))
    mini_scene(d, (x + 1, y + 1, x + w - 1, y + 82), card["scene"])
    yy = y + 88
    d.text((x + 8, yy), card["n"] + "  ·  " + card["kick"], font=font(SANS_B, 10),
           fill=RED)
    yy += 15
    yy = para(d, x + 8, yy, card["head"], font(SERIF_B, 17), w - 16, 19,
              max_lines=2)
    yy += 2
    yy = para(d, x + 8, yy, card["body"], font(SANS, 11), w - 16, 13,
              max_lines=2)
    yy += 3
    d.line([(x + 8, yy), (x + w - 8, yy)], fill=MID, width=1)
    yy += 4
    yy = para(d, x + 8, yy, "WHY IT MATTERS: " + card["why"],
              font(SANS, 10), w - 16, 12, max_lines=2)
    yy += 2
    label, color = card["conf"]
    d.text((x + 8, y + h - 16), card["src"], font=font(SANS, 9), fill=GRAY)
    f9 = font(SANS_B, 9)
    bw = int(d.textlength(label, font=f9)) + 10
    badge(d, x + w - 8 - bw, y + h - 17, label, color)


SMALL = [
    dict(n="4", kick="AFRICA · MIGRATION", scene="boat",
         head="Up to 224 feared dead off Mauritania",
         body="~395 Senegal for the Canaries; 171 survived. Toll disputed.",
         src="BBC", conf=("REPORTED", (150, 110, 20))),
    dict(n="5", kick="SAUDI ARABIA", scene="riyadh",
         head="Houthi missile debris hits Riyadh tower",
         body="Intercepted over the capital; an office block is hit; 4 injured.",
         src="ARAB NEWS · SPA", conf=("CONFIRMED", RED)),
    dict(n="6", kick="UNITED STATES · TECH", scene="senate",
         head="Nvidia's Huang faces Senate on chips",
         body="Banking Committee asks if AI chips slipped past export curbs.",
         src="AL JAZEERA", conf=("TODAY", (40, 90, 140))),
    dict(n="7", kick="IRAN · ENERGY", scene="iran",
         head="Iran vows to break the US naval blockade",
         body="Dollar at 305,200 tomans; 33 Hormuz ship strikes in Nov.",
         src="GUARDIAN", conf=("REPORTED", (150, 110, 20))),
    dict(n="8", kick="VATICAN · WEST BANK", scene="church",
         head="Pope condemns West Bank church attacks",
         body="Calls Taybeh church arson 'racist and anti-Christian'.",
         src="AP", conf=("CONFIRMED", RED)),
    dict(n="9", kick="HAITI · SECURITY", scene="haiti",
         head="Salvadoran troops move on Haiti's gangs",
         body="Push to retake gang-held ground near Port-au-Prince.",
         src="FRANCE 24", conf=("REPORTED", (150, 110, 20))),
    dict(n="10", kick="SPACE · SCIENCE", scene="space",
         head="Europa Clipper skims past Earth tonight",
         body="20:14 UTC, 3,200 km over the Atlantic, west of Africa; slingshot to Jupiter.",
         src="NASA JPL", conf=("FORECAST", (40, 90, 140))),
    dict(n="11", kick="AFRICA · HUNGER", scene="hunger",
         head="UN warns famine risk is rising in Africa",
         body="Sudan: 19 million acutely hungry; Somalia: 1.5 million.",
         src="UN · AL JAZEERA", conf=("OFFICIAL", (30, 100, 60))),
    dict(n="12", kick="EAST ASIA · SECURITY", scene="sea",
         head="Japan rejects China's East China Sea claims",
         body="Beijing sets combat-ready air patrols near the Senkakus.",
         src="SCMP · BLOOMBERG", conf=("REPORTED", (150, 110, 20))),
    dict(n="13", kick="MARKETS", scene="markets",
         head="Wall Street futures slip as AI stocks sold",
         body="Ends a 7-day Dow run; Salesforce −10% after hours.",
         src="INVESTOPEDIA", conf=("REPORTED", (150, 110, 20))),
]

ALSO = [
    ("14", "KYIV", "Mall strike in Obolon kills 4", "REUTERS"),
    ("15", "US SENATE", "Epstein files bill passes unanimously", "ONETURN"),
    ("16", "US NSA", "AI finds threaten encryption", "K. HERALD"),
    ("17", "CLIMATE", "WMO: El Niño to last through March", "UN"),
    ("18", "ITALY", "Salvini: 'Islamic hatred' top problem", "AJ"),
    ("19", "HORN", "'97 killed' strike claim unverified", "FACT-CHECK"),
    ("20", "BANGLADESH", "ADB lends $350M for schools", "ADB"),
    ("21", "US DATA", "Jobless claims 08:30, ISM 10:00 ET", "TODAY"),
    ("22", "KHARKIV", "6 killed at a bus station", "BBC"),
    ("23", "YEMEN", "Houthis claim 124 Saudi strikes", "CLAIM"),
    ("24", "CAMBODIA", "3 ships with N. Korean cargo seized", "US DOC"),
    ("25", "UN", "UAE candidate puts Sudan first in SG race", "AJ"),
    ("26", "ETHIOPIA", "Abiy's Eritrea remark draws fire", "ADDIS"),
    ("27", "MEXICO", "Baja California floods: evacuations", "WIRES"),
    ("28", "NVIDIA", "Shares −2.4% premarket, $148.12", "FINNHUB"),
    ("29", "NEPAL", "Plan to declare 3,915 missing dead", "ANNAPURNA"),
]

LEFT_OUT = [
    "Kim Keon Hee term upheld 19 Nov",
    "Fort Hood execution stayed 1 Dec",
    "UAE left Sudan Quad 2 Dec",
    "PNG Bougainville vote 2 Dec",
    "Warren Buffett died 1 Dec (96)",
    "Spain voted 29 Nov",
    "Estonia shut its Russia crossings 30 Nov",
    "Kyiv was struck 2 Dec",
    "Kim arrived in Beijing 1 Dec",
    "Gaza's nine killed was 26 Nov",
    "Alaska 7.5 quake 29–30 Nov",
    "Mexico 6.8 quake 30 Nov",
    "Gaia DR4 unveiled 2 Dec",
    "Gukesh Game 7 was 2 Dec",
    "China's space-weapon test fired in October",
]

PINS = [(1, 30.5, 50.4), (2, 116.4, 39.9), (3, 6.0, 46.0), (4, -16.0, 20.0),
        (5, 44.0, 18.0), (6, -77.0, 38.9), (7, 55.0, 40.0), (8, 33.0, 38.0),
        (9, -72.3, 18.5), (10, -25.0, 5.0), (11, 28.0, 8.0),
        (12, 128.0, 18.0), (13, -68.0, 45.0)]

CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 70),
     (-80, 73), (-75, 62), (-60, 55), (-55, 47), (-65, 44), (-75, 35),
     (-80, 32), (-85, 30), (-90, 21), (-97, 16), (-105, 20), (-115, 28),
     (-125, 40), (-125, 48), (-135, 58), (-155, 58), (-165, 60)],
    [(-80, 10), (-70, 12), (-60, 8), (-50, 5), (-35, -5), (-40, -20),
     (-48, -28), (-58, -35), (-65, -45), (-70, -52), (-73, -40),
     (-73, -20), (-80, -5)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28),
     (40, 15), (48, 11), (51, 12), (44, 0), (40, -10), (35, -18),
     (32, -28), (26, -34), (18, -35), (12, -18), (9, -1), (9, 4),
     (-8, 5), (-15, 12)],
    [(-10, 36), (0, 44), (-2, 48), (5, 53), (8, 57), (18, 56), (21, 55),
     (28, 59), (30, 62), (40, 68), (55, 68), (70, 72), (90, 75), (110, 74),
     (130, 72), (160, 70), (178, 66), (170, 60), (158, 52), (142, 50),
     (140, 40), (130, 35), (122, 30), (110, 20), (105, 8), (100, 8),
     (95, 15), (90, 22), (80, 15), (75, 8), (70, 20), (60, 25), (55, 26),
     (50, 29), (48, 30), (42, 36), (36, 36), (30, 36), (26, 38), (22, 36),
     (18, 40), (12, 44), (8, 44), (3, 43), (-2, 37), (-9, 37)],
    [(113, -22), (114, -30), (115, -35), (124, -33), (129, -32), (135, -35),
     (140, -38), (145, -38), (150, -37), (153, -27), (150, -22),
     (146, -19), (142, -11), (136, -12), (132, -12), (126, -14),
     (122, -17), (118, -20)],
]


def draw_small(d, x, y, w, h, card):
    d.rectangle([x, y, x + w, y + h], outline=INK, width=1, fill=(255, 255, 255))
    mini_scene(d, (x + 1, y + 1, x + w - 1, y + 40), card["scene"])
    yy = y + 44
    d.text((x + 6, yy), card["n"] + " · " + card["kick"], font=font(SANS_B, 8),
           fill=RED)
    yy += 11
    yy = para(d, x + 6, yy, card["head"], font(SERIF_B, 12), w - 12, 13,
              max_lines=2)
    yy += 1
    yy = para(d, x + 6, yy, card["body"], font(SANS, 9), w - 12, 11,
              max_lines=2)
    label, color = card["conf"]
    f8 = font(SANS_B, 8)
    bw = int(d.textlength(label, font=f8)) + 8
    d.text((x + 6, y + h - 13), card["src"], font=font(SANS, 8), fill=GRAY)
    d.rounded_rectangle([x + w - 6 - bw, y + h - 14, x + w - 6, y + h - 2],
                        radius=2, fill=color)
    d.text((x + w - 6 - bw + 4, y + h - 13), label, font=f8,
           fill=(255, 255, 255))


def draw_map(d):
    d.text((12, 652), "WHERE IT HAPPENED — 13 STORIES PINNED",
           font=font(SANS_B, 11), fill=INK)
    mx0, my0, mx1, my1 = 12, 668, 1012, 756
    d.rectangle([mx0, my0, mx1, my1], fill=SEA, outline=INK)
    for poly in CONTINENTS:
        pts = [(mx0 + (lon + 180) / 360 * (mx1 - mx0),
                my0 + (85 - lat) / 145 * (my1 - my0)) for lon, lat in poly]
        d.polygon(pts, fill=(235, 228, 205), outline=(150, 145, 130))
    for n, lon, lat in PINS:
        px = mx0 + (lon + 180) / 360 * (mx1 - mx0)
        py = my0 + (85 - lat) / 145 * (my1 - my0)
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED,
                  outline=(255, 255, 255), width=1)
        d.text((px, py - 1), str(n), font=font(SANS_B, 9), fill=(255, 255, 255),
               anchor="mm")


def draw_also(d):
    d.text((12, 764), "ALSO ON THURSDAY 3 DECEMBER — 16 MORE",
           font=font(SANS_B, 11), fill=INK)
    hrule(d, 12, 1012, 779, 1)
    for i, (n, tag, text, src) in enumerate(ALSO):
        col = i % 2
        row = i // 2
        x = 12 + col * 500
        y = 784 + row * 13
        d.text((x, y), n + "  " + tag + " — ", font=font(SANS_B, 9), fill=RED)
        pre = n + "  " + tag + " — "
        pw = d.textlength(pre, font=font(SANS_B, 9))
        d.text((x + pw, y), text + "  ", font=font(SANS, 9), fill=INK)
        tw = d.textlength(text + "  ", font=font(SANS, 9))
        d.text((x + pw + tw, y), src, font=font(SANS, 8), fill=GRAY)


def draw_datecheck(d):
    y0 = 892
    d.rectangle([12, y0, 1012, y0 + 84], outline=INK, width=1, fill=LIGHT)
    d.text((22, y0 + 5), "NOT 3 DECEMBER, LEFT OUT  (DATE CHECK)",
           font=font(SANS_B, 11), fill=RED)
    for i, item in enumerate(LEFT_OUT):
        col = i % 3
        row = i // 3
        x = 22 + col * 330
        y = y0 + 22 + row * 11
        d.text((x, y), "×  " + item, font=font(SANS, 9), fill=INK)


def draw_footer(d):
    d.text((512, 984),
           "Every story above happened or was first reported on Thursday 3 December 2026 (any time zone).",
           font=font(SERIF_I, 10), fill=GRAY, anchor="ma")
    d.text((512, 997), "Scenes are drawn, not photographs.",
           font=font(SERIF_I, 10), fill=GRAY, anchor="ma")
    d.text((512, 1010),
           "CONFIRMED: 2+ outlets  ·  REPORTED: 1 outlet  ·  OFFICIAL  ·  TODAY / FORECAST: scheduled",
           font=font(SANS_B, 8), fill=INK, anchor="ma")


def main():
    global _BASE
    img = Image.new("RGB", (W, H), PAPER)
    _BASE = img
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_numbers(d)
    cw = (1000 - 2 * 8) // 3
    for i, card in enumerate(LEADS):
        draw_lead(d, 12 + i * (cw + 8), 160, cw, 226, card)
    sw = (1000 - 4 * 8) // 5
    for i, card in enumerate(SMALL):
        col, row = i % 5, i // 5
        draw_small(d, 12 + col * (sw + 8), 392 + row * 130, sw, 126, card)
    draw_map(d)
    draw_also(d)
    draw_datecheck(d)
    draw_footer(d)
    img.save("entry.png", optimize=True)
    print("saved entry.png", os.path.getsize("entry.png"), "bytes")


if __name__ == "__main__":
    main()
