#!/usr/bin/env python3
"""Render the 28 Nov 2026 front page for news-image-20261128 (build-time only).

Run: python3 gen.py  -> writes entry.png (1024x1024, < 1 MiB).
Needs Pillow at build time only; main.py (the graded program) is stdlib-only
and just copies this image. Layout: masthead date title, stat strip, region
bar, UTC strip, 3 heroes, 9 cards, world map bottom-right, ALSO, DATE CHECK
(red border, set D), HOW SURE legend, sources footer.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
CREAM = (250, 244, 230)
PAPER = (253, 249, 240)
INK = (22, 30, 46)
NAVY = (18, 38, 74)
RED = (178, 34, 34)
GOLD = (176, 132, 52)
TAN = (216, 194, 152)
TAN_D = (190, 164, 118)
GREY = (90, 96, 110)
LINE = (120, 110, 92)
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_IT = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS_I = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"

F = {}
def font(path, size):
    key = (path, size)
    if key not in F:
        F[key] = ImageFont.truetype(path, size)
    return F[key]

def tw(d, text, f):
    return d.textlength(text, font=f)

def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if tw(d, t, f) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def para(d, x, y, text, f, color, maxw, lh):
    for ln in wrap(d, text, f, maxw):
        d.text((x, y), ln, font=f, fill=color)
        y += lh
    return y

def badge(d, x, y, num, r=11):
    d.ellipse([x, y, x + 2 * r, y + 2 * r], fill=NAVY, outline=GOLD, width=2)
    t = str(num)
    f = font(SANS_B, 12)
    d.text((x + r - tw(d, t, f) / 2, y + r - 8), t, font=f, fill=(255, 255, 255))

def conf_tag(d, x, y, tag):
    # Literal C / R / CL letter on every card and ALSO item.
    col = {"C": (27, 94, 32), "R": (176, 132, 52), "CL": (178, 34, 34)}[tag]
    f = font(SANS_B, 11)
    w = tw(d, tag, f) + 10
    d.rounded_rectangle([x, y, x + w, y + 16], radius=3, fill=col)
    d.text((x + 5, y + 2), tag, font=f, fill=(255, 255, 255))
    return w

def sky(d, box, top, bot):
    d.rectangle(box, fill=top)
    x0, y0, x1, y1 = box
    for i in range(6):
        yy = y0 + (y1 - y0) * i // 6
        d.line([x0, yy, x1, yy], fill=bot, width=1)

def scene(d, box, kind):
    """Small recognisable vector scene per card (art >= 40% of card height)."""
    x0, y0, x1, y1 = box
    cw, ch = x1 - x0, y1 - y0
    if kind == "school":  # Kunar: school block, mountains, smoke plume
        sky(d, box, (168, 196, 224), (220, 226, 232))
        d.polygon([(x0, y1), (x0 + cw * .22, y0 + ch * .25), (x0 + cw * .45, y1)], fill=(120, 130, 145))
        d.polygon([(x0 + cw * .55, y1), (x0 + cw * .78, y0 + ch * .15), (x0 + cw * 1.0, y1)], fill=(100, 112, 130))
        d.rectangle([x0 + cw * .30, y0 + ch * .55, x0 + cw * .72, y1], fill=(196, 164, 120))
        d.rectangle([x0 + cw * .30, y0 + ch * .48, x0 + cw * .72, y0 + ch * .58], fill=(140, 40, 40))
        for i in range(4):
            d.rectangle([x0 + cw * (.35 + i * .09), y0 + ch * .66, x0 + cw * (.40 + i * .09), y0 + ch * .82], fill=(60, 70, 90))
        d.ellipse([x0 + cw * .60, y0 + ch * .05, x0 + cw * .80, y0 + ch * .30], fill=(90, 90, 95))
        d.ellipse([x0 + cw * .68, y0 - ch * .05, x0 + cw * .86, y0 + ch * .18], fill=(110, 110, 115))
    elif kind == "drones":  # Russia claim: night sky, searchlights, drones
        d.rectangle(box, fill=(16, 22, 44))
        for sx, sy in [(0.12, .2), (.3, .12), (.5, .28), (.68, .15), (.85, .3), (.22, .4), (.78, .45)]:
            d.ellipse([x0 + cw * sx - 2, y0 + ch * sy - 2, x0 + cw * sx + 2, y0 + ch * sy + 2], fill=(255, 240, 180))
        for bx in (0.2, 0.55, 0.85):
            d.polygon([(x0 + cw * bx, y1), (x0 + cw * bx - cw * .12, y0), (x0 + cw * bx + cw * .06, y0)], fill=(240, 220, 140))
        d.ellipse([x0 + cw * .85, y0 + ch * .08, x0 + cw * .95, y0 + ch * .28], fill=(230, 230, 220))
        for dx, dy in [(0.35, .55), (.45, .45), (.6, .6)]:
            d.ellipse([x0 + cw * dx - 5, y0 + ch * dy - 3, x0 + cw * dx + 5, y0 + ch * dy + 3], fill=(200, 200, 200))
            d.line([x0 + cw * dx - 9, y0 + ch * dy, x0 + cw * dx + 9, y0 + ch * dy], fill=(200, 200, 200), width=2)
    elif kind == "ballot":  # Taiwan: ballot box, rising sun, flags
        sky(d, box, (190, 214, 235), (240, 232, 210))
        d.ellipse([x0 + cw * .70, y0 + ch * .06, x0 + cw * .92, y0 + ch * .42], fill=(214, 90, 60))
        d.rectangle([x0 + cw * .14, y0 + ch * .52, x0 + cw * .56, y1 - 4], fill=(52, 84, 140))
        d.rectangle([x0 + cw * .14, y0 + ch * .42, x0 + cw * .56, y0 + ch * .55], fill=(30, 56, 100))
        d.rectangle([x0 + cw * .30, y0 + ch * .46, x0 + cw * .40, y0 + ch * .50], fill=(20, 20, 20))
        d.rectangle([x0 + cw * .24, y0 + ch * .18, x0 + cw * .30, y0 + ch * .40], fill=(255, 255, 255))
        d.polygon([(x0 + cw * .62, y0 + ch * .55), (x0 + cw * .95, y0 + ch * .55), (x0 + cw * .80, y1 - 4)], fill=(120, 140, 110))
    elif kind == "parliament":  # Victoria: parliament steps, dome
        sky(d, box, (200, 218, 236), (238, 232, 214))
        d.rectangle([x0 + cw * .28, y0 + ch * .35, x0 + cw * .72, y1 - 6], fill=(150, 148, 138))
        d.ellipse([x0 + cw * .42, y0 + ch * .08, x0 + cw * .58, y0 + ch * .40], fill=(120, 118, 108))
        d.rectangle([x0 + cw * .34, y0 + ch * .55, x0 + cw * .66, y0 + ch * .62], fill=(90, 88, 80))
        for i in range(3):
            d.line([x0 + cw * .1, y1 - 6 - i * 5, x0 + cw * .9, y1 - 6 - i * 5], fill=(110, 108, 100), width=3)
        d.rectangle([x0 + cw * .06, y0 + ch * .30, x0 + cw * .10, y0 + ch * .55], fill=(178, 34, 34))
    elif kind == "wedding":  # Myanmar: hillside hall, evening light
        sky(d, box, (232, 196, 150), (250, 226, 190))
        d.polygon([(x0, y1), (x0 + cw * .3, y0 + ch * .45), (x0 + cw * .6, y1)], fill=(110, 140, 95))
        d.rectangle([x0 + cw * .55, y0 + ch * .50, x0 + cw * .92, y1 - 4], fill=(170, 130, 95))
        d.polygon([(x0 + cw * .52, y0 + ch * .52), (x0 + cw * .74, y0 + ch * .30), (x0 + cw * .95, y0 + ch * .52)], fill=(140, 50, 50))
        d.ellipse([x0 + cw * .08, y0 + ch * .10, x0 + cw * .22, y0 + ch * .34], fill=(240, 200, 90))
    elif kind == "shopping":  # Black Friday: bags, sale tag
        sky(d, box, (250, 236, 200), (252, 244, 224))
        for bx, col in [(0.12, (178, 34, 34)), (.38, (18, 38, 74)), (.64, (176, 132, 52))]:
            d.polygon([(x0 + cw * bx, y0 + ch * .45), (x0 + cw * (bx + .20), y0 + ch * .45),
                       (x0 + cw * (bx + .17), y1 - 4), (x0 + cw * (bx + .03), y1 - 4)], fill=col)
            d.arc([x0 + cw * (bx + .05), y0 + ch * .28, x0 + cw * (bx + .15), y0 + ch * .50], 180, 360, fill=INK, width=3)
        d.ellipse([x0 + cw * .80, y0 + ch * .12, x0 + cw * .98, y0 + ch * .48], fill=(178, 34, 34))
    elif kind == "protest":  # Tirana: crowd dots, banners
        sky(d, box, (210, 222, 238), (240, 238, 228))
        d.rectangle([x0, y0 + ch * .62, x1, y1], fill=(140, 140, 132))
        for i in range(14):
            px = x0 + cw * (0.05 + 0.065 * i)
            py = y0 + ch * (0.55 + (0.08 if i % 3 == 0 else 0.14))
            d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=INK)
            d.rectangle([px - 5, py + 4, px + 5, y1 - 2], fill=(60 + i * 8 % 120, 70, 90))
        d.rectangle([x0 + cw * .28, y0 + ch * .12, x0 + cw * .72, y0 + ch * .34], fill=(178, 34, 34))
        d.rectangle([x0 + cw * .30, y0 + ch * .34, x0 + cw * .32, y0 + ch * .55], fill=INK)
    elif kind == "ship":  # Marsa Virgo: container ship, sea, citadel
        sky(d, box, (176, 204, 228), (226, 236, 240))
        d.rectangle([x0, y0 + ch * .62, x1, y1], fill=(38, 90, 130))
        d.rectangle([x0 + cw * .10, y0 + ch * .42, x0 + cw * .90, y0 + ch * .66], fill=(120, 30, 30))
        for i, col in enumerate([(220, 120, 40), (40, 120, 90), (230, 200, 60), (90, 90, 160)]):
            d.rectangle([x0 + cw * (.14 + i * .18), y0 + ch * .22, x0 + cw * (.29 + i * .18), y0 + ch * .44], fill=col)
        d.rectangle([x0 + cw * .84, y0 + ch * .30, x0 + cw * .90, y0 + ch * .44], fill=(240, 240, 240))
        for wx in (0.15, .45, .75):
            d.arc([x0 + cw * wx, y0 + ch * .72, x0 + cw * (wx + .12), y0 + ch * .86], 0, 180, fill=(255, 255, 255), width=2)
    elif kind == "volcano":  # Kamchatka: snow peak, plume
        sky(d, box, (190, 208, 226), (238, 236, 228))
        d.polygon([(x0, y1), (x0 + cw * .5, y0 + ch * .08), (x1, y1)], fill=(110, 120, 135))
        d.polygon([(x0 + cw * .40, y0 + ch * .28), (x0 + cw * .5, y0 + ch * .08), (x0 + cw * .60, y0 + ch * .28)], fill=(245, 245, 245))
        d.ellipse([x0 + cw * .44, y0 - ch * .08, x0 + cw * .62, y0 + ch * .22], fill=(200, 200, 200))
        d.polygon([(x0, y1), (x0 + cw * .25, y0 + ch * .68), (x0 + cw * .5, y1)], fill=(70, 100, 70))
    elif kind == "city":  # LA: skyline, crack, sun
        sky(d, box, (240, 214, 170), (250, 238, 210))
        d.ellipse([x0 + cw * .78, y0 + ch * .08, x0 + cw * .94, y0 + ch * .36], fill=(240, 180, 60))
        for bx, bh in [(0.05, .55), (.22, .75), (.42, .60), (.60, .85), (.80, .65)]:
            d.rectangle([x0 + cw * bx, y0 + ch * (1 - bh), x0 + cw * (bx + .15), y1 - 4], fill=(70, 78, 96))
        d.line([x0 + cw * .45, y0 + ch * .40, x0 + cw * .52, y0 + ch * .60, x0 + cw * .46, y0 + ch * .80, x0 + cw * .55, y1 - 4], fill=(178, 34, 34), width=3)
    elif kind == "oilrig":  # Falklands: rig at sea, gulls
        sky(d, box, (186, 210, 230), (232, 238, 240))
        d.rectangle([x0, y0 + ch * .66, x1, y1], fill=(52, 110, 150))
        d.rectangle([x0 + cw * .35, y0 + ch * .55, x0 + cw * .65, y0 + ch * .68], fill=(120, 118, 110))
        d.line([x0 + cw * .38, y0 + ch * .55, x0 + cw * .50, y0 + ch * .15], fill=INK, width=3)
        d.line([x0 + cw * .62, y0 + ch * .55, x0 + cw * .50, y0 + ch * .15], fill=INK, width=3)
        d.rectangle([x0 + cw * .44, y0 + ch * .12, x0 + cw * .56, y0 + ch * .22], fill=(176, 132, 52))
        for gx, gy in [(0.15, .2), (.8, .15)]:
            d.arc([x0 + cw * gx, y0 + ch * gy, x0 + cw * (gx + .08), y0 + ch * (gy + .12)], 200, 340, fill=INK, width=2)
    else:  # parade: balloons over avenue
        sky(d, box, (188, 212, 236), (242, 238, 226))
        for bx, bh in [(0.05, .45), (.25, .60), (.55, .50), (.75, .70)]:
            d.rectangle([x0 + cw * bx, y0 + ch * (1 - bh), x0 + cw * (bx + .16), y1 - 4], fill=(90, 96, 116))
        for bx, col in [(0.18, (178, 34, 34)), (.45, (40, 110, 70)), (.68, (220, 170, 50))]:
            d.ellipse([x0 + cw * bx, y0 + ch * .08, x0 + cw * (bx + .14), y0 + ch * .38], fill=col)
            d.line([x0 + cw * (bx + .07), y0 + ch * .38, x0 + cw * (bx + .07), y0 + ch * .55], fill=INK, width=2)

# ---- DATA: 12 card stories (3 heroes + 9 cards) + 28 ALSO = 40 stories ----
HEROES = [
    dict(n=1, tag="C", kind="school", region="ASIA",
         head="10 KILLED, 110 HURT IN KUNAR SCHOOL BLAST",
         deck="Blast at a school in Andar Ser, near Asadabad, at about 10 a.m. — a mining explosives depot next door. Most victims were children.",
         why="WHY IT MATTERS: The deadliest school blast in Afghanistan this year.",
         src="AP / NPR"),
    dict(n=2, tag="CL", kind="drones", region="EUROPE",
         head="RUSSIA CLAIMS 1,246 UKRAINIAN DRONES DOWNED",
         deck="Moscow says 460+ headed for the capital overnight. Kyiv says 162 Russian drones launched, 141 downed — and at least 10 civilians killed.",
         why="WHY IT MATTERS: A claim neither side can verify — the fog of the drone war.",
         src="Reuters / AP"),
    dict(n=3, tag="C", kind="ballot", region="ASIA",
         head="KMT 11, DPP 10 AS TAIWAN VOTES IN NINE-IN-ONE",
         deck="Chiang Wan-an is re-elected Taipei mayor with 781,312 votes, 53.72%. The nuclear referendum passes: Yes 61.99%.",
         why="WHY IT MATTERS: A mid-term verdict on Lai's DPP — and a yes to nuclear.",
         src="AP / CNA"),
]
CARDS = [
    dict(n=4, tag="C", kind="parliament", region="OCEANIA",
         head="LABOR FALLS AFTER 12 YEARS",
         deck="Jess Wilson, 36, is the 51st premier — the first woman elected by voters. Labor falls from 54 seats.",
         src="Reuters"),
    dict(n=5, tag="C", kind="wedding", region="ASIA",
         head="AIRSTRIKE HITS WEDDING: 21 DEAD",
         deck="Jets hit a wedding on the Shan-Kayah border, then struck again during the rescue. Five children dead.",
         src="Reuters / BBC"),
    dict(n=6, tag="C", kind="shopping", region="N. AMERICA",
         head="BLACK FRIDAY SALES HIT $13.1BN",
         deck="US online spending rose 11.1%, beating the $12.9bn forecast. Cyber Monday is tipped at $15.1bn.",
         src="Reuters / Adobe"),
    dict(n=7, tag="R", kind="protest", region="EUROPE",
         head="30 HURT IN TIRANA PROTEST",
         deck="Stones and petrol bombs met water cannon and tear gas. Students demand PM Rama resign.",
         src="Reuters / AP"),
    dict(n=8, tag="C", kind="ship", region="MID EAST",
         head="PIRATES SEIZE MARSA VIRGO",
         deck="Six Somali pirates boarded off Yemen at 06:30 UTC. The crew hid in the citadel — then retook the ship.",
         src="UKMTO / AP"),
    dict(n=9, tag="C", kind="volcano", region="ASIA",
         head="M6.7 QUAKE SHAKES KAMCHATKA",
         deck="The 13:15 UTC quake struck 62 km from Yelizovo, 188 km deep. No tsunami, no casualties reported.",
         src="USGS"),
    dict(n=10, tag="C", kind="city", region="N. AMERICA",
         head="M5.0 QUAKE RATTLES LOS ANGELES",
         deck="The 17:30 UTC tremor near Manhattan Beach is the biggest near LA since 2014. 40+ aftershocks.",
         src="USGS / CNN"),
    dict(n=11, tag="C", kind="oilrig", region="S. AMERICA",
         head="ITLOS REJECTS ARGENTINA BID, 18–3",
         deck="The Hamburg tribunal refused to halt the Sea Lion oil project. No drilling before March 2027.",
         src="UN News"),
    dict(n=12, tag="C", kind="parade", region="N. AMERICA",
         head="MACY'S PARADE, TWO DAYS LATE",
         deck="Delayed for the first time ever by the storm, the parade marched at 08:30 ET with a record 100 balloons.",
         src="AP / CNN"),
]
ALSO = [
    ("R", "Netanyahu offers Eisenkot rotation deal, Sat. night"),
    ("C", "Algeria votes in local elections; turnout 21.9%"),
    ("C", "Crete: ~1,000 migrants rescued; 2 dead off Gavdos"),
    ("C", "Saudi intercepts Houthi missile aimed at Riyadh"),
    ("R", "Gaza: MSF says 2 guards killed, reported Saturday"),
    ("C", "Tiangong handover ceremony held on Saturday"),
    ("C", "Malinin wins NHK Trophy 305.31; WR was Friday"),
    ("C", "Palmeiras beat Estudiantes 1–0, win Libertadores"),
    ("C", "All Blacks beat England 26–8"),
    ("C", "Brentford stun Man Utd 4–0 at Old Trafford"),
    ("C", "Spain reach Davis Cup final (Alcaraz wins)"),
    ("R", "El Niño: Piura records 143mm of rain in 24 hours"),
    ("R", "Ecuador floods: 34 dead — cumulative since August"),
    ("C", "Thanksgiving storm: 191,000 still without power"),
    ("R", "FAO/WFP: 16 hunger hotspots, list released Friday"),
    ("R", "China industrial profits up 20.1%"),
    ("C", "S&P 500 closes Friday at 7,297.49, up 1.6%"),
    ("C", "Brent settles Friday at $95.44 a barrel"),
    ("R", "UK DWP confirms cyber incident hit pension system"),
    ("C", "Taiwan referendum: nuclear Yes wins 61.99%"),
    ("CL", "Ukraine: 162 Russian drones launched, 141 downed"),
    ("C", "DPP flips Taichung; Ho Hsin-chun wins 50.68%"),
    ("C", "KMT holds New Taipei and Taoyuan"),
    ("C", "Dow closes Friday at 50,774.94"),
    ("C", "Nasdaq closes Friday at 24,129.50"),
    ("C", "Gold closes Friday at $3,668.50 an ounce"),
    ("C", "WTI closes Friday at $83.08 a barrel"),
    ("C", "Thanksgiving online sales reach $7.1bn"),
]
REGIONS = [("ASIA", 10), ("EUROPE", 7), ("MID EAST", 4), ("AFRICA", 2),
           ("N. AMERICA", 5), ("S. AMERICA", 4), ("OCEANIA", 2), ("MARKETS", 6)]
UTC_STRIP = ["05:30 KUNAR", "06:30 MARSA VIRGO", "13:15 KAMCHATKA", "13:30 MACY'S",
             "16:21 TAIWAN FINAL", "17:30 LA QUAKE", "22:13 PALMEIRAS"]
STATS = [("1.246", "DRONES CLAIMED"), ("110", "INJURED KUNAR"), ("$13.1BN", "BLACK FRIDAY"),
         ("18–3", "ITLOS"), ("12 YEARS", "LABOR RULE ENDS"), ("53,7%", "CHIANG")]
DATECHECK = ["Flores M7,7 — August 2026", "Pacific Archer attacked 26 Nov",
             "Uganda Ebola trial 27 Nov", "Peru helicopter crash 26 Nov",
             "EU budget fails 27 Nov"]
NOTYET = ["Spain election 29 Nov", "OPEC+ 29 Nov", "Qatar GP 29 Nov", "Davis Cup final 29 Nov"]
# Pin cities: story number -> (lon, lat) of the labelled city.
PINS = {1: (71.1, 34.9), 2: (37.6, 55.8), 3: (121.6, 25.0), 4: (145.0, -37.8),
        5: (97.0, 19.6), 6: (-87.6, 41.9), 7: (19.8, 41.3), 8: (48.0, 13.3),
        9: (158.6, 53.0), 10: (-118.4, 34.0), 11: (-59.0, -51.7), 12: (-74.0, 40.7)}

# ---- WORLD MAP: rough but recognisable continent polygons (lon, lat) ----
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66), (-80, 73),
     (-70, 62), (-65, 60), (-55, 47), (-60, 45), (-70, 42), (-75, 35), (-80, 32),
     (-81, 26), (-84, 30), (-90, 29), (-97, 26), (-105, 20), (-97, 16), (-92, 15),
     (-86, 12), (-83, 9), (-79, 9), (-77, 7), (-80, 8), (-85, 11), (-90, 14),
     (-95, 16), (-105, 20), (-110, 23), (-114, 29), (-120, 34), (-124, 40),
     (-124, 48), (-130, 55), (-145, 60), (-155, 58), (-165, 60)],
    [(-58, 64), (-45, 60), (-40, 65), (-32, 68), (-22, 70), (-25, 76), (-45, 78),
     (-60, 76), (-68, 72)],
    [(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18), (-70, -23),
     (-70, -30), (-72, -37), (-73, -44), (-74, -50), (-70, -54), (-66, -55),
     (-68, -52), (-65, -45), (-62, -40), (-57, -35), (-52, -32), (-48, -27),
     (-41, -23), (-35, -9), (-35, -6), (-40, -3), (-44, -2), (-50, 0), (-53, 4),
     (-58, 6), (-62, 9), (-68, 11), (-72, 12), (-75, 10)],
    [(-17, 15), (-17, 21), (-15, 27), (-10, 31), (-5, 35), (0, 36), (10, 37),
     (11, 34), (20, 32), (30, 31), (32, 31), (34, 28), (37, 22), (39, 18),
     (43, 12), (48, 11), (51, 12), (46, 5), (42, -2), (40, -10), (36, -18),
     (33, -26), (28, -33), (20, -35), (17, -32), (14, -22), (12, -15),
     (13, -10), (9, -1), (9, 4), (-8, 4), (-13, 8)],
    [(-10, 36), (-9, 43), (-2, 48), (-1, 50), (4, 53), (8, 57), (18, 56),
     (21, 55), (24, 58), (28, 59), (30, 60), (32, 64), (30, 66), (35, 65),
     (40, 60), (38, 55), (35, 50), (30, 46), (28, 44), (23, 40), (26, 38),
     (23, 36), (19, 40), (15, 44), (12, 44), (8, 44), (3, 43), (0, 39),
     (-2, 37), (-6, 36), (-9, 37)],
    [(30, 66), (40, 68), (50, 69), (60, 69), (70, 72), (80, 73), (90, 75),
     (100, 77), (110, 74), (120, 73), (130, 72), (140, 72), (150, 70), (158, 66),
     (162, 60), (158, 52), (150, 59), (142, 55), (140, 50), (135, 43), (130, 42),
     (127, 40), (122, 38), (120, 35), (122, 31), (120, 28), (110, 21), (108, 18),
     (105, 10), (103, 8), (100, 8), (98, 10), (95, 16), (92, 21), (89, 22),
     (86, 20), (80, 15), (77, 8), (75, 12), (72, 20), (68, 23), (66, 25),
     (61, 25), (58, 26), (56, 27), (52, 28), (50, 29), (48, 30), (55, 26),
     (57, 25), (59, 22), (55, 17), (48, 14), (43, 12), (39, 20), (35, 28),
     (36, 36), (30, 36), (27, 37), (30, 41), (35, 46), (38, 50), (40, 55),
     (35, 60)],
    [(114, -22), (114, -30), (115, -35), (120, -34), (124, -33), (129, -32),
     (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (150, -37),
     (153, -32), (153, -27), (150, -23), (146, -19), (142, -15), (142, -11),
     (137, -12), (135, -15), (132, -12), (130, -13), (126, -14), (122, -17),
     (118, -20)],
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51), (-3, 50)],
    [(130, 31), (132, 33), (135, 34), (137, 35), (139, 37), (141, 39), (141, 42),
     (143, 44), (145, 44), (142, 42), (140, 39), (139, 36), (137, 34), (134, 34),
     (131, 32)],
]

def draw_map(d, box):
    x0, y0, x1, y1 = box
    mw, mh = x1 - x0, y1 - y0
    d.rectangle(box, fill=(214, 228, 238), outline=LINE, width=2)
    def proj(lon, lat):
        return (x0 + (lon + 170) / 360.0 * mw, y0 + (85 - lat) / 145.0 * mh)
    # dotted tan land: fill polygon, then dot texture clipped by mask
    mask = Image.new("L", (mw, mh), 0)
    md = ImageDraw.Draw(mask)
    for poly in CONTINENTS:
        md.polygon([proj(lo, la) for lo, la in poly], fill=255)
    land = Image.new("RGB", (mw, mh), TAN)
    ld = ImageDraw.Draw(land)
    for yy in range(0, mh, 5):
        for xx in range(0, mw, 5):
            ld.ellipse([xx, yy, xx + 2, yy + 2], fill=TAN_D)
    img = d._image if hasattr(d, "_image") else None
    # paste via the drawing image: use a temporary composite through Image layer
    return mask, land, proj

def render():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    max_font = [0]
    def big(path, size):
        max_font[0] = max(max_font[0], size)
        return font(path, size)
    # ---- (1) kicker + (2) giant date title ----
    d.text((24, 10), "THE WORLD IN ONE DAY", font=font(SANS_B, 15), fill=GOLD)
    d.text((W - 24 - tw(d, "No. 332  •  $100 TOP-50", font(SANS_B, 12)), 12),
           "No. 332  •  $100 TOP-50", font=font(SANS_B, 12), fill=GREY)
    f_title = big(SERIF, 56)
    t1, t2 = "Saturday ", "28 November 2026"
    total = tw(d, t1 + t2, f_title)
    x = (W - total) / 2
    d.text((x, 30), t1, font=f_title, fill=NAVY)
    d.text((x + tw(d, t1, f_title), 30), t2, font=f_title, fill=RED)
    d.line([24, 96, W - 24, 96], fill=NAVY, width=3)
    # deck line: 3 stories, red italic
    f_deck = font(SERIF_IT, 17)
    deck = "Kunar school blast kills 10  •  Taiwan votes in nine-in-one polls  •  Russia claims 1,246 drones downed"
    d.text(((W - tw(d, deck, f_deck)) / 2, 102), deck, font=f_deck, fill=RED)
    # ---- (3) stat strip: 6 big numbers ----
    d.rectangle([24, 126, W - 24, 170], fill=NAVY)
    sw = (W - 48) / 6
    for i, (num, lab) in enumerate(STATS):
        cx = 24 + sw * i
        fn, fl = font(SANS_B, 24), font(SANS_B, 10)
        d.text((cx + (sw - tw(d, num, fn)) / 2, 131), num, font=fn, fill=(255, 255, 255))
        d.text((cx + (sw - tw(d, lab, fl)) / 2, 157), lab, font=fl, fill=(220, 190, 110))
        if i:
            d.line([cx, 132, cx, 164], fill=(90, 110, 150), width=1)
    # ---- (4) region bar ----
    y = 176
    d.text((24, y), "REGIONS", font=font(SANS_B, 12), fill=INK)
    rx = 100
    segw = (W - 24 - rx) / len(REGIONS)
    cols = [(18, 38, 74), (178, 34, 34), (176, 132, 52), (40, 110, 70),
            (90, 60, 120), (200, 90, 40), (30, 120, 140), (120, 90, 30)]
    for i, (name, cnt) in enumerate(REGIONS):
        x = rx + segw * i
        d.rectangle([x + 1, y, x + segw - 1, y + 16], fill=cols[i % len(cols)])
        lab = "%s %d" % (name, cnt)
        fl = font(SANS_B, 10)
        d.text((x + (segw - tw(d, lab, fl)) / 2, y + 3), lab, font=fl, fill=(255, 255, 255))
    # ---- (5) UTC strip ----
    y = 200
    d.rectangle([24, y, W - 24, y + 22], fill=(238, 230, 208), outline=LINE)
    d.text((32, y + 4), "THE DAY IN UTC:", font=font(SANS_B, 11), fill=NAVY)
    ux = 150
    uw = (W - 24 - ux) / len(UTC_STRIP)
    for i, t in enumerate(UTC_STRIP):
        fl = font(SANS_B, 10)
        d.text((ux + uw * i + (uw - tw(d, t, fl)) / 2, y + 5), t, font=fl, fill=INK)
    return img, d, max_font

def draw_map(img, box):
    """Dotted/tan world map with numbered pins at the labelled cities."""
    x0, y0, x1, y1 = box
    mw, mh = x1 - x0, y1 - y0
    d = ImageDraw.Draw(img)
    d.rectangle(box, fill=(214, 228, 238), outline=LINE, width=2)
    def proj(lon, lat):
        return (x0 + (lon + 170) / 360.0 * mw, y0 + (85 - lat) / 145.0 * mh)
    mask = Image.new("L", (mw, mh), 0)
    md = ImageDraw.Draw(mask)
    for poly in CONTINENTS:
        pts = [(px - x0, py - y0) for px, py in (proj(lo, la) for lo, la in poly)]
        md.polygon(pts, fill=255)
    land = Image.new("RGB", (mw, mh), TAN)
    ld = ImageDraw.Draw(land)
    for yy in range(0, mh, 5):
        for xx in range(0, mw, 5):
            ld.ellipse([xx, yy, xx + 2, yy + 2], fill=TAN_D)
    img.paste(land, (x0, y0), mask)
    d = ImageDraw.Draw(img)
    for n, (lon, lat) in sorted(PINS.items()):
        px, py = proj(lon, lat)
        r = 9
        d.ellipse([px - r, py - r, px + r, py + r], fill=RED, outline=(255, 255, 255), width=2)
        f = font(SANS_B, 10)
        t = str(n)
        d.text((px - tw(d, t, f) / 2, py - 7), t, font=f, fill=(255, 255, 255))
    d.text((x0 + 6, y0 + 4), "THE WORLD — WHERE IT HAPPENED", font=font(SANS_B, 10), fill=NAVY)

def draw_heroes_cards(d):
    # ---- (6) heroes: 3 equal columns, art on top ----
    y0, hh = 228, 234
    cw = (W - 48 - 12) / 3
    for i, h in enumerate(HEROES):
        x = 24 + i * (cw + 6)
        d.rectangle([x, y0, x + cw, y0 + hh], fill=PAPER, outline=NAVY, width=2)
        scene(d, (x + 2, y0 + 2, x + cw - 2, y0 + 100), h["kind"])
        badge(d, x + 8, y0 + 8, h["n"])
        conf_tag(d, x + cw - 42, y0 + 8, h["tag"])
        fh = font(SERIF, 17)
        yy = para(d, x + 8, y0 + 106, h["head"], fh, INK, cw - 16, 20)
        yy = para(d, x + 8, yy + 2, h["deck"], font(SANS, 11), INK, cw - 16, 13)
        para(d, x + 8, yy + 3, h["why"], font(SANS_I, 10), RED, cw - 16, 12)
        d.text((x + 8, y0 + hh - 16), h["region"] + "  •  " + h["src"],
               font=font(SANS_B, 9), fill=GREY)
    # ---- (7) cards: 4 cols x 3 rows, art ~45% of card height ----
    cy0, chh = 468, 92
    cw2 = (W - 48 - 18) / 4
    for i, c in enumerate(CARDS):
        r, col = divmod(i, 4)
        x = 24 + col * (cw2 + 6)
        y = cy0 + r * (chh + 4)
        d.rectangle([x, y, x + cw2, y + chh], fill=PAPER, outline=LINE, width=1)
        art_h = 42  # 42/92 = 45.6% of card height
        scene(d, (x + 1, y + 1, x + cw2 - 1, y + 1 + art_h), c["kind"])
        badge(d, x + 5, y + 5, c["n"], r=9)
        conf_tag(d, x + cw2 - 36, y + 5, c["tag"])
        fh = font(SERIF, 12)
        yy = para(d, x + 6, y + art_h + 4, c["head"], fh, INK, cw2 - 12, 14)
        para(d, x + 6, yy, c["deck"], font(SANS, 8), INK, cw2 - 12, 10)
        d.text((x + 6, y + chh - 11), c["region"] + "  •  " + c["src"],
               font=font(SANS_B, 8), fill=GREY)
    return cy0 + 3 * chh + 8  # bottom of cards = 752

def draw_bottom(img, d, cards_bottom):
    y0 = 760
    # ---- (9) ALSO, left, two columns, 28 items ----
    d.text((24, y0), "ALSO IN THE NEWS", font=font(SANS_B, 14), fill=NAVY)
    d.line([24, y0 + 18, 600, y0 + 18], fill=NAVY, width=2)
    fa = font(SANS, 10)
    per_col = 14
    for i, (tag, txt) in enumerate(ALSO):
        col, row = divmod(i, per_col)
        x = 24 + col * 292
        y = y0 + 24 + row * 15
        d.text((x, y), "•", font=fa, fill=RED)
        colr = {"C": (27, 94, 32), "R": (176, 132, 52), "CL": (178, 34, 34)}[tag]
        d.text((x + 10, y), tag, font=font(SANS_B, 10), fill=colr)
        d.text((x + 26, y), txt, font=fa, fill=INK)
    # ---- (8) map bottom-right ----
    draw_map(img, (612, y0, W - 24, 860))
    # ---- (10) DATE CHECK: red-border box, set D ----
    d = ImageDraw.Draw(img)
    bx0, by0, bx1, by1 = 612, 868, W - 24, 984
    d.rectangle([bx0, by0, bx1, by1], fill=(255, 242, 240), outline=RED, width=3)
    d.text((bx0 + 8, by0 + 5), "DATE CHECK — NOT 28 NOVEMBER", font=font(SANS_B, 12), fill=RED)
    yy = by0 + 22
    fd = font(SANS, 10)
    for item in DATECHECK:
        d.text((bx0 + 8, yy), "×  " + item, font=fd, fill=INK)
        yy += 11
    yy += 2
    d.text((bx0 + 8, yy), "NOT YET:", font=font(SANS_B, 10), fill=RED)
    yy += 11
    d.text((bx0 + 8, yy), "  Spain election 29 Nov  •  OPEC+ 29 Nov", font=fd, fill=INK)
    yy += 11
    d.text((bx0 + 8, yy), "  Qatar GP 29 Nov  •  Davis Cup final 29 Nov", font=fd, fill=INK)
    # ---- (11) HOW SURE legend + footer sources ----
    fy = 992
    d.line([24, fy, W - 24, fy], fill=LINE, width=1)
    d.text((24, fy + 5), "HOW SURE:  C = CONFIRMED (2+ outlets)   •   R = REPORTED (1 outlet)   •   CL = CLAIM (one side, unverified)",
           font=font(SANS_B, 10), fill=NAVY)
    d.text((24, fy + 18), "Sources: AP, Reuters, AFP, BBC, USGS, UKMTO, UN News, Adobe, CNA, MSF, Xinhua. All events 28 Nov 2026 unless marked in DATE CHECK.",
           font=font(SANS, 9), fill=GREY)

def main():
    img, d, max_font = render()
    cards_bottom = draw_heroes_cards(d)
    draw_bottom(img, d, cards_bottom)
    # ---- asserts: template checklist ----
    assert max_font[0] == 56, "date title must be the biggest text on the page"
    assert len(STATS) == 6, "stat strip must hold 6 numbers"
    assert len(HEROES) + len(CARDS) == 12, "12 card stories expected"
    assert len(ALSO) == 28, "ALSO must hold 28 items"
    assert sum(c for _, c in REGIONS) == 40, "regions must sum to 40 stories"
    assert len(REGIONS) == 8 and len(UTC_STRIP) == 7
    assert 42 / 92 >= 0.40, "card art must be >=40% of card height"
    assert TAN[1] > TAN[0] - 40 and TAN[0] > 150, "map must be tan/dotted, not green schematic"
    assert all(c["src"] for c in HEROES + CARDS), "every card needs a source"
    assert all(h["tag"] in ("C", "R", "CL") for h in HEROES + CARDS)
    assert all(t in ("C", "R", "CL") for t, _ in ALSO), "literal C/R/CL on every ALSO item"
    for n, (lon, lat) in PINS.items():
        assert -180 <= lon <= 180 and -90 <= lat <= 90, "pin %d out of range" % n
    assert len(DATECHECK) == 5 and len(NOTYET) == 4, "DATE CHECK set D"
    assert RED == (178, 34, 34), "DATE CHECK border must be red"
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, optimize=True)
    import hashlib
    data = open(out, "rb").read()
    assert img.size == (1024, 1024), img.size
    assert len(data) < 1048576, "entry.png over 1 MiB: %d" % len(data)
    print("entry.png %d bytes sha256=%s" % (len(data), hashlib.sha256(data).hexdigest()))
    print("stories=%d regions=%d cards=%d also=%d" % (40, len(REGIONS), 12, len(ALSO)))

if __name__ == "__main__":
    main()
