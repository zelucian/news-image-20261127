#!/usr/bin/env python3
"""Draw the front page for Friday 27 November 2026, "The World in One Day".

Pure Pillow, no network, no clock, no randomness: running this file always
produces the same entry.png bytes. Every story on the page was checked
against its named source as happening on, or first reported on, Friday
27 November 2026 in some time zone, and re-verified on the morning of the
27th: the Mecca talks and the NRF figures against Reuters, the Okinawa
rainband against JMA reports (79.5 mm in one hour at Higashi), the MIKTA
opening against the Australian Parliament notice, the chess rest day and
the Qatar GP timetable against their schedules. Big stories from earlier
days are not dressed up as today's: they sit in the DATE CHECK panel with
their real dates. The semi-final that was played on Thursday (Sri Lanka A
beat India A) is in DATE CHECK; today's semi is Pakistan Shaheens against
Bangladesh A. The program that ships (main.ts) only copies the finished
image; this file is the press that printed it.
"""

from PIL import Image, ImageDraw, ImageFont

W = 1024
H = 1024
EDGE = 26
RIGHT = W - EDGE

PAPER = (250, 246, 236)
CARD = (255, 253, 247)
INK = (24, 24, 28)
BODY = (44, 44, 48)
SOFT = (92, 90, 84)
NAVY = (22, 46, 90)
RED = (172, 28, 28)
GOLD = (186, 142, 34)
SEA = (223, 230, 235)
LAND = (204, 193, 159)
COAST = (148, 136, 106)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = "DejaVuSerif-Bold.ttf"
SANS = "DejaVuSans.ttf"
SANS_B = "DejaVuSans-Bold.ttf"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


img = Image.new("RGB", (W, H), PAPER)
dr = ImageDraw.Draw(img)


def tw(text, fnt):
    return dr.textlength(text, font=fnt)


def centred(y, text, fnt, fill):
    dr.text(((W - tw(text, fnt)) / 2, y), text, font=fnt, fill=fill)


def wrap(text, fnt, width):
    """Greedy word wrap against pixel width; returns the list of lines."""
    lines = []
    current = ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if tw(trial, fnt) <= width or not current:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def para(x, y, text, fnt, fill, width, leading):
    for line in wrap(text, fnt, width):
        dr.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(y, fill=(120, 112, 96), width=1):
    dr.line([EDGE, y, RIGHT, y], fill=fill, width=width)


# ---------------------------------------------------------------- masthead
centred(14, "EARLY EDITION — FRIDAY'S FIRST REPORTS AND THE DAY'S SCHEDULED EVENTS",
        font(SANS_B, 13), SOFT)
rule(38)
centred(46, "THE WORLD IN ONE DAY", font(SERIF_B, 56), INK)
dr.rectangle([EDGE, 116, RIGHT, 160], fill=NAVY)
centred(123, "FRIDAY 27 NOVEMBER 2026", font(SANS_B, 32), (255, 255, 255))
centred(168, "One image of one day's world news — everything below happened, or was "
             "first reported, on Friday 27 November 2026.",
        font(SANS, 14), BODY)
centred(190, "Drawn in Friday's first UTC hours: Asia-Pacific's morning is in; "
             "Europe and the Americas were still waking up.",
        font(SANS, 12), SOFT)

# ------------------------------------------------------------------ heroes
HEROES = [
    ("DIPLOMACY — ISLAMABAD, PAKISTAN", NAVY,
     "Mecca Defence Alliance talks open in Islamabad",
     "Foreign ministers of the three allies meet Friday–Saturday — the first "
     "ministerial session since the Mecca-signed pact took effect this month.",
     "REUTERS"),
    ("UNITED STATES — RETAIL", (28, 118, 66),
     "Black Friday: 182.7M to shop the holiday weekend",
     "The NRF expects 182.7 million shoppers over the Thanksgiving "
     "weekend — 126 million on Black Friday itself — and a first "
     "$1.013 trillion season, up 4.2%.",
     "NRF SURVEY, VIA AP"),
    ("JAPAN — SEVERE WEATHER", RED,
     "Rainband drenches Okinawa; Level 4 warnings",
     "A linear rainband stalled over northern Okinawa: about 80 mm of "
     "rain in one hour in Higashi Village. Level 4 warnings for Nago, "
     "Higashi, Kunigami, Kin.",
     "JMA / KYODO REPORTS"),
]


def hero(x, y, w, h, tag, colour, head, deck, source):
    dr.rectangle([x, y, x + w, y + h], fill=CARD, outline=(120, 112, 96), width=1)
    dr.rectangle([x, y, x + w, y + 24], fill=colour)
    dr.text((x + 10, y + 5), tag, font=font(SANS_B, 12), fill=(255, 255, 255))
    yy = para(x + 12, y + 34, head, font(SANS_B, 20), INK, w - 24, 24)
    para(x + 12, yy + 5, deck, font(SANS, 13), BODY, w - 24, 16)
    dr.text((x + 12, y + h - 20), "SOURCE: " + source,
            font=font(SANS_B, 10), fill=SOFT)


for i, hdata in enumerate(HEROES):
    hero(EDGE + i * 328, 212, 316, 200, *hdata)

# ---------------------------------------------------------------- timeline
CLOCK = [
    ("03:15 JST", "Level 4 landslide warning, northern Okinawa"),
    ("10:30 AEDT", "MIKTA speakers open in Canberra"),
    ("FRIDAY", "Defence-alliance talks, day one, Islamabad"),
    ("16:30 AST", "F1 first practice, Lusail"),
    ("20:00 AST", "F1 second practice, under lights"),
    ("FRI — USA", "Black Friday: 126M expected to shop"),
]

dr.rectangle([EDGE, 422, RIGHT, 490], fill=NAVY)
dr.text((EDGE + 12, 429), "AROUND THE CLOCK — FRIDAY IN LOCAL TIMES",
        font=font(SANS_B, 11), fill=(240, 205, 110))
for i, (when, what) in enumerate(CLOCK):
    bx = EDGE + 12 + i * 162
    dr.text((bx, 448), when, font=font(SANS_B, 14), fill=(240, 205, 110))
    para(bx, 466, what, font(SANS, 10), (235, 238, 245), 152, 12)

# ------------------------------------------------------------- story list
TEAL = (0, 108, 108)
ORANGE = (188, 108, 18)
PURPLE = (104, 58, 140)
BROWN = (146, 96, 20)
GREEN = (28, 118, 66)

ITEMS = [
    (4, "WORLD", NAVY, "MIKTA parliament speakers meet in Canberra",
     "Speakers of Mexico, Indonesia, Korea and Türkiye join the hosts.",
     "AUSTRALIAN PARLIAMENT"),
    (5, "AFRICA", BROWN, "Youth Connekt Africa Summit closes in Kigali",
     "Final day of the AU-backed summit (25–27 Nov), opened by Kagame.",
     "YOUTH CONNEKT AFRICA"),
    (6, "EUROPE", PURPLE, "'No 10 cut corners' on Mandelson vetting",
     "Its lead story: fast-tracked vetting of Mandelson's business links.",
     "THE i PAPER"),
    (7, "ASIA-PACIFIC", TEAL, "Fire-ant control order takes effect at Auburn",
     "Soil and mulch curbs start Friday at the Auburn nest.",
     "NSW DPIRD"),
    (8, "ASIA-PACIFIC", TEAL, "Flinders Island bushfire still out of control",
     "about 14,000 ha burned; up to six homes damaged or destroyed.",
     "ABC / TAS FIRE SERVICE"),
    (9, "ASIA", ORANGE, "India: top court rules on PMLA bench",
     "Supreme Court: attachment bench must include a judicial member.",
     "BAR & BENCH"),
    (10, "BUSINESS", GREEN, "JERA in talks with Anthropic, Meta on data centres",
     "Data centres beside Tokyo-area power plants for US tech giants.",
     "NIKKEI VIA REUTERS"),
    (11, "SPORT", RED, "Qatar GP weekend opens with Friday practice",
     "Penultimate round: FP1 16:30, FP2 20:00 local; race Sunday night.",
     "FORMULA 1"),
    (12, "SPORT", RED, "World chess title match pauses for a rest day",
     "Level 1.5–1.5 after three draws; Game 4 Saturday, Gukesh White.",
     "FIDE REPORTS"),
    (13, "SPORT", RED, "Pakistan Shaheens meet Bangladesh A in Rising Stars semi",
     "Second semi in Doha today; winners meet Sri Lanka A on Sunday.",
     "TOURNAMENT REPORTS"),
]

LIST_X = EDGE
LIST_W = 580


def item(y, num, section, colour, head, deck, source):
    dr.rectangle([LIST_X, y + 1, LIST_X + 22, y + 21], fill=colour)
    n = str(num)
    nf = font(SANS_B, 11)
    dr.text((LIST_X + (22 - tw(n, nf)) / 2, y + 5), n, font=nf, fill=(255, 255, 255))
    sx = LIST_X + 30
    sf = font(SANS_B, 10)
    dr.text((sx, y + 2), section, font=sf, fill=colour)
    hx = sx + tw(section, sf) + 8
    dr.text((hx, y - 1), head, font=font(SANS_B, 15), fill=INK)
    dr.text((sx, y + 21), deck, font=font(SANS, 12), fill=BODY)
    srcf = font(SANS_B, 9)
    dr.text((LIST_X + LIST_W - tw(source, srcf), y + 24), source, font=srcf, fill=SOFT)


ly = 502
for idata in ITEMS:
    item(ly, *idata)
    ly += 38

# -------------------------------------------------------------------- map
MAP_X = 618
MAP_W = RIGHT - MAP_X
dr.text((MAP_X, 502), "WHERE IT HAPPENED", font=font(SANS_B, 13), fill=INK)
note = "story numbers"
nf2 = font(SANS, 10)
dr.text((RIGHT - tw(note, nf2), 505), note, font=nf2, fill=SOFT)
MAP_Y = 524
MAP_H = 168
dr.rectangle([MAP_X, MAP_Y, RIGHT, MAP_Y + MAP_H], fill=SEA, outline=COAST, width=1)


def proj(lon, lat):
    return (MAP_X + (lon + 180) / 360 * MAP_W,
            MAP_Y + (90 - lat) / 180 * MAP_H)


def landmass(points):
    dr.polygon([proj(lon, lat) for lon, lat in points], fill=LAND, outline=COAST)


NORTH_AMERICA = [(-168, 66), (-150, 70), (-135, 71), (-120, 72), (-105, 73),
                 (-92, 78), (-85, 70), (-82, 68), (-78, 62), (-70, 58),
                 (-60, 52), (-56, 50), (-65, 45), (-70, 43), (-73, 40),
                 (-75, 37), (-76, 34), (-80, 31), (-81, 25), (-84, 29),
                 (-89, 29), (-94, 29), (-97, 26), (-97, 20), (-94, 16),
                 (-87, 13), (-83, 9), (-79, 9), (-85, 11), (-92, 15),
                 (-97, 16), (-102, 18), (-105, 20), (-108, 23), (-110, 24),
                 (-114, 29), (-117, 33), (-122, 37), (-124, 42), (-124, 47),
                 (-128, 52), (-133, 57), (-140, 60), (-152, 58), (-158, 55),
                 (-165, 60)]
SOUTH_AMERICA = [(-79, 9), (-76, 11), (-71, 12), (-64, 11), (-59, 8),
                 (-52, 5), (-50, 0), (-44, -3), (-35, -8), (-38, -13),
                 (-39, -17), (-41, -23), (-48, -27), (-52, -33), (-57, -38),
                 (-62, -41), (-65, -45), (-67, -50), (-68, -54), (-71, -55),
                 (-74, -51), (-74, -44), (-73, -37), (-72, -30), (-70, -23),
                 (-70, -18), (-75, -15), (-77, -12), (-80, -6), (-80, -3),
                 (-77, 1), (-77, 4), (-79, 7)]
AFRICA = [(-9, 32), (-6, 35), (0, 36), (9, 37), (11, 34), (20, 32),
          (30, 31), (33, 28), (35, 24), (37, 21), (39, 15), (42, 12),
          (44, 11), (48, 11), (51, 12), (48, 6), (42, 0), (40, -6),
          (40, -12), (39, -18), (37, -22), (35, -26), (32, -29), (28, -33),
          (24, -34), (19, -35), (17, -33), (16, -28), (14, -22), (13, -15),
          (12, -8), (10, -2), (9, 3), (6, 4), (0, 5), (-4, 5), (-8, 4),
          (-12, 7), (-15, 10), (-17, 13), (-17, 16), (-16, 20), (-16, 24),
          (-15, 28), (-13, 29), (-10, 31)]
EURASIA = [(-9, 37), (-9, 43), (-2, 49), (-4, 48), (-1, 50), (2, 51),
           (5, 53), (7, 55), (8, 57), (11, 57), (16, 57), (20, 55),
           (23, 57), (24, 59), (29, 60), (30, 63), (31, 67), (35, 66),
           (42, 68), (52, 68), (64, 69), (74, 71), (84, 73), (94, 76),
           (103, 77), (112, 74), (122, 73), (132, 72), (142, 71), (152, 70),
           (160, 68), (170, 67), (178, 66), (179, 64), (170, 60), (162, 59),
           (158, 55), (156, 51), (150, 46), (143, 43), (141, 40), (140, 36),
           (136, 34), (131, 33), (128, 34), (126, 38), (122, 37), (121, 33),
           (122, 29), (119, 26), (113, 22), (109, 19), (108, 13), (107, 9),
           (104, 3), (101, 2), (99, 6), (98, 10), (96, 15), (93, 17),
           (90, 21), (88, 22), (85, 20), (82, 16), (80, 13), (78, 9),
           (76, 10), (74, 14), (72, 19), (69, 22), (66, 25), (61, 25),
           (57, 26), (52, 28), (50, 29), (49, 30), (50, 26), (54, 26),
           (57, 24), (59, 23), (59, 21), (56, 18), (53, 16), (49, 14),
           (45, 12), (43, 12), (42, 15), (40, 19), (37, 24), (35, 28),
           (34, 31), (36, 34), (34, 36), (30, 36), (27, 37), (24, 36),
           (21, 37), (19, 40), (16, 38), (14, 41), (13, 42), (11, 44),
           (8, 44), (6, 43), (3, 43), (2, 41), (0, 39), (-1, 37), (-4, 36),
           (-6, 36)]
BRITAIN = [(-5, 50), (-3, 51), (-2, 53), (-3, 55), (-5, 57), (-7, 58),
           (-5, 58), (-3, 57), (-2, 55), (-1, 52), (-3, 50)]
JAPAN = [(130, 31), (132, 33), (134, 34), (136, 35), (138, 35), (140, 36),
         (140, 38), (141, 40), (141, 42), (142, 44), (143, 45), (144, 43),
         (142, 41), (140, 38), (139, 36), (137, 34), (134, 33), (132, 32)]
SUMATRA = [(95, 5), (98, 3), (101, 0), (104, -3), (106, -5), (105, -6),
           (101, -2), (97, 2), (94, 4)]
BORNEO = [(109, 1), (110, 3), (113, 4), (116, 6), (118, 3), (117, 0),
          (116, -3), (112, -3), (110, -1)]
NEW_GUINEA = [(131, 0), (134, -2), (137, -2), (140, -3), (143, -4),
              (146, -6), (149, -8), (150, -10), (146, -9), (142, -7),
              (138, -5), (134, -3), (131, -1)]
AUSTRALIA = [(114, -22), (113, -26), (114, -31), (115, -34), (118, -35),
             (123, -34), (128, -32), (132, -32), (134, -33), (136, -35),
             (138, -36), (139, -37), (141, -38), (145, -38), (147, -38),
             (150, -37), (152, -33), (153, -29), (153, -25), (151, -22),
             (149, -19), (146, -18), (144, -15), (142, -11), (142, -14),
             (141, -16), (140, -18), (137, -16), (136, -14), (136, -12),
             (133, -11), (131, -12), (129, -14), (126, -14), (123, -16),
             (121, -18), (118, -20), (115, -21)]
TASMANIA = [(145, -41), (147, -41), (148, -42), (148, -44), (146, -44),
            (145, -42)]

for shape in (NORTH_AMERICA, SOUTH_AMERICA, AFRICA, EURASIA, BRITAIN, JAPAN,
              SUMATRA, BORNEO, NEW_GUINEA, AUSTRALIA, TASMANIA):
    landmass(shape)

DOTS = {1: (73.1, 33.7), 2: (-77.0, 38.9), 3: (128.2, 26.3),
        4: (149.1, -35.3), 5: (30.1, -1.9), 6: (-0.1, 51.5),
        7: (151.2, -33.9), 8: (148.0, -40.0), 9: (77.2, 28.6),
        10: (139.7, 35.7), 11: (51.5, 25.5), 12: (6.1, 46.2),
        13: (51.6, 25.3)}
# On this small map several cities project onto nearly the same pixel:
# Islamabad/New Delhi, Canberra/Sydney/Flinders Island, Tokyo/Okinawa and
# Lusail/Doha would otherwise print as one merged blob. Each nudge moves a
# dot far enough that every numbered circle reads on its own.
DOT_NUDGE = {1: (-10, -9),  # Islamabad, away from New Delhi
             4: (-13, 7),   # Canberra, away from Sydney
             6: (-8, -8),   # London and Geneva would otherwise merge
             7: (11, -8),   # Sydney, away from Canberra
             8: (12, 10),   # Flinders Island, away from Canberra
             9: (10, 9),    # New Delhi, away from Islamabad
             10: (9, -7),   # Tokyo, away from Okinawa
             11: (-11, -9),  # Lusail, away from Doha
             12: (7, 6),    # Geneva, away from London
             13: (12, 9)}   # Doha, away from Lusail

for num, (lon, lat) in DOTS.items():
    cx, cy = proj(lon, lat)
    dx, dy = DOT_NUDGE.get(num, (0, 0))
    cx += dx
    cy += dy
    dr.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED, outline=(255, 255, 255), width=1)
    label = str(num)
    lf = font(SANS_B, 9)
    dr.text((cx - tw(label, lf) / 2, cy - 5), label, font=lf, fill=(255, 255, 255))

para(MAP_X, MAP_Y + MAP_H + 10,
     "1 Islamabad · 2 Washington · 3 Okinawa · 4 Canberra · 5 Kigali · "
     "6 London · 7 Sydney · 8 Flinders Island · 9 New Delhi · 10 Tokyo · "
     "11 Lusail · 12 Geneva · 13 Doha",
     font(SANS, 11), BODY, MAP_W, 14)

# -------------------------------------------------------------- date check
CHK_Y = 762
dr.text((MAP_X, CHK_Y), "DATE CHECK — TRUE, BUT NOT TODAY",
        font=font(SANS_B, 13), fill=RED)
dr.text((MAP_X, CHK_Y + 18), "Big stories still circulating, with their real dates:",
        font=font(SANS, 10), fill=SOFT)

CHECKS = [
    ("EU summit ends, no deal on budget or Ukraine loan", "THU 26 NOV"),
    ("Sinner out of Australian Open after knee surgery", "THU 26 NOV"),
    ("US proposes tariffs on 14 partners incl. China, EU", "WED 25 NOV"),
    ("N. Korea halts missile shipments to Russia — Kyiv", "THU 26 NOV"),
    ("Russian strike hits two grain ships near Odesa", "THU 26 NOV"),
    ("Peach leak: 9.44M records via a contractor", "THU 26 NOV"),
    ("Sri Lanka A beat India A in Rising Stars semi", "THU 26 NOV"),
    ("Ramaphosa court reprieve in 'sofa cash' case", "WED 25 NOV"),
]

cy = CHK_Y + 38
for text, when in CHECKS:
    dr.text((MAP_X, cy), text, font=font(SANS, 11), fill=BODY)
    wf = font(SANS_B, 10)
    dr.text((RIGHT - tw(when, wf), cy + 1), when, font=wf, fill=RED)
    cy += 13

# ----------------------------------------------------------------- footer
centred(918, "ALSO TODAY — F1 qualifying Saturday · Rising Stars final Sunday · "
             "Mecca talks continue Saturday · Cyber Monday 30 Nov",
        font(SANS, 12), BODY)
rule(946)
centred(956, "Every front-page story names its source; older stories are never "
             "dressed as today's — they sit in DATE CHECK with their real dates.",
        font(SANS, 11), BODY)
centred(978, "THE WORLD IN ONE DAY · A drawn front page — no photographs · Set in DejaVu",
        font(SANS, 10), SOFT)

img.save("entry.png")
print("entry.png written")
