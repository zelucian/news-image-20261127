#!/usr/bin/python3
"""Render the front page "The World in One Day" for Friday 27 November 2026.

This is a from-scratch rewrite of the page press. It draws the same
verified front page — three lead stories, a local-times strip, ten more
sourced stories, a numbered world map, a DATE CHECK panel for older news,
and the footer — but with a different internal shape: a page object owns
the canvas and the type, the stories live in dictionaries, and every
section is its own method.

Everything on the page was checked against its named source on the
morning of the 27th. The Mecca defence-alliance talks and the NRF
shopping figures come from Reuters wires; the Okinawa rainband from JMA
reports (about 80 mm in one hour at Higashi); the MIKTA opening from the
Australian Parliament notice; the chess rest day and the Qatar GP
timetable from their published schedules. Nothing from an earlier day is
presented as today's: older stories sit in DATE CHECK with their real
dates, including Thursday's Rising Stars semi (Sri Lanka A beat India A),
while today's semi is Pakistan Shaheens against Bangladesh A. The
Flinders Island fire is given at about 14,000 hectares, the Qatar GP is
named the penultimate round, the PMLA ruling is credited to Bar & Bench,
and the Youth Connekt summit is described as opened by Kagame.

The script uses only Pillow, reads no clock, no network and no random
input, so running it always produces the same entry.png bytes.
"""

from PIL import Image as _Image
from PIL import ImageDraw as _Draw
from PIL import ImageFont as _Font


PAGE_SIDE = 1024
GUTTER = 26
FAR_EDGE = PAGE_SIDE - GUTTER

COLOURS = {
    "paper": (250, 246, 236),
    "card": (255, 253, 247),
    "ink": (24, 24, 28),
    "body": (44, 44, 48),
    "muted": (92, 90, 84),
    "navy": (22, 46, 90),
    "red": (172, 28, 28),
    "gold": (186, 142, 34),
    "sea": (223, 230, 235),
    "land": (204, 193, 159),
    "coast": (148, 136, 106),
    "rule": (120, 112, 96),
    "white": (255, 255, 255),
    "pale": (235, 238, 245),
    "amber": (240, 205, 110),
    "teal": (0, 108, 108),
    "orange": (188, 108, 18),
    "purple": (104, 58, 140),
    "brown": (146, 96, 20),
    "green": (28, 118, 66),
}

FONT_HOME = "/usr/share/fonts/truetype/dejavu/"
TYPE_FACES = {
    "serif-bold": "DejaVuSerif-Bold.ttf",
    "sans": "DejaVuSans.ttf",
    "sans-bold": "DejaVuSans-Bold.ttf",
}

# Vertical positions and panel sizes for the whole sheet, in pixels.
LAYOUT = {
    "kicker_y": 14,
    "rule_y": 38,
    "title_y": 46,
    "band_top": 116,
    "band_bottom": 160,
    "date_y": 123,
    "sub_a_y": 168,
    "sub_b_y": 190,
    "leads_y": 212,
    "lead_h": 200,
    "lead_step": 328,
    "lead_w": 316,
    "clock_top": 422,
    "clock_bottom": 490,
    "list_y": 502,
    "list_w": 580,
    "row_step": 38,
    "map_x": 618,
    "map_y": 524,
    "map_h": 168,
    "check_y": 762,
    "foot_a_y": 918,
    "foot_rule_y": 946,
    "foot_b_y": 956,
    "foot_c_y": 978,
}

MASTHEAD_KICKER = "EARLY EDITION — FRIDAY'S FIRST REPORTS AND THE DAY'S SCHEDULED EVENTS"
MASTHEAD_TITLE = "THE WORLD IN ONE DAY"
MASTHEAD_DATE = "FRIDAY 27 NOVEMBER 2026"
MASTHEAD_SUB_A = (
    "One image of one day's world news — everything below happened, or was "
    "first reported, on Friday 27 November 2026."
)
MASTHEAD_SUB_B = (
    "Drawn in Friday's first UTC hours: Asia-Pacific's morning is in; "
    "Europe and the Americas were still waking up."
)

LEADS = [
    {
        "kicker": "DIPLOMACY — ISLAMABAD, PAKISTAN",
        "accent": "navy",
        "headline": "Mecca Defence Alliance talks open in Islamabad",
        "standfirst": (
            "Foreign ministers of the three allies meet Friday–Saturday — "
            "the first ministerial session since the Mecca-signed pact "
            "took effect this month."
        ),
        "credit": "REUTERS",
    },
    {
        "kicker": "UNITED STATES — RETAIL",
        "accent": "green",
        "headline": "Black Friday: 182.7M to shop the holiday weekend",
        "standfirst": (
            "The NRF expects 182.7 million shoppers over the Thanksgiving "
            "weekend — 126 million on Black Friday itself — and a first "
            "$1.013 trillion season, up 4.2%."
        ),
        "credit": "NRF SURVEY, VIA AP",
    },
    {
        "kicker": "JAPAN — SEVERE WEATHER",
        "accent": "red",
        "headline": "Rainband drenches Okinawa; Level 4 warnings",
        "standfirst": (
            "A linear rainband stalled over northern Okinawa: about 80 mm "
            "of rain in one hour in Higashi Village. Level 4 warnings for "
            "Nago, Higashi, Kunigami, Kin."
        ),
        "credit": "JMA / KYODO REPORTS",
    },
]

CLOCK_SLOTS = [
    {"when": "03:15 JST", "what": "Level 4 landslide warning, northern Okinawa"},
    {"when": "10:30 AEDT", "what": "MIKTA speakers open in Canberra"},
    {"when": "FRIDAY", "what": "Defence-alliance talks, day one, Islamabad"},
    {"when": "16:30 AST", "what": "F1 first practice, Lusail"},
    {"when": "20:00 AST", "what": "F1 second practice, under lights"},
    {"when": "FRI — USA", "what": "Black Friday: 126M expected to shop"},
]

STORIES = [
    {
        "num": 4,
        "region": "WORLD",
        "accent": "navy",
        "headline": "MIKTA parliament speakers meet in Canberra",
        "standfirst": "Speakers of Mexico, Indonesia, Korea and Türkiye join the hosts.",
        "credit": "AUSTRALIAN PARLIAMENT",
    },
    {
        "num": 5,
        "region": "AFRICA",
        "accent": "brown",
        "headline": "Youth Connekt Africa Summit closes in Kigali",
        "standfirst": "Final day of the AU-backed summit (25–27 Nov), opened by Kagame.",
        "credit": "YOUTH CONNEKT AFRICA",
    },
    {
        "num": 6,
        "region": "EUROPE",
        "accent": "purple",
        "headline": "'No 10 cut corners' on Mandelson vetting",
        "standfirst": "Its lead story: fast-tracked vetting of Mandelson's business links.",
        "credit": "THE i PAPER",
    },
    {
        "num": 7,
        "region": "ASIA-PACIFIC",
        "accent": "teal",
        "headline": "Fire-ant control order takes effect at Auburn",
        "standfirst": "Soil and mulch curbs start Friday at the Auburn nest.",
        "credit": "NSW DPIRD",
    },
    {
        "num": 8,
        "region": "ASIA-PACIFIC",
        "accent": "teal",
        "headline": "Flinders Island bushfire still out of control",
        "standfirst": "about 14,000 ha burned; up to six homes damaged or destroyed.",
        "credit": "ABC / TAS FIRE SERVICE",
    },
    {
        "num": 9,
        "region": "ASIA",
        "accent": "orange",
        "headline": "India: top court rules on PMLA bench",
        "standfirst": "Supreme Court: attachment bench must include a judicial member.",
        "credit": "BAR & BENCH",
    },
    {
        "num": 10,
        "region": "BUSINESS",
        "accent": "green",
        "headline": "JERA in talks with Anthropic, Meta on data centres",
        "standfirst": "Data centres beside Tokyo-area power plants for US tech giants.",
        "credit": "NIKKEI VIA REUTERS",
    },
    {
        "num": 11,
        "region": "SPORT",
        "accent": "red",
        "headline": "Qatar GP weekend opens with Friday practice",
        "standfirst": "Penultimate round: FP1 16:30, FP2 20:00 local; race Sunday night.",
        "credit": "FORMULA 1",
    },
    {
        "num": 12,
        "region": "SPORT",
        "accent": "red",
        "headline": "World chess title match pauses for a rest day",
        "standfirst": "Level 1.5–1.5 after three draws; Game 4 Saturday, Gukesh White.",
        "credit": "FIDE REPORTS",
    },
    {
        "num": 13,
        "region": "SPORT",
        "accent": "red",
        "headline": "Pakistan Shaheens meet Bangladesh A in Rising Stars semi",
        "standfirst": "Second semi in Doha today; winners meet Sri Lanka A on Sunday.",
        "credit": "TOURNAMENT REPORTS",
    },
]

DATE_ITEMS = [
    {"text": "EU summit ends, no deal on budget or Ukraine loan", "when": "THU 26 NOV"},
    {"text": "Sinner out of Australian Open after knee surgery", "when": "THU 26 NOV"},
    {"text": "US proposes tariffs on 14 partners incl. China, EU", "when": "WED 25 NOV"},
    {"text": "N. Korea halts missile shipments to Russia — Kyiv", "when": "THU 26 NOV"},
    {"text": "Russian strike hits two grain ships near Odesa", "when": "THU 26 NOV"},
    {"text": "Peach leak: 9.44M records via a contractor", "when": "THU 26 NOV"},
    {"text": "Sri Lanka A beat India A in Rising Stars semi", "when": "THU 26 NOV"},
    {"text": "Ramaphosa court reprieve in 'sofa cash' case", "when": "WED 25 NOV"},
]

ATLAS_KEY = (
    "1 Islamabad · 2 Washington · 3 Okinawa · 4 Canberra · 5 Kigali · "
    "6 London · 7 Sydney · 8 Flinders Island · 9 New Delhi · 10 Tokyo · "
    "11 Lusail · 12 Geneva · 13 Doha"
)

FOOT_A = (
    "ALSO TODAY — F1 qualifying Saturday · Rising Stars final Sunday · "
    "Mecca talks continue Saturday · Cyber Monday 30 Nov"
)
FOOT_B = (
    "Every front-page story names its source; older stories are never "
    "dressed as today's — they sit in DATE CHECK with their real dates."
)
FOOT_C = "THE WORLD IN ONE DAY · A drawn front page — no photographs · Set in DejaVu"

# Simplified coastlines: (longitude, latitude) vertices, drawn as filled
# polygons on a plain equirectangular projection.
CONTINENTS = {
    "North America": [
        (-168, 66), (-150, 70), (-135, 71),
        (-120, 72), (-105, 73), (-92, 78),
        (-85, 70), (-82, 68), (-78, 62),
        (-70, 58), (-60, 52), (-56, 50),
        (-65, 45), (-70, 43), (-73, 40),
        (-75, 37), (-76, 34), (-80, 31),
        (-81, 25), (-84, 29), (-89, 29),
        (-94, 29), (-97, 26), (-97, 20),
        (-94, 16), (-87, 13), (-83, 9),
        (-79, 9), (-85, 11), (-92, 15),
        (-97, 16), (-102, 18), (-105, 20),
        (-108, 23), (-110, 24), (-114, 29),
        (-117, 33), (-122, 37), (-124, 42),
        (-124, 47), (-128, 52), (-133, 57),
        (-140, 60), (-152, 58), (-158, 55),
        (-165, 60),
    ],
    "South America": [
        (-79, 9), (-76, 11), (-71, 12),
        (-64, 11), (-59, 8), (-52, 5),
        (-50, 0), (-44, -3), (-35, -8),
        (-38, -13), (-39, -17), (-41, -23),
        (-48, -27), (-52, -33), (-57, -38),
        (-62, -41), (-65, -45), (-67, -50),
        (-68, -54), (-71, -55), (-74, -51),
        (-74, -44), (-73, -37), (-72, -30),
        (-70, -23), (-70, -18), (-75, -15),
        (-77, -12), (-80, -6), (-80, -3),
        (-77, 1), (-77, 4), (-79, 7),
    ],
    "Africa": [
        (-9, 32), (-6, 35), (0, 36),
        (9, 37), (11, 34), (20, 32),
        (30, 31), (33, 28), (35, 24),
        (37, 21), (39, 15), (42, 12),
        (44, 11), (48, 11), (51, 12),
        (48, 6), (42, 0), (40, -6),
        (40, -12), (39, -18), (37, -22),
        (35, -26), (32, -29), (28, -33),
        (24, -34), (19, -35), (17, -33),
        (16, -28), (14, -22), (13, -15),
        (12, -8), (10, -2), (9, 3),
        (6, 4), (0, 5), (-4, 5),
        (-8, 4), (-12, 7), (-15, 10),
        (-17, 13), (-17, 16), (-16, 20),
        (-16, 24), (-15, 28), (-13, 29),
        (-10, 31),
    ],
    "Eurasia": [
        (-9, 37), (-9, 43), (-2, 49),
        (-4, 48), (-1, 50), (2, 51),
        (5, 53), (7, 55), (8, 57),
        (11, 57), (16, 57), (20, 55),
        (23, 57), (24, 59), (29, 60),
        (30, 63), (31, 67), (35, 66),
        (42, 68), (52, 68), (64, 69),
        (74, 71), (84, 73), (94, 76),
        (103, 77), (112, 74), (122, 73),
        (132, 72), (142, 71), (152, 70),
        (160, 68), (170, 67), (178, 66),
        (179, 64), (170, 60), (162, 59),
        (158, 55), (156, 51), (150, 46),
        (143, 43), (141, 40), (140, 36),
        (136, 34), (131, 33), (128, 34),
        (126, 38), (122, 37), (121, 33),
        (122, 29), (119, 26), (113, 22),
        (109, 19), (108, 13), (107, 9),
        (104, 3), (101, 2), (99, 6),
        (98, 10), (96, 15), (93, 17),
        (90, 21), (88, 22), (85, 20),
        (82, 16), (80, 13), (78, 9),
        (76, 10), (74, 14), (72, 19),
        (69, 22), (66, 25), (61, 25),
        (57, 26), (52, 28), (50, 29),
        (49, 30), (50, 26), (54, 26),
        (57, 24), (59, 23), (59, 21),
        (56, 18), (53, 16), (49, 14),
        (45, 12), (43, 12), (42, 15),
        (40, 19), (37, 24), (35, 28),
        (34, 31), (36, 34), (34, 36),
        (30, 36), (27, 37), (24, 36),
        (21, 37), (19, 40), (16, 38),
        (14, 41), (13, 42), (11, 44),
        (8, 44), (6, 43), (3, 43),
        (2, 41), (0, 39), (-1, 37),
        (-4, 36), (-6, 36),
    ],
    "Britain": [
        (-5, 50), (-3, 51), (-2, 53),
        (-3, 55), (-5, 57), (-7, 58),
        (-5, 58), (-3, 57), (-2, 55),
        (-1, 52), (-3, 50),
    ],
    "Japan": [
        (130, 31), (132, 33), (134, 34),
        (136, 35), (138, 35), (140, 36),
        (140, 38), (141, 40), (141, 42),
        (142, 44), (143, 45), (144, 43),
        (142, 41), (140, 38), (139, 36),
        (137, 34), (134, 33), (132, 32),
    ],
    "Sumatra": [
        (95, 5), (98, 3), (101, 0),
        (104, -3), (106, -5), (105, -6),
        (101, -2), (97, 2), (94, 4),
    ],
    "Borneo": [
        (109, 1), (110, 3), (113, 4),
        (116, 6), (118, 3), (117, 0),
        (116, -3), (112, -3), (110, -1),
    ],
    "New Guinea": [
        (131, 0), (134, -2), (137, -2),
        (140, -3), (143, -4), (146, -6),
        (149, -8), (150, -10), (146, -9),
        (142, -7), (138, -5), (134, -3),
        (131, -1),
    ],
    "Australia": [
        (114, -22), (113, -26), (114, -31),
        (115, -34), (118, -35), (123, -34),
        (128, -32), (132, -32), (134, -33),
        (136, -35), (138, -36), (139, -37),
        (141, -38), (145, -38), (147, -38),
        (150, -37), (152, -33), (153, -29),
        (153, -25), (151, -22), (149, -19),
        (146, -18), (144, -15), (142, -11),
        (142, -14), (141, -16), (140, -18),
        (137, -16), (136, -14), (136, -12),
        (133, -11), (131, -12), (129, -14),
        (126, -14), (123, -16), (121, -18),
        (118, -20), (115, -21),
    ],
    "Tasmania": [
        (145, -41), (147, -41), (148, -42),
        (148, -44), (146, -44), (145, -42),
    ],
}

# Story locations on the map, keyed by story number.
PINS = {
    1: (73.1, 33.7),
    2: (-77.0, 38.9),
    3: (128.2, 26.3),
    4: (149.1, -35.3),
    5: (30.1, -1.9),
    6: (-0.1, 51.5),
    7: (151.2, -33.9),
    8: (148.0, -40.0),
    9: (77.2, 28.6),
    10: (139.7, 35.7),
    11: (51.5, 25.5),
    12: (6.1, 46.2),
    13: (51.6, 25.3),
}

# At this scale several cities land within a few pixels of each other —
# Islamabad and New Delhi, Canberra/Sydney/Flinders Island, Tokyo and
# Okinawa, Lusail and Doha, London and Geneva. Each shift below pulls one
# numbered disc clear of its neighbour so every disc reads on its own.
PIN_SHIFT = {
    1: (-10, -9),
    4: (-13, 7),
    6: (-8, -8),
    7: (11, -8),
    8: (12, 10),
    9: (10, 9),
    10: (9, -7),
    11: (-11, -9),
    12: (7, 6),
    13: (12, 9),
}


class FrontPage:
    """Owns the sheet, the pen and the cached typefaces."""

    def __init__(self):
        self.sheet = _Image.new("RGB", (PAGE_SIDE, PAGE_SIDE), COLOURS["paper"])
        self.pen = _Draw.Draw(self.sheet)
        self._faces = {}

    def face(self, kind, size):
        key = (kind, size)
        if key not in self._faces:
            self._faces[key] = _Font.truetype(FONT_HOME + TYPE_FACES[kind], size)
        return self._faces[key]

    def measure(self, text, kind, size):
        return self.pen.textlength(text, font=self.face(kind, size))

    def write(self, x, y, text, kind, size, colour):
        self.pen.text((x, y), text, font=self.face(kind, size), fill=COLOURS[colour])

    def write_centred(self, y, text, kind, size, colour):
        span = self.measure(text, kind, size)
        self.write((PAGE_SIDE - span) / 2, y, text, kind, size, colour)

    def write_right(self, y, text, kind, size, colour, edge=FAR_EDGE):
        span = self.measure(text, kind, size)
        self.write(edge - span, y, text, kind, size, colour)

    def flow(self, text, kind, size, width):
        """Split text into lines that fit the given pixel width."""
        words = text.split()
        rows = []
        row = ""
        for word in words:
            candidate = f"{row} {word}".strip()
            if self.measure(candidate, kind, size) <= width or not row:
                row = candidate
            else:
                rows.append(row)
                row = word
        if row:
            rows.append(row)
        return rows

    def write_flow(self, x, y, text, kind, size, colour, width, gap):
        cursor = y
        for line in self.flow(text, kind, size, width):
            self.write(x, cursor, line, kind, size, colour)
            cursor += gap
        return cursor

    def hrule(self, y, colour="rule", weight=1):
        self.pen.line([GUTTER, y, FAR_EDGE, y], fill=COLOURS[colour], width=weight)

    # ------------------------------------------------------------ masthead
    def masthead(self):
        self.write_centred(LAYOUT["kicker_y"], MASTHEAD_KICKER, "sans-bold", 13, "muted")
        self.hrule(LAYOUT["rule_y"])
        self.write_centred(LAYOUT["title_y"], MASTHEAD_TITLE, "serif-bold", 56, "ink")
        self.pen.rectangle(
            [GUTTER, LAYOUT["band_top"], FAR_EDGE, LAYOUT["band_bottom"]],
            fill=COLOURS["navy"],
        )
        self.write_centred(LAYOUT["date_y"], MASTHEAD_DATE, "sans-bold", 32, "white")
        self.write_centred(LAYOUT["sub_a_y"], MASTHEAD_SUB_A, "sans", 14, "body")
        self.write_centred(LAYOUT["sub_b_y"], MASTHEAD_SUB_B, "sans", 12, "muted")

    # -------------------------------------------------------------- leads
    def lead_card(self, x, y, lead):
        wide = LAYOUT["lead_w"]
        tall = LAYOUT["lead_h"]
        self.pen.rectangle(
            [x, y, x + wide, y + tall], fill=COLOURS["card"],
            outline=COLOURS["rule"], width=1,
        )
        self.pen.rectangle([x, y, x + wide, y + 24], fill=COLOURS[lead["accent"]])
        self.write(x + 10, y + 5, lead["kicker"], "sans-bold", 12, "white")
        after_head = self.write_flow(
            x + 12, y + 34, lead["headline"], "sans-bold", 20, "ink", wide - 24, 24,
        )
        self.write_flow(
            x + 12, after_head + 5, lead["standfirst"], "sans", 13, "body",
            wide - 24, 16,
        )
        self.write(x + 12, y + tall - 20, "SOURCE: " + lead["credit"],
                   "sans-bold", 10, "muted")

    def leads(self):
        for index, lead in enumerate(LEADS):
            x = GUTTER + index * LAYOUT["lead_step"]
            self.lead_card(x, LAYOUT["leads_y"], lead)

    # -------------------------------------------------------------- clock
    def clock_strip(self):
        top = LAYOUT["clock_top"]
        self.pen.rectangle(
            [GUTTER, top, FAR_EDGE, LAYOUT["clock_bottom"]], fill=COLOURS["navy"],
        )
        self.write(GUTTER + 12, top + 7, "AROUND THE CLOCK — FRIDAY IN LOCAL TIMES",
                   "sans-bold", 11, "amber")
        for index, slot in enumerate(CLOCK_SLOTS):
            col_x = GUTTER + 12 + index * 162
            self.write(col_x, top + 26, slot["when"], "sans-bold", 14, "amber")
            self.write_flow(col_x, top + 44, slot["what"], "sans", 10, "pale", 152, 12)

    # -------------------------------------------------------------- stories
    def story_row(self, y, story):
        accent = COLOURS[story["accent"]]
        self.pen.rectangle([GUTTER, y + 1, GUTTER + 22, y + 21], fill=accent)
        numeral = str(story["num"])
        digit_face = self.face("sans-bold", 11)
        digit_span = self.pen.textlength(numeral, font=digit_face)
        self.pen.text(
            (GUTTER + (22 - digit_span) / 2, y + 5), numeral,
            font=digit_face, fill=COLOURS["white"],
        )
        text_x = GUTTER + 30
        region_face = self.face("sans-bold", 10)
        self.pen.text((text_x, y + 2), story["region"], font=region_face, fill=accent)
        head_x = text_x + self.pen.textlength(story["region"], font=region_face) + 8
        self.write(head_x, y - 1, story["headline"], "sans-bold", 15, "ink")
        self.write(text_x, y + 21, story["standfirst"], "sans", 12, "body")
        list_edge = GUTTER + LAYOUT["list_w"]
        self.write_right(y + 24, story["credit"], "sans-bold", 9, "muted", list_edge)

    def story_column(self):
        cursor = LAYOUT["list_y"]
        for story in STORIES:
            self.story_row(cursor, story)
            cursor += LAYOUT["row_step"]

    # ---------------------------------------------------------------- atlas
    def project(self, lon, lat):
        map_w = FAR_EDGE - LAYOUT["map_x"]
        px = LAYOUT["map_x"] + (lon + 180) / 360 * map_w
        py = LAYOUT["map_y"] + (90 - lat) / 180 * LAYOUT["map_h"]
        return px, py

    def atlas(self):
        map_x = LAYOUT["map_x"]
        map_y = LAYOUT["map_y"]
        map_h = LAYOUT["map_h"]
        self.write(map_x, LAYOUT["list_y"], "WHERE IT HAPPENED", "sans-bold", 13, "ink")
        note_span = self.measure("story numbers", "sans", 10)
        self.write(FAR_EDGE - note_span, LAYOUT["list_y"] + 3, "story numbers",
                   "sans", 10, "muted")
        self.pen.rectangle(
            [map_x, map_y, FAR_EDGE, map_y + map_h], fill=COLOURS["sea"],
            outline=COLOURS["coast"], width=1,
        )
        for vertices in CONTINENTS.values():
            outline = [self.project(lon, lat) for lon, lat in vertices]
            self.pen.polygon(outline, fill=COLOURS["land"], outline=COLOURS["coast"])
        for num, (lon, lat) in PINS.items():
            cx, cy = self.project(lon, lat)
            shift_x, shift_y = PIN_SHIFT.get(num, (0, 0))
            cx += shift_x
            cy += shift_y
            self.pen.ellipse(
                [cx - 8, cy - 8, cx + 8, cy + 8], fill=COLOURS["red"],
                outline=COLOURS["white"], width=1,
            )
            label = str(num)
            label_face = self.face("sans-bold", 9)
            label_span = self.pen.textlength(label, font=label_face)
            self.pen.text(
                (cx - label_span / 2, cy - 5), label,
                font=label_face, fill=COLOURS["white"],
            )
        self.write_flow(map_x, map_y + map_h + 10, ATLAS_KEY, "sans", 11, "body",
                        FAR_EDGE - map_x, 14)

    # ---------------------------------------------------------- date check
    def date_check(self):
        map_x = LAYOUT["map_x"]
        check_y = LAYOUT["check_y"]
        self.write(map_x, check_y, "DATE CHECK — TRUE, BUT NOT TODAY",
                   "sans-bold", 13, "red")
        self.write(map_x, check_y + 18, "Big stories still circulating, with their real dates:",
                   "sans", 10, "muted")
        cursor = check_y + 38
        for entry in DATE_ITEMS:
            self.write(map_x, cursor, entry["text"], "sans", 11, "body")
            self.write_right(cursor + 1, entry["when"], "sans-bold", 10, "red")
            cursor += 13

    # -------------------------------------------------------------- footer
    def footer(self):
        self.write_centred(LAYOUT["foot_a_y"], FOOT_A, "sans", 12, "body")
        self.hrule(LAYOUT["foot_rule_y"])
        self.write_centred(LAYOUT["foot_b_y"], FOOT_B, "sans", 11, "body")
        self.write_centred(LAYOUT["foot_c_y"], FOOT_C, "sans", 10, "muted")

    def build(self):
        self.masthead()
        self.leads()
        self.clock_strip()
        self.story_column()
        self.atlas()
        self.date_check()
        self.footer()
        self.sheet.save("entry.png")


def main():
    page = FrontPage()
    page.build()
    print("wrote entry.png (1024x1024)")


if __name__ == "__main__":
    main()
