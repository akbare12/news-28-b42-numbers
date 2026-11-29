#!/usr/bin/env python3
"""news-28 b42 — render entry.png (1024x1024) from the verified 35-story canon.
Top-1 architecture (kevin 0.992219), b42 angle: hero Kunar, map bottom-left,
disaster-focused KPI strip. All facts 28 Nov 2026 UTC. PIL only, build-time."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
NAVY = (17, 34, 58)
GOLD = (230, 195, 107)
INK = (15, 23, 42)
CRIMSON = (153, 27, 27)
RED = (220, 38, 38)
GREY = (90, 96, 110)
LINE = (200, 192, 175)
CARD = (255, 255, 255)
SKY = (214, 230, 238)
GREEN = (34, 120, 70)
AMBER = (176, 120, 10)
BLUE = (40, 90, 160)
FD = "/usr/share/fonts/truetype/dejavu/"

def f_serif(sz, bold=False):
    return ImageFont.truetype(FD + ("DejaVuSerif-Bold.ttf" if bold else "DejaVuSerif.ttf"), sz)

def f_sans(sz, bold=False):
    return ImageFont.truetype(FD + ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"), sz)

def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def txt(d, x, y, s, font, fill, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)

def pill(d, x, y, label, bg, fg=(255, 255, 255), size=11, pad=5):
    f = f_sans(size, True)
    w = int(d.textlength(label, font=f)) + pad * 2
    h = size + 8
    d.rounded_rectangle([x, y, x + w, y + h], radius=3, fill=bg)
    d.text((x + pad, y + 4), label, font=f, fill=fg)
    return w

PILL_BG = {"OFFICIAL": NAVY, "CONFIRMED": GREEN, "REPORTED": AMBER, "CLAIM": RED}

def badge(d, x, y, n, r=13, bg=NAVY, fg=(255, 255, 255)):
    d.ellipse([x - r, y - r, x + r, y + r], fill=bg, outline=(255, 255, 255), width=2)
    f = f_sans(15, True)
    d.text((x, y), str(n), font=f, fill=fg, anchor="mm")

def scene_strip(d, x, y, w, h, kind):
    """Flat-vector mini scene strip on top of a secondary card."""
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    if kind == "blast":
        d.polygon([(x + 8, y + h), (x + 30, y + h - 26), (x + 52, y + h)], fill=(150, 160, 140))
        d.polygon([(x + 40, y + h), (x + 70, y + h - 34), (x + 100, y + h)], fill=(120, 135, 115))
        d.ellipse([x + w - 52, y + 4, x + w - 14, y + 34], fill=(240, 200, 120))
        d.ellipse([x + w - 44, y + 12, x + w - 22, y + 42], fill=(230, 120, 60))
        d.rectangle([x + 14, y + h - 16, x + 44, y + h], fill=(190, 170, 140))
        d.polygon([(x + 10, y + h - 16), (x + 29, y + h - 26), (x + 48, y + h - 16)], fill=(140, 60, 50))
    elif kind == "drone":
        for i in range(5):
            px, py = x + 14 + i * 34, y + 10 + (i % 2) * 12
            d.ellipse([px, py, px + 14, py + 6], fill=(60, 70, 85))
            d.line([px + 2, py + 3, px - 6, py - 2], fill=(60, 70, 85), width=2)
            d.line([px + 12, py + 3, px + 20, py - 2], fill=(60, 70, 85), width=2)
        d.polygon([(x + 8, y + h), (x + 40, y + h - 18), (x + 72, y + h)], fill=(150, 160, 140))
    elif kind == "vote":
        d.rectangle([x + 16, y + h - 22, x + 46, y + h], fill=(180, 60, 60))
        d.rectangle([x + 52, y + h - 14, x + 82, y + h], fill=(60, 90, 150))
        d.ellipse([x + w - 40, y + 6, x + w - 12, y + 34], fill=(240, 200, 120))
        d.text((x + w - 26, y + 20), "V", font=f_sans(16, True), fill=NAVY, anchor="mm")
    elif kind == "sea":
        d.rectangle([x, y + h - 14, x + w, y + h], fill=(70, 120, 170))
        d.polygon([(x + 20, y + h - 14), (x + 34, y + h - 30), (x + 48, y + h - 14)], fill=(240, 240, 240))
        d.ellipse([x + w - 46, y + 6, x + w - 16, y + 30], fill=(240, 200, 120))
        for i in range(3):
            d.arc([x + 60 + i * 22, y + h - 26, x + 74 + i * 22, y + h - 12], 180, 360, fill=(255, 255, 255), width=2)
    elif kind == "wedding":
        d.ellipse([x + 20, y + 8, x + 52, y + 40], fill=(240, 200, 120))
        d.polygon([(x + 12, y + h), (x + 36, y + h - 26), (x + 60, y + h)], fill=(200, 170, 130))
        d.rectangle([x + w - 40, y + h - 18, x + w - 12, y + h], fill=(140, 60, 50))
    elif kind == "pm":
        d.rectangle([x + 14, y + h - 24, x + 44, y + h], fill=(90, 100, 120))
        d.rectangle([x + 50, y + h - 16, x + 80, y + h], fill=(150, 140, 120))
        d.ellipse([x + w - 42, y + 6, x + w - 14, y + 34], fill=(240, 200, 120))
        d.line([x + 20, y + 10, x + 70, y + 10], fill=(60, 70, 85), width=2)
    elif kind == "quake":
        d.polygon([(x + 10, y + h), (x + 30, y + h - 24), (x + 50, y + h - 8), (x + 70, y + h - 28), (x + 90, y + h)], fill=(150, 140, 120))
        d.line([x + 8, y + 12, x + w - 8, y + 12], fill=(200, 60, 60), width=3)
        d.ellipse([x + w - 44, y + 22, x + w - 18, y + 44], fill=(240, 200, 120))
    elif kind == "parade":
        d.ellipse([x + 16, y + 6, x + 56, y + 36], fill=(240, 180, 80))
        d.ellipse([x + 66, y + 12, x + 96, y + 34], fill=(200, 80, 80))
        d.rectangle([x + 10, y + h - 12, x + w - 10, y + h], fill=(90, 110, 90))
        for i in range(4):
            d.line([x + 18 + i * 20, y + h - 12, x + 18 + i * 20, y + h - 22], fill=(60, 60, 60), width=2)
    elif kind == "court":
        d.rectangle([x + 16, y + h - 26, x + 46, y + h], fill=(120, 110, 100))
        d.polygon([(x + 12, y + h - 26), (x + 31, y + h - 36), (x + 50, y + h - 26)], fill=(90, 80, 70))
        d.rectangle([x, y + h - 12, x + w, y + h], fill=(70, 120, 170))
    elif kind == "final":
        d.ellipse([x + 14, y + 8, x + 46, y + 40], fill=(255, 255, 255), outline=(40, 40, 40), width=2)
        d.polygon([(x + 24, y + 16), (x + 30, y + 26), (x + 38, y + 30), (x + 26, y + 32)], fill=(40, 40, 40))
        d.rectangle([x + 60, y + h - 16, x + w - 10, y + h], fill=(60, 120, 60))
        d.rectangle([x + 60, y + h - 30, x + w - 10, y + h - 16], fill=(240, 240, 240))

# ---------------- data: 35 stories, verified 28 Nov 2026 UTC ----------------
LEADS = [
    dict(n=1, tag="SCHOOL BLAST", kicker="SOUTH ASIA · Asadabad, Kunar",
         head="Blast beside an Afghan school kills 10",
         body="10 dead, 110 hurt — Interior Ministry count. Deadliest school blast this year; a mining firm's store blew up.",
         time="≈05:30 UTC · Al Jazeera · UPI · AFP", pill="CONFIRMED"),
    dict(n=2, tag="LOCAL VOTE", kicker="EAST ASIA · Taipei",
         head="KMT keeps Taipei and 11 posts; DPP doubles to 10",
         body="Unofficial count; DPP takes Taichung from the KMT.",
         time="08:00 UTC polls close · Focus Taiwan/CNA · AP · Reuters", pill="CONFIRMED"),
    dict(n=3, tag="DRONE CLAIM", kicker="EUROPE · Moscow", scene="drone",
         head="Russia says it downed 1,246 Ukrainian drones",
         body="1,246 overnight, ministry says. 400+ aimed at Moscow, unverified.",
         time="≈05:00 UTC · Reuters · Globe and Mail", pill="CLAIM"),
]
CARDS = [
    dict(n=4, tag="LABOR OUT", kicker="OCEANIA · Melbourne", scene="vote",
         head="Victoria's Coalition ends 12 years of Labor rule",
         body="12 years of Labor rule end. Labor concedes; Wilson to be premier.",
         time="09:30 UTC · ABC · Guardian", pill="CONFIRMED"),
    dict(n=5, tag="SEA RESCUES", kicker="EUROPE · Crete, Greece", scene="sea",
         head="About 1,000 migrants reach Crete in one day",
         body="About 1,000 landed in a day. 2 dead, 41 rescued off Gavdos islet.",
         time="Sat · Reuters · AP", pill="CONFIRMED"),
    dict(n=6, tag="WEDDING HIT", kicker="SE ASIA · Moe Bye", scene="wedding",
         head="Myanmar wedding strike: 21 dead, group says",
         body="21 dead incl. 5 children, group says. Army bombs, witnesses told AFP.",
         time="≈12:00 UTC · AFP · Al Jazeera", pill="REPORTED"),
    dict(n=7, tag="UNITY OFFER", kicker="MIDDLE EAST · Jerusalem", scene="pm",
         head="Netanyahu offers Eisenkot first turn as PM",
         body="Rotation deal offered; no answer yet. Mandate held to 6 Dec.",
         time="≈18:00 UTC · Times of Israel · Haaretz", pill="CONFIRMED"),
    dict(n=8, tag="M5.0 QUAKE", kicker="NORTH AMERICA · Los Angeles", scene="quake",
         head="M5.0 quake shakes Los Angeles; no injuries",
         body="Strongest in 12 years, USGS. Off Manhattan Beach; 40+ aftershocks.",
         time="17:30 UTC · USGS · NBC · CBS LA", pill="CONFIRMED"),
    dict(n=9, tag="100th PARADE", kicker="NORTH AMERICA · New York", scene="parade",
         head="Macy's 100th parade marches, 2 days late",
         body="First weather postponement, Macy's says. A storm put it off 2 days.",
         time="13:30 UTC · CBS New York · ABC News · CNN", pill="CONFIRMED"),
    dict(n=10, tag="SEA COURT", kicker="S. ATLANTIC · Falklands", scene="court",
         head="Sea court rejects Argentina Falklands bid",
         body="18-3 vote of judges, ITLOS Hamburg. Sea Lion drilling can go ahead.",
         time="Sat · CNN · BBC", pill="OFFICIAL"),
    dict(n=11, tag="FINAL", kicker="LATIN AMERICA · Montevideo", scene="final",
         head="Palmeiras beat Estudiantes 1-0 to win the Libertadores",
         body="4th title — Ramón Sosa header, minute 52. Final in Montevideo ends 1-0.",
         time="20:00 UTC kick-off · FIFA.com", pill="OFFICIAL"),
]
BRIEFS = [
    (12, "Kamchatka Deep M6.7 quake, no damage", "USGS"),
    (13, "Albania Student protest turns violent, 30+ hurt", "AP"),
    (14, "Kyiv Holodomor famine day marked", "Presidency"),
    (15, "Kyiv Russian drones kill 1, hurt 5", "Ukrinform, UNN"),
    (16, "Bryansk Russia says drone hit bus: 9 hurt", "Reuters"),
    (17, "Saudi Arabia says Houthi missile downed", "Reuters"),
    (18, "West Bank settler attacks wound 6", "Anadolu"),
    (19, "Paris 8 nations urge a Palestinian vote", "France 24"),
    (20, "New Delhi WHO urges measles action", "WHO"),
    (21, "Virginia 51 measles cases since October", "Free Press"),
    (22, "Wyoming Up to 18 inches of snow forecast", "NWS"),
    (23, "Kazakhstan cyclone brings snow", "Kazhydromet"),
    (24, "Peru, Ecuador El Niño rains bring floods", "AP"),
    (25, "Honduras bus crash kills at least 8", "La Prensa"),
    (26, "DR Congo families flee army–M23 clashes", "SABC"),
    (27, "Algiers Algeria holds local elections", "APS"),
    (28, "Sarawak State poll nominations close", "Bernama"),
    (29, "US Small Business Saturday shopping day", "SBA"),
    (30, "Atlanta Braves sign pitcher Mahle for $40m", "Braves"),
    (31, "Qatar George Russell takes F1 pole", "F1"),
    (32, "Tokyo Malinin wins NHK Trophy skating", "AP"),
    (33, "London All Blacks beat England 26–8", "NZ Herald"),
    (34, "Bologna Davis Cup semi: Spain beat GB 2–0", "LTA"),
    (35, "Christchurch India 116/6 after NZ 356", "Cricinfo"),
]
REGIONS = [("East Asia", 2), ("South Asia", 2), ("Europe", 9), ("Oceania", 2),
           ("SE Asia", 2), ("Middle East", 4), ("North America", 6), ("S. Atlantic", 1),
           ("Latin America", 3), ("Africa", 2), ("Asia-Pacific", 2)]
KPI = [("10", "dead in Kunar blast"), ("110", "hurt in Kunar blast"), ("M5.0", "LA quake"),
       ("M6.7", "Kamchatka quake"), ("1,000", "migrants reach Crete"), ("21", "dead in Myanmar strike")]
UTC_STRIP = [("≈05:30", "Kunar blast"), ("08:00", "Taiwan polls close"),
             ("09:30", "Victoria concession"), ("13:30", "Macy's parade"),
             ("17:30", "LA quake"), ("20:00", "Libertadores kick-off")]

def card(d, x, y, w, h, c):
    """Secondary card: scene strip (badge/pill/tag on it), kicker, headline, body, time."""
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=LINE, width=1)
    sh = 40
    scene_strip(d, x + 1, y + 1, w - 2, sh, c["scene"])
    badge(d, x + 18, y + 20, c["n"])
    pill(d, x + 34, y + 12, c["pill"], PILL_BG[c["pill"]])
    tf = f_sans(10, True)
    tw = d.textlength(c["tag"], font=tf)
    d.rectangle([x + w - tw - 12, y + 12, x + w - 4, y + 29], fill=NAVY)
    d.text((x + w - tw - 6, y + 16), c["tag"], font=tf, fill=(255, 255, 255))
    yy = y + 48
    txt(d, x + 10, yy, c["kicker"], f_sans(10, True), CRIMSON)
    yy += 14
    hf = f_serif(15, True)
    hl = wrap(d, c["head"], hf, w - 20)
    assert len(hl) <= 2, f"card {c['n']} headline {len(hl)} lines: {c['head']}"
    for ln in hl:
        txt(d, x + 10, yy, ln, hf, INK)
        yy += 18
    yy += 2
    bf = f_sans(11)
    bl = wrap(d, c["body"], bf, w - 20)
    assert len(bl) <= 2, f"card {c['n']} body {len(bl)} lines: {c['body']}"
    for ln in bl:
        txt(d, x + 10, yy, ln, bf, (50, 55, 70))
        yy += 14
    txt(d, x + 10, y + h - 18, c["time"], f_sans(9), GREY)

def hero_kunar(d, x, y, w, h, c):
    """Hero card #1: scene panel left, text right."""
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=LINE, width=1)
    sw = 240
    d.rectangle([x + 1, y + 1, x + sw, y + h - 1], fill=SKY)
    # mountains
    d.polygon([(x + 4, y + h - 40), (x + 60, y + h - 110), (x + 120, y + h - 40)], fill=(150, 165, 145))
    d.polygon([(x + 90, y + h - 40), (x + 160, y + h - 130), (x + 236, y + h - 40)], fill=(120, 138, 118))
    # school building
    d.rectangle([x + 30, y + h - 78, x + 130, y + h - 40], fill=(196, 172, 138))
    d.polygon([(x + 24, y + h - 78), (x + 80, y + h - 100), (x + 136, y + h - 78)], fill=(140, 60, 50))
    d.rectangle([x + 70, y + h - 58, x + 90, y + h - 40], fill=(90, 70, 55))
    for wx in (38, 56, 104, 122):
        d.rectangle([x + wx, y + h - 72, x + wx + 10, y + h - 62], fill=(60, 90, 120))
    # blast cloud
    d.ellipse([x + 150, y + 22, x + 210, y + 74], fill=(240, 200, 120))
    d.ellipse([x + 168, y + 40, x + 226, y + 96], fill=(230, 120, 60))
    d.ellipse([x + 186, y + 62, x + 232, y + 108], fill=(200, 80, 50))
    d.text((x + 8, y + h - 30), "Andar Ser, Asadabad", font=f_sans(10, True), fill=(255, 255, 255))
    tx = x + sw + 14
    badge(d, tx + 14, y + 18, c["n"], r=15)
    pill(d, tx + 36, y + 8, c["pill"], PILL_BG[c["pill"]], size=12)
    tf = f_sans(11, True)
    tw = d.textlength(c["tag"], font=tf)
    d.rectangle([x + w - tw - 16, y + 8, x + w - 8, y + 28], fill=RED)
    d.text((x + w - tw - 8, y + 12), c["tag"], font=tf, fill=(255, 255, 255))
    yy = y + 34
    txt(d, tx, yy, c["kicker"], f_sans(11, True), CRIMSON)
    yy += 16
    hf = f_serif(26, True)
    for ln in wrap(d, c["head"], hf, w - sw - 28)[:2]:
        txt(d, tx, yy, ln, hf, INK)
        yy += 30
    yy += 2
    bf = f_sans(12)
    for ln in wrap(d, c["body"], bf, w - sw - 28)[:2]:
        txt(d, tx, yy, ln, bf, (50, 55, 70))
        yy += 16
    txt(d, tx, y + h - 20, c["time"], f_sans(10), GREY)

def hero_taiwan(d, x, y, w, h, c):
    """Lead card #2: bar chart of seats + headline."""
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=LINE, width=1)
    badge(d, x + 18, y + 18, c["n"])
    pill(d, x + 34, y + 8, c["pill"], PILL_BG[c["pill"]], size=11)
    tf = f_sans(10, True)
    tw = d.textlength(c["tag"], font=tf)
    d.rectangle([x + w - tw - 12, y + 8, x + w - 4, y + 25], fill=NAVY)
    d.text((x + w - tw - 6, y + 12), c["tag"], font=tf, fill=(255, 255, 255))
    yy = y + 30
    txt(d, x + 10, yy, c["kicker"], f_sans(10, True), CRIMSON)
    yy += 14
    hf = f_serif(16, True)
    for ln in wrap(d, c["head"], hf, w - 20)[:3]:
        txt(d, x + 10, yy, ln, hf, INK)
        yy += 19
    # seat bar chart: KMT 11 blue, IND 1 grey, DPP 10 green
    bx, by, bw = x + 10, yy + 4, w - 20
    segs = [("KMT 11", 11, BLUE), ("Ind. 1", 1, (150, 150, 150)), ("DPP 10", 10, GREEN)]
    tot = 22
    cx = bx
    for lab, n, col in segs:
        sw = bw * n / tot
        d.rectangle([cx, by, cx + sw - 2, by + 16], fill=col)
        cx += sw
    yy = by + 20
    txt(d, x + 10, yy, "Chiang, KMT: 53.7%", f_sans(12, True), BLUE)
    txt(d, x + w - 10, yy, "Shen 45.7%", f_sans(12, True), GREEN, anchor="ra")
    yy += 17
    bf = f_sans(11)
    for ln in wrap(d, c["body"], bf, w - 20)[:2]:
        txt(d, x + 10, yy, ln, bf, (50, 55, 70))
        yy += 14
    txt(d, x + 10, y + h - 16, c["time"], f_sans(9), GREY)

def wide_card(d, x, y, w, h, c):
    """Wide horizontal card #11."""
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=LINE, width=1)
    badge(d, x + 18, y + h // 2, c["n"])
    pill(d, x + 36, y + 10, c["pill"], PILL_BG[c["pill"]], size=11)
    tf = f_sans(10, True)
    tw = d.textlength(c["tag"], font=tf)
    d.rectangle([x + w - tw - 12, y + 10, x + w - 6, y + 27], fill=NAVY)
    d.text((x + w - tw - 6, y + 14), c["tag"], font=tf, fill=(255, 255, 255))
    txt(d, x + 36, y + 30, c["kicker"], f_sans(10, True), CRIMSON)
    txt(d, x + 36, y + 46, c["head"], f_serif(17, True), INK)
    txt(d, x + 36, y + 68, c["body"] + "  ·  " + c["time"], f_sans(11), (50, 55, 70))

def draw_map(d, x, y, w, h):
    """WHERE IT HAPPENED — stylised world map, 11 numbered pins = cards 1-11."""
    d.rectangle([x, y, x + w, y + h], fill=(226, 236, 242), outline=LINE, width=1)
    txt(d, x + 8, y + 6, "WHERE IT HAPPENED", f_sans(11, True), NAVY)
    txt(d, x + w - 8, y + 6, "pins = picture numbers", f_sans(9), GREY, anchor="ra")
    my = y + 26
    mh = h - 52
    # rough continent blobs (normalised 0..1 in panel)
    def blob(pts, fill):
        d.polygon([(x + px * w, my + py * mh) for px, py in pts], fill=fill)
    land = (178, 196, 205)
    blob([(0.03, 0.25), (0.10, 0.10), (0.24, 0.12), (0.28, 0.30), (0.20, 0.48), (0.08, 0.45)], land)  # N America
    blob([(0.28, 0.62), (0.33, 0.55), (0.38, 0.62), (0.36, 0.85), (0.30, 0.88)], land)  # S America
    blob([(0.44, 0.18), (0.50, 0.10), (0.55, 0.16), (0.52, 0.32), (0.46, 0.30)], land)  # Europe
    blob([(0.50, 0.38), (0.56, 0.34), (0.60, 0.44), (0.58, 0.62), (0.52, 0.60)], land)  # Africa
    blob([(0.58, 0.10), (0.72, 0.06), (0.86, 0.12), (0.88, 0.28), (0.78, 0.42), (0.66, 0.38), (0.60, 0.24)], land)  # Asia
    blob([(0.84, 0.66), (0.92, 0.62), (0.96, 0.74), (0.88, 0.80)], land)  # Australia
    pins = {1: (0.70, 0.30), 2: (0.86, 0.34), 3: (0.53, 0.20), 4: (0.93, 0.76),
            5: (0.49, 0.30), 6: (0.76, 0.38), 7: (0.57, 0.30), 8: (0.07, 0.34),
            9: (0.22, 0.32), 10: (0.33, 0.86), 11: (0.34, 0.72)}
    for n, (px, py) in pins.items():
        cx, cy = x + px * w, my + py * mh
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED, outline=(255, 255, 255), width=1)
        d.text((cx, cy), str(n), font=f_sans(9, True), fill=(255, 255, 255), anchor="mm")
    txt(d, x + 8, y + h - 18, "1 Kunar · 2 Taiwan · 3 Moscow · 4 Melbourne · 5 Crete · 6 Moe Bye",
        f_sans(9), GREY)
    txt(d, x + 8, y + h - 8, "7 Jerusalem · 8 Los Angeles · 9 New York · 10 Falklands · 11 Montevideo",
        f_sans(9), GREY)

def main():
    total = len(LEADS) + len(CARDS) + len(BRIEFS)
    assert total == 35, f"total stories {total} != 35"
    assert sum(v for _, v in REGIONS) == 35, "region sum != 35"
    assert len(KPI) == 6 and len(UTC_STRIP) == 6
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 8
    # --- top utility bar ---
    d.rectangle([0, 0, W, 24], fill=NAVY)
    txt(d, 10, 5, "THE WORLD IN ONE DAY", f_sans(12, True), (255, 255, 255))
    txt(d, W - 10, 5, "35 STORIES · 11 REGIONS · 11 DRAWN SCENES · ALL HAPPENED OR FIRST REPORTED ON SAT 28 NOV 2026",
        f_sans(11, True), GOLD, anchor="ra")
    # --- masthead + deck ---
    txt(d, W // 2, 30, "Saturday 28 November 2026", f_serif(58, True), INK, anchor="ma")
    txt(d, W // 2, 96, "A blast beside an Afghan school kills 10, Taiwan votes, Russia claims 1,246 drones downed",
        f_serif(19), CRIMSON, anchor="ma")
    # --- UTC strip ---
    y = 124
    txt(d, 10, y, "SATURDAY IN UTC", f_sans(11, True), NAVY)
    ux = 130
    for tm, lab in UTC_STRIP:
        txt(d, ux, y, tm, f_sans(11, True), RED)
        ux += int(d.textlength(tm, font=f_sans(11, True))) + 4
        txt(d, ux, y, lab, f_sans(11), (50, 55, 70))
        ux += int(d.textlength(lab, font=f_sans(11))) + 14
    # --- region pills ---
    y = 144
    rx = 10
    for name, n in REGIONS:
        lab = f"{name} {n}"
        f = f_sans(10, True)
        w = int(d.textlength(lab, font=f)) + 12
        d.rounded_rectangle([rx, y, rx + w, y + 18], radius=9, outline=NAVY, width=1)
        d.text((rx + 6, y + 3), lab, font=f, fill=NAVY)
        rx += w + 5
    # --- KPI strip ---
    y = 168
    d.rectangle([0, y, W, y + 30], fill=(255, 255, 255), outline=LINE, width=1)
    kx = 14
    kw = (W - 28) // 6
    for i, (num, lab) in enumerate(KPI):
        cx = kx + i * kw
        txt(d, cx, y + 3, num, f_sans(15, True), RED)
        txt(d, cx, y + 19, lab, f_sans(9), GREY)
    # --- hero row: #1 Kunar (wide) + #2 Taiwan ---
    y = 206
    hero_kunar(d, M, y, 648, 170, LEADS[0])
    hero_taiwan(d, M + 648 + 8, y, W - M * 2 - 648 - 8, 170, LEADS[1])
    # --- row 2: #3 Russia + #4 Victoria + #5 Crete + #6 Myanmar ---
    y = 384
    cw = (W - M * 2 - 24) // 4
    for i, c in enumerate([LEADS[2]] + CARDS[0:3]):
        card(d, M + i * (cw + 8), y, cw, 156, c)
    # --- row 3: #7 Netanyahu + #8 LA + #9 Macy's + #10 Falklands ---
    y = 548
    for i, c in enumerate(CARDS[3:7]):
        card(d, M + i * (cw + 8), y, cw, 156, c)
    # --- row 4: #11 wide ---
    y = 712
    wide_card(d, M, y, W - M * 2, 70, CARDS[7])
    # --- ALSO + map (map bottom-left) ---
    y = 790
    txt(d, M, y, "ALSO ON SATURDAY 28 NOVEMBER", f_serif(16, True), CRIMSON)
    txt(d, W - M, y, "24 more stories, each its source", f_sans(11), GREY, anchor="ra")
    y += 22
    map_w = 330
    draw_map(d, M, y, map_w, 148)
    bx = M + map_w + 12
    bw = (W - M - bx) // 2
    bf = f_sans(10)
    for col in range(2):
        for row in range(12):
            n, head, src = BRIEFS[col * 12 + row]
            yy = y + row * 12 + 2
            txt(d, bx + col * bw, yy, f"{n}", f_sans(10, True), CRIMSON)
            txt(d, bx + col * bw + 18, yy, head, bf, (40, 45, 60))
            tw = d.textlength(head, font=bf)
            txt(d, bx + col * bw + 18 + int(tw) + 4, yy, src, f_sans(9), GREY)
    # --- DATE CHECK ---
    y = 964
    d.rectangle([M, y, W - M, y + 36], outline=RED, width=2)
    txt(d, M + 8, y + 12, "DATE CHECK", f_sans(11, True), RED)
    dc = ("Other days' news, left out: Uganda Ebola trial (Fri 27) · Black Friday (Fri 27) · "
          "US bank failure (Fri 27) · Nizhyn strike (Fri 27) · Kenya cult verdict (Fri 27) · "
          "German budget (Fri 27) · MSF Gaza strike (Fri 27) · Pacific Archer (Thu 26) · "
          "COP31 collapse (Sun 22) · Spain votes (Sun 29).")
    dcf = f_sans(10)
    dcl = wrap(d, dc, dcf, W - M * 2 - 100)
    assert len(dcl) <= 2, f"DATE CHECK {len(dcl)} lines"
    for i, ln in enumerate(dcl):
        txt(d, M + 92, y + 5 + i * 13, ln, dcf, INK)
    # --- footer ---
    y = 1004
    lx = M
    for lab, bg in [("OFFICIAL", NAVY), ("CONFIRMED", GREEN), ("REPORTED", AMBER), ("CLAIM", RED)]:
        lx += pill(d, lx, y, lab, bg) + 4
        desc = {"OFFICIAL": "an authority's word", "CONFIRMED": "2+ outlets",
                "REPORTED": "witnesses or one outlet", "CLAIM": "one side, unverified"}[lab]
        txt(d, lx, y + 3, desc, f_sans(9), GREY)
        lx += int(d.textlength(desc, font=f_sans(9))) + 10
    txt(d, W - M, y + 3, "≈ approx. time · no market moves on a Saturday · all art drawn",
        f_sans(9), GREY, anchor="ra")
    img.save("entry.png")
    img.resize((300, 300)).save("preview_300.png")
    print("saved entry.png", os.path.getsize("entry.png"), "bytes")

if __name__ == "__main__":
    main()
