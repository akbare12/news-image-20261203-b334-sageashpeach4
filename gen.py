#!/usr/bin/env python3
"""Render the 3 December 2026 world-news broadsheet (1024x1024, deterministic).

Geometry for this account: sage / ash / peach palette, peach masthead,
KPI + timeline strips on top, 3 lead cards + 5 + 5, DATE CHECK bottom-left,
two-column ALSO list in the middle, dot-matrix world map on the right.
Facts come verbatim from the verified 3 Dec 2026 pool; only layout varies.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
INK = (34, 39, 31)
CREAM = (251, 247, 238)
PEACH = (245, 198, 165)
PEACH_D = (232, 131, 107)
SAGE = (156, 175, 136)
SAGE_D = (62, 86, 65)
ASH = (232, 230, 223)
ASH_D = (107, 114, 128)
RED = (179, 58, 58)
WHITE = (255, 255, 255)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_font(draw, text, path, size, width, floor=8):
    while size > floor and draw.textlength(text, font=font(path, size)) > width:
        size -= 0.5
    return font(path, int(size))


# num, kicker, headline, body, source, badge, why (leads only)
CARDS = [
    (1, "UKRAINE · WAR", "Russian missile hits Kyiv mall roof",
     "4 dead Thursday; Wednesday barrage killed 25, hit German embassy + Opera, 90+ hurt.",
     "BBC · Reuters", "CONFIRMED", "Capital under fire; civilian toll rising."),
    (2, "NEPAL · DISASTER", "3,915 missing declared dead",
     "Toll 5,366 dead; 1,370 missing, 33,000 affected, $4.77bn rebuild.",
     "Reuters · AP", "OFFICIAL", "A defining Himalayan climate disaster."),
    (3, "IRAN · ENERGY", "Tanker blast claim at Hormuz",
     "IRGC claims mining; US denies ship hit, lane clear. Oil −2.6% to $84.72.",
     "Reuters", "CLAIM", "Energy markets hang on this strait."),
    (4, "CHINA · N. KOREA", "Kim ends rare China visit",
     "Home by armoured train after tea with Xi in Tianjin.",
     "Yonhap · Reuters", "REPORTED", ""),
    (5, "CRYPTO", "Bitcoin plunges 14%",
     "Crypto below $2tn after NSA quantum-AI warning.",
     "Reuters · BBC", "CONFIRMED", ""),
    (6, "S. KOREA", "Kim Keon Hee 5-yr term upheld",
     "Supreme Court ruling Thursday; 9 years in total.",
     "Reuters · AP", "CONFIRMED", ""),
    (7, "SPACE · SCIENCE", "Europa Clipper swings by Earth",
     "20:14 UTC, ±3,200 km over W. Atlantic, Jupiter-bound.",
     "NASA JPL · BBC", "TODAY", ""),
    (8, "GLOBAL · CLIMATE", "Strongest El Niño since 1950",
     "WMO: lasts to March; heat + flood risk worldwide.",
     "Reuters · UN", "OFFICIAL", ""),
    (9, "GAZA · AID", "Storm floods 20,000+ tents",
     "4,902 families, 67 sites; five children drowned; 1.4m in tents.",
     "UN OCHA · CARE", "REPORTED", ""),
    (10, "INDIA", "850-seat delimitation passed",
     "177–65 vote; 33% women's quota for the 2029 election.",
     "Hindu BusinessLine · ANI", "CONFIRMED", ""),
    (11, "EUROPE", "French nuclear umbrella for Denmark",
     "Paris pact; no French weapons in Denmark, Paris in control.",
     "Reuters · Élysée", "OFFICIAL", ""),
    (12, "BRITAIN · CYBER", "Ransomware payments banned",
     "Hospitals/schools barred; big firms report in 72h.",
     "Reuters · BBC", "OFFICIAL", ""),
    (13, "SAUDI · SYRIA", "Syrian navy chief dies in Saudi",
     "Called training accident; Syrian sources blame Houthi strike.",
     "AP · Reuters", "REPORTED", ""),
]

ALSO = [
    "El Salvador anti-gang move — France 24",
    "Pope condemns church arson — AP",
    "Senate grills Nvidia's Huang — AP",
    "Gaza force adds 3 nations — Reuters",
    "Vatican blames Church on abuse — Reuters",
    "Yamal out to 2027 — Reuters",
    "Nobel chair ousted, 1st in 125y — BBC",
    "Sudan: 19m acutely hungry — UN",
    "Japan rejects China sea claim — SCMP",
    "Eisenkot talks snag on rabbis — AP",
    "Brent settles $95.53 — Markets",
    "Sri Lanka flood toll 355 — Wires",
    "Gukesh–Sindarov 4.5–2.5 — Chess Wires",
    "Fort Hood execution path cleared — AP",
    "Mackay M5.3, 02:21 UTC — 9 News",
    "Haaland 100th home goal; Leeds 2–0 — Reuters",
    "Dončić 45-pt triple-double — Field Level",
    "Hyland buzzer-beater — Field Level",
    "Trump 6–2, Wu 6–5, York — Sportradar",
    "Knight Riders chase 155 — Sportradar",
    "Dow +322, 7th straight rise — Reuters",
    "Gold +1.6% to $3,662/oz — Reuters",
    "Sensex −263, pre-RBI — Hindu BusinessLine",
    "Safran buys Theon €3.9bn — Reuters",
    "Hershey buys BUILT $2.8bn — Reuters",
    "Tech Mahindra Gemini, 50k staff — ANI",
    "Brain ageing + APOE study — Mayo · Neuron",
    "Colorado snow 5–10in, I-25 — NWS",
]

DATE_CHECK = [
    "Mauritania migrant boat sank 30 Nov; toll out 1–2 Dec",
    "Copernicus Nov heat record +2.05°C — 2 Dec",
    "Spotify Wrapped / Bad Bunny — 2 Dec",
    "Warren Buffett dies aged 96 — 1 Dec",
    "Michael Caine dies aged 93 — 1 Dec",
    "Kim Jong Un arrived Beijing — 1 Dec (return: 3 Dec)",
    "FAO food-price report — 2 Dec",
]

KPIS = [("5,366", "Nepal flood dead"), ("−14%", "Bitcoin in a day"),
        ("20,000+", "Gaza tents flooded"), ("850", "India seats passed"),
        ("$95.53", "Brent settle"), ("41", "stories today")]

# lon/lat pins for cards 1..13
PINS = [(30.5, 50.4), (84, 28), (56.5, 26.5), (117, 39), (-74, 40.7),
        (127, 37.5), (-25, 5), (-150, 0), (34.3, 31.5), (78, 21),
        (10, 54), (-1, 53), (45, 24)]

# Simplified continent polygons (lon, lat) for the dot-matrix map.
LAND = [
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66),
     (-80, 73), (-75, 72), (-65, 62), (-55, 52), (-65, 45), (-70, 42),
     (-74, 39), (-76, 35), (-80, 32), (-81, 26), (-84, 30), (-89, 30),
     (-94, 29), (-97, 26), (-97, 22), (-94, 18), (-90, 21), (-87, 21),
     (-88, 16), (-83, 9), (-79, 9), (-83, 15), (-92, 15), (-97, 16),
     (-105, 20), (-110, 24), (-114, 29), (-117, 33), (-122, 37),
     (-124, 46), (-130, 55), (-150, 60), (-162, 61)],
    [(-79, 9), (-72, 12), (-64, 10), (-52, 5), (-44, -3), (-35, -8),
     (-39, -15), (-40, -22), (-48, -26), (-52, -33), (-58, -39),
     (-65, -41), (-65, -45), (-67, -50), (-69, -54), (-71, -54),
     (-74, -50), (-73, -44), (-73, -37), (-70, -30), (-70, -20),
     (-75, -15), (-79, -8), (-80, -4), (-77, 4)],
    [(-17, 15), (-10, 31), (0, 36), (10, 37), (20, 32), (30, 31),
     (35, 28), (38, 22), (43, 12), (51, 12), (48, 5), (42, -5),
     (40, -15), (36, -22), (33, -27), (28, -33), (20, -35), (17, -32),
     (14, -22), (12, -15), (9, -2), (9, 4), (-8, 5), (-13, 8)],
    [(-10, 36), (-9, 43), (-2, 44), (-5, 48), (0, 46), (-1, 50),
     (5, 53), (8, 55), (8, 57), (18, 56), (21, 55), (24, 58),
     (28, 59), (30, 60), (23, 65), (25, 71), (18, 69), (12, 65),
     (5, 61), (5, 58), (10, 59), (18, 59), (30, 70), (45, 68),
     (60, 69), (40, 64), (32, 55), (28, 45), (23, 40), (19, 42),
     (12, 44), (8, 44), (3, 43), (3, 42), (-2, 37)],
    [(28, 41), (36, 36), (48, 30), (50, 26), (55, 24), (59, 22),
     (61, 25), (66, 25), (72, 20), (76, 10), (80, 13), (88, 22),
     (92, 21), (94, 17), (98, 10), (100, 6), (103, 2), (104, 8),
     (107, 12), (109, 15), (106, 20), (110, 20), (114, 22), (118, 25),
     (122, 28), (122, 31), (120, 34), (122, 37), (126, 38), (129, 40),
     (127, 40), (130, 42), (132, 43), (135, 45), (140, 48), (142, 52),
     (156, 52), (162, 60), (170, 66), (178, 65), (170, 70), (150, 70),
     (130, 72), (110, 74), (90, 75), (70, 72), (55, 69), (45, 68),
     (40, 60), (35, 50), (30, 46)],
    [(113, -22), (114, -28), (115, -34), (118, -35), (124, -33),
     (130, -32), (135, -35), (138, -36), (140, -38), (145, -38),
     (150, -37), (153, -30), (153, -26), (151, -24), (149, -20),
     (146, -19), (143, -15), (142, -11), (141, -13), (136, -15),
     (136, -12), (132, -11), (130, -13), (126, -14), (122, -17),
     (118, -20), (114, -22)],
    [(130, 31), (133, 34), (137, 35), (140, 36), (141, 40), (142, 44),
     (140, 44), (139, 38), (135, 34), (131, 33)],
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51)],
]


def scene(d, num, x, y, w, h):
    """Flat-vector mini scene per card, sage/ash/peach palette."""
    d.rectangle([x, y, x + w, y + h], fill=(240, 236, 224))
    cx, cy = x + w // 2, y + h // 2
    u = max(7, min(h // 3, w // 16))
    if num == 1:  # mall + smoke + missile trail
        d.rectangle([x + 44, cy - u, x + w - 84, y + h - 4], fill=ASH_D)
        for i in range(5):
            wx = x + 56 + i * ((w - 150) // 4)
            d.rectangle([wx, cy + 2, wx + 18, cy + u], fill=PEACH)
        d.line([x + 8, y + 5, cx + u, cy - u], fill=RED, width=3)
        d.ellipse([cx + u, y + 2, cx + 3 * u, cy - 2], fill=(170, 170, 165))
    elif num == 2:  # mountain + flood + tent
        d.polygon([(x + 26, y + h - 6), (cx - 44, y + 4), (cx + 26, y + h - 6)], fill=SAGE_D)
        d.polygon([(cx - 58, y + 12), (cx - 44, y + 4), (cx - 32, y + 12)], fill=WHITE)
        for i in range(3):
            yy = y + h - 12 + i * 4
            d.arc([x + 6 + i * 14, yy - 6, x + 46 + i * 14, yy + 6], 0, 180, fill=(90, 130, 160), width=3)
        d.polygon([(cx + 2 * u, y + h - 6), (cx + 3 * u, cy), (cx + 4 * u, y + h - 6)], fill=PEACH_D)
    elif num == 3:  # tanker + mine + waves
        d.polygon([(x + 12, cy + u), (x + w - 30, cy + u), (x + w - 44, y + h - 8),
                   (x + 26, y + h - 8)], fill=SAGE_D)
        d.rectangle([cx - 2 * u, cy - u, cx + u, cy + u], fill=ASH_D)
        d.ellipse([x + w - 26, cy - 8, x + w - 10, cy + 8], fill=RED)
        for a in range(0, 360, 45):
            import math
            d.line([x + w - 18, cy, x + w - 18 + 12 * math.cos(math.radians(a)),
                    cy + 12 * math.sin(math.radians(a))], fill=RED, width=2)
    elif num == 4:  # armoured train
        d.rectangle([x + 12, cy - u, x + w - 24, cy + u], fill=SAGE_D)
        d.polygon([(x + w - 24, cy - u), (x + w - 8, cy + u), (x + w - 24, cy + u)], fill=ASH_D)
        for i in range(4):
            d.rectangle([x + 20 + i * (w // 5), cy - u + 5,
                         x + 34 + i * (w // 5), cy - 2], fill=PEACH)
        d.line([x + 6, y + h - 6, x + w - 6, y + h - 6], fill=INK, width=3)
    elif num == 5:  # bitcoin coin + plunging chart
        r = h // 2 - 4
        d.ellipse([x + 14, cy - r, x + 14 + 2 * r, cy + r], fill=(240, 180, 60), outline=INK, width=2)
        d.text((x + 14 + r, cy), "₿", font=font(SANSB, r), fill=INK, anchor="mm")
        pts = [(cx, y + 8), (cx + u, cy - 4), (cx + 2 * u, cy + 2), (x + w - 12, y + h - 8)]
        d.line(pts, fill=RED, width=4)
    elif num == 6:  # courthouse + gavel
        d.polygon([(x + 16, cy - u), (cx, y + 5), (x + w - 40, cy - u)], fill=SAGE_D)
        for i in range(4):
            xx = x + 24 + i * ((w - 70) // 3)
            d.rectangle([xx, cy - u + 3, xx + 7, y + h - 8], fill=ASH_D)
        d.rectangle([x + w - 34, cy - 4, x + w - 14, cy + 4], fill=(140, 95, 60))
        d.line([x + w - 24, cy + 4, x + w - 16, y + h - 6], fill=(140, 95, 60), width=4)
    elif num == 7:  # spacecraft + earth + arc
        r = h // 3
        d.ellipse([x + w - 16 - 2 * r, cy - r, x + w - 16, cy + r], fill=(90, 140, 190))
        d.arc([x + 8, y + 2, x + w - 20, y + h + 14], 200, 340, fill=PEACH_D, width=3)
        d.rectangle([x + 18, cy - 5, x + 44, cy + 5], fill=ASH_D)
        d.rectangle([x + 8, cy - 12, x + 18, cy + 12], fill=SAGE)
        d.rectangle([x + 44, cy - 12, x + 54, cy + 12], fill=SAGE)
    elif num == 8:  # sun + pacific wave
        r = h // 3
        d.ellipse([x + 16, y + 6, x + 16 + 2 * r, y + 6 + 2 * r], fill=(245, 170, 60))
        for i in range(3):
            yy = cy + i * 7
            d.arc([cx - u, yy - 8, cx + 3 * u, yy + 8], 0, 180, fill=(90, 130, 160), width=4)
    elif num == 9:  # tents + puddle
        for i in range(3):
            tx = x + 16 + i * ((w - 40) // 3)
            d.polygon([(tx, y + h - 12), (tx + u, cy - u), (tx + 2 * u, y + h - 12)],
                      fill=PEACH if i % 2 else SAGE)
        d.ellipse([x + 12, y + h - 12, x + w - 12, y + h - 3], fill=(120, 160, 190))
    elif num == 10:  # parliament dome
        d.arc([cx - 2 * u, y + 2, cx + 2 * u, cy + 6], 180, 360, fill=SAGE_D, width=6)
        d.line([cx, y + 2, cx, y + 9], fill=INK, width=3)
        d.rectangle([x + 16, y + h - 13, x + w - 16, y + h - 5], fill=ASH_D)
        for i in range(5):
            xx = x + 24 + i * ((w - 56) // 4)
            d.rectangle([xx, cy + 3, xx + 6, y + h - 6], fill=CREAM)
    elif num == 11:  # umbrella over europe blob
        d.pieslice([cx - 42, y + 1, cx + 42, cy + 2 * u], 180, 360, fill=PEACH_D)
        d.line([cx, cy, cx, y + h - 8], fill=INK, width=3)
        d.arc([cx, y + h - 16, cx + 16, y + h - 2], 0, 180, fill=INK, width=3)
        d.ellipse([x + 14, cy + 2, x + 14 + u, cy + 2 + u], fill=SAGE)
        d.ellipse([x + w - 14 - u, cy + 2, x + w - 14, cy + 2 + u], fill=SAGE)
    elif num == 12:  # shield + lock
        d.polygon([(cx - 15, y + 3), (cx + 15, y + 3), (cx + 15, cy),
                   (cx, y + h - 3), (cx - 15, cy)], fill=SAGE_D)
        d.rectangle([cx - 9, cy - 2, cx + 9, cy + 12], fill=PEACH)
        d.arc([cx - 7, cy - 14, cx + 7, cy + 2], 180, 360, fill=PEACH, width=4)
        d.ellipse([cx - 3, cy + 2, cx + 3, cy + 8], fill=INK)
    else:  # 13 warship + anchor
        d.polygon([(x + 12, cy + u), (x + w - 40, cy + u), (x + w - 54, y + h - 8),
                   (x + 26, y + h - 8)], fill=ASH_D)
        d.rectangle([cx - u, cy - u, cx + u, cy + u], fill=SAGE_D)
        ax = x + w - 24
        d.line([ax, y + 8, ax, y + h - 10], fill=INK, width=3)
        d.arc([ax - 11, y + h - 24, ax + 11, y + h - 4], 20, 160, fill=INK, width=3)
        d.ellipse([ax - 5, y + 4, ax + 5, y + 14], outline=INK, width=2)


def badge(d, text, x_right, y):
    f = font(SANSB, 10)
    tw = d.textlength(text, font=f)
    col = RED if text == "CLAIM" else SAGE_D
    d.rounded_rectangle([x_right - tw - 12, y, x_right, y + 16], 8, fill=col)
    d.text((x_right - tw - 6, y + 8), text, font=f, fill=WHITE, anchor="lm")


def card(d, c, x, y, w, h, lead=False):
    num, kicker, head, body, src, status, why = c
    d.rounded_rectangle([x, y, x + w, y + h], 8, fill=WHITE, outline=SAGE, width=2)
    d.ellipse([x + 8, y + 7, x + 32, y + 31], fill=PEACH_D)
    d.text((x + 20, y + 19), str(num), font=font(SANSB, 14), fill=WHITE, anchor="mm")
    badge_w = d.textlength(status, font=font(SANSB, 10)) + 20
    d.text((x + 38, y + 10), kicker,
           font=fit_font(d, kicker, SANSB, 11 if lead else 10, w - 46 - badge_w),
           fill=SAGE_D)
    badge(d, status, x + w - 8, y + 7)
    hy = y + 28
    hf = font(SERIF, 20 if lead else 14)
    for line in wrap(d, head, hf, w - 16)[:2]:
        d.text((x + 8, hy), line, font=hf, fill=INK)
        hy += 23 if lead else 17
    sh = 34 if lead else 26
    scene(d, num, x + 8, hy + 2, w - 16, sh)
    by = hy + sh + 6
    bf = font(SANS, 11 if lead else 10.5)
    for line in wrap(d, body, bf, w - 16)[:3]:
        d.text((x + 8, by), line, font=bf, fill=(60, 64, 58))
        by += 14 if lead else 13
    if lead and why:
        d.rectangle([x + 8, y + h - 40, x + w - 8, y + h - 22], fill=(243, 238, 226))
        d.text((x + 12, y + h - 37), "WHY IT MATTERS: " + why,
               font=fit_font(d, "WHY IT MATTERS: " + why, SANSB, 11, w - 24), fill=SAGE_D)
    d.text((x + 8, y + h - 18), src, font=font(SANS, 10), fill=ASH_D)


def in_poly(lon, lat, poly):
    inside = False
    j = len(poly) - 1
    for i in range(len(poly)):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > lat) != (yj > lat)) and \
                (lon < (xj - xi) * (lat - yi) / (yj - yi) + xi):
            inside = not inside
        j = i
    return inside


def draw_map(d, x, y, w, h):
    d.rounded_rectangle([x, y, x + w, y + h], 8, fill=(238, 242, 235), outline=SAGE, width=2)
    d.text((x + 10, y + 8), "WHERE IT HAPPENED", font=font(SANSB, 13), fill=SAGE_D)
    mx, my, mw, mh = x + 8, y + 34, w - 16, h - 46
    for gy in range(28):
        lat = 74 - gy * (132 / 27)
        for gx in range(34):
            lon = -170 + gx * (360 / 33)
            if any(in_poly(lon, lat, p) for p in LAND):
                px = mx + gx * mw / 33
                py = my + gy * mh / 27
                d.ellipse([px - 2.4, py - 2.4, px + 2.4, py + 2.4], fill=SAGE)
    offsets = {1: (13, -9), 3: (15, 5), 9: (-14, 9), 11: (-15, -11),
               12: (-17, 7), 13: (2, 15)}
    for i, (lon, lat) in enumerate(PINS, 1):
        px = mx + (lon + 170) / 360 * mw
        py = my + (74 - lat) / 132 * mh
        ox, oy = offsets.get(i, (0, 0))
        if ox or oy:
            d.line([px, py, px + ox, py + oy], fill=PEACH_D, width=2)
        px, py = px + ox, py + oy
        d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=PEACH_D, outline=WHITE, width=2)
        d.text((px, py), str(i), font=font(SANSB, 10), fill=WHITE, anchor="mm")


def render(path="entry.png"):
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    # top sage strip
    d.rectangle([0, 0, W, 26], fill=SAGE_D)
    d.text((12, 13), "THE DAILY WORLD", font=font(SANSB, 14), fill=WHITE, anchor="lm")
    d.text((W - 12, 13), "41 STORIES · THURSDAY EDITION", font=font(SANSB, 13),
           fill=PEACH, anchor="rm")
    # peach masthead
    d.rectangle([0, 26, W, 116], fill=PEACH)
    d.rectangle([0, 112, W, 116], fill=PEACH_D)
    d.text((14, 44), "THURSDAY", font=font(SANSB, 17), fill=SAGE_D)
    d.text((14, 68), "World news,\none page", font=font(SANS, 14), fill=INK)
    d.text((W // 2, 71), "3 DECEMBER 2026", font=font(SERIF, 60), fill=INK, anchor="mm")
    d.text((W - 14, 44), "13 LEAD CARDS", font=font(SANSB, 15), fill=SAGE_D, anchor="ra")
    d.text((W - 14, 68), "28 ALSO ITEMS", font=font(SANS, 14), fill=INK, anchor="ra")
    # KPI strip
    d.rectangle([0, 116, W, 150], fill=INK)
    cw = W / 6
    for i, (big, small) in enumerate(KPIS):
        cx = i * cw + cw / 2
        d.text((cx, 118), big, font=font(SANSB, 18), fill=PEACH, anchor="ma")
        d.text((cx, 138), small, font=font(SANS, 10), fill=ASH, anchor="ma")
    # timeline strip
    d.rectangle([0, 150, W, 174], fill=ASH)
    tl = "TIMELINE UTC   02:21 Mackay M5.3 quake   ·   TODAY Kyiv strike · Nepal toll · Hormuz claim   ·   20:14 Europa Clipper flyby"
    d.text((W // 2, 162), tl, font=fit_font(d, tl, SANSB, 13, W - 20), fill=INK, anchor="mm")
    # cards: 3 lead + 5 + 5
    lead_w = (W - 16 - 16) / 3
    for i in range(3):
        card(d, CARDS[i], 8 + i * (lead_w + 8), 178, lead_w, 190, lead=True)
    small_w = (W - 16 - 32) / 5
    for r in range(2):
        for i in range(5):
            card(d, CARDS[3 + r * 5 + i], 8 + i * (small_w + 8),
                 374 + r * 156, small_w, 150)
    # bottom band: DATE CHECK left, ALSO middle (2 cols), map right
    by, bh = 686, 330
    d.rounded_rectangle([8, by, 258, by + bh], 8, fill=(250, 238, 232), outline=RED, width=2)
    d.text((18, by + 10), "DATE CHECK", font=font(SANSB, 19), fill=RED)
    d.text((18, by + 36), "NOT 3 DEC — left out on purpose", font=font(SANSB, 11), fill=RED)
    yy = by + 60
    for item in DATE_CHECK:
        for line in wrap(d, "• " + item, font(SANS, 12), 228):
            d.text((18, yy), line, font=font(SANS, 12), fill=INK)
            yy += 16
        yy += 7
    d.rounded_rectangle([264, by, 754, by + bh], 8, fill=WHITE, outline=SAGE, width=2)
    d.text((274, by + 8), "ALSO TODAY · 14–41", font=font(SANSB, 15), fill=SAGE_D)
    col_w = (490 - 24) / 2
    for i, item in enumerate(ALSO):
        col, row = divmod(i, 14)
        xx = 274 + col * (col_w + 8)
        yy = by + 34 + row * 21
        d.ellipse([xx, yy + 1, xx + 19, yy + 20], fill=SAGE)
        d.text((xx + 9.5, yy + 10.5), str(14 + i), font=font(SANSB, 9),
               fill=WHITE, anchor="mm")
        d.text((xx + 23, yy + 3), item,
               font=fit_font(d, item, SANS, 11.5, col_w - 25), fill=INK)
    draw_map(d, 760, by, 256, bh)
    img.save(path, optimize=True)
    return img


def dhash(img):
    small = img.convert("L").resize((9, 8))
    px = list(small.getdata())
    bits = 0
    for r in range(8):
        for c in range(8):
            bits = (bits << 1) | (1 if px[r * 9 + c] > px[r * 9 + c + 1] else 0)
    return bits


if __name__ == "__main__":
    im = render()
    print("entry.png", im.size, "dHash %016x" % dhash(im))
