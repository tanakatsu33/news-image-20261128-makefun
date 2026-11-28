#!/usr/bin/env python3
"""Front page for Saturday 28 November 2026, drawn with Pillow into entry.png (1024x1024).

All text passes through the Ink layer below. Ink measures with ImageDraw.textlength, wraps by
words, picks the largest font size whose wrapped block fits the box it is given, and will not
draw any string whose ink bounding box would leave that box. When something cannot fit even
at the smallest allowed size it is cut with an ellipsis and a WARNING line is printed, so a
run with no warnings means every word of the content is on the page.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

SIZE = 1024
LEFT, RIGHT = 12, 1012
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")
FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
FACES = {
    "sans": "DejaVuSans.ttf",
    "bold": "DejaVuSans-Bold.ttf",
    "serif": "DejaVuSerif.ttf",
    "serifbold": "DejaVuSerif-Bold.ttf",
}

PAPER = (248, 244, 235)
INK = (20, 20, 22)
SOFT = (80, 78, 74)
RULE = (172, 165, 152)
ACCENT = (172, 22, 30)
GREY = (118, 118, 118)
WHITE = (255, 255, 255)
SEA = (228, 233, 236)
LANDDOT = (128, 138, 130)

# --------------------------------------------------------------------------------------------
# Content: the day's stories exactly as they should read on the page.
# --------------------------------------------------------------------------------------------
MAST_NAME = "THE WORLD IN ONE PICTURE"
MAST_DATE = "SATURDAY 28 NOVEMBER 2026"
MAST_SUB = "35 STORIES · 8 REGIONS · EVERY STORY SOURCED AND BADGED"

LEAD = {
    "kicker": "LEAD · AFGHANISTAN",
    "headline": "BLAST BESIDE AFGHAN SCHOOL KILLS SEVEN STUDENTS",
    "summary": ("An explosion at a depot storing mining explosives beside a middle school in Asadabad, "
                "Kunar province, kills seven students and injures more than 90; officials say negligence "
                "at the depot appears to be the cause and the toll may rise."),
    "source": "AP / Reuters",
    "badge": "CONFIRMED",
}

NUMBERS = [
    "1,246 Ukrainian drones downed overnight, Russia says",
    "162 Russian drones fired at Ukraine, 141 downed",
    "7 students killed, 90+ hurt in Kunar blast",
    "462 drones approach the Moscow region",
    "€556bn German budget for 2027 passed",
    "$13bn US Black Friday online sales forecast",
    "360,000 US homes still without power after storms",
    "123 followers in Kenya cult manslaughter verdict",
]

FEATURED = [
    (1, "UKRAINE WAR", "Record drone night: 1,246 downed, 10 killed",
     "Russia says it downed 1,246 Ukrainian drones overnight as Ukraine fires 162 back; at least 10 "
     "civilians die across Ukraine and Kyiv proposes a Black Sea ceasefire",
     "AP / Reuters", "CONFIRMED"),
    (2, "GULF", "US disables ship defying Iran blockade",
     "US forces fire on and disable the Palau-flagged Pacific Archer in the Gulf of Oman; Iran's navy "
     "chief says breaking the Hormuz blockade is under way",
     "AP", "REPORTED"),
    (3, "SAUDI ARABIA", "Houthi cruise missile aimed at Riyadh downed",
     "Saudi air defences destroy a Houthi cruise missile over the capital — the third weapon type fired "
     "at the kingdom in 72 hours",
     "Saudi-led coalition", "REPORTED"),
    (4, "GAZA", "Israel acknowledges strike that killed two MSF staff",
     "The Israeli army acknowledges the strike outside a Gaza City clinic that killed two Médecins Sans "
     "Frontières staff, the charity's 17th staff deaths in Gaza",
     "MSF / AP", "CONFIRMED"),
    (5, "TAIWAN", "Taiwan votes as China sends 33 warplanes",
     "Voters choose mayors and county chiefs across 22 cities and counties and vote on reversing the "
     "nuclear-free policy, as China flies 33 warplanes and 8 warships around the island",
     "The Hindu / Reuters", "CONFIRMED"),
    (6, "AUSTRALIA", "Liberals rout Labor in Victoria landslide",
     "Victoria's conservatives win a landslide state election, ending 12 years of Labor rule; Premier "
     "Ben Carroll concedes to Liberal leader Jess Wilson",
     "One Turn News", "CONFIRMED"),
    (7, "GERMANY", "Bundestag passes record €556bn budget",
     "Germany's parliament passes the 2027 budget 317 votes to 260, with €210.4bn in new borrowing — "
     "the second-highest since the Second World War",
     "dpa", "CONFIRMED"),
    (8, "KENYA", "Cult leader guilty over 123 starvation deaths",
     "A Mombasa court finds doomsday preacher Paul Mackenzie guilty of the manslaughter of 123 followers "
     "he told to fast to death in Shakahola forest",
     "Court reporting", "CONFIRMED"),
]

TIMELINE = [
    ("Overnight", "Record drone exchange over Ukraine and Russia"),
    ("Morning", "Blast beside Kunar school kills seven students"),
    ("Midday", "US disables blockade-running ship in Gulf of Oman"),
    ("Afternoon", "Victoria counts a Liberal landslide"),
    ("Evening", "Germany passes record €556bn budget"),
]

DATE_CHECK = (
    "Every story here happened or was first reported on Saturday 28 Nov 2026 in some time zone. "
    "Left out as earlier days' news: the sinking of the Russian warship bound for Libya (reported "
    "earlier in the week — today its flotilla's turn home is the follow-up), the MSF clinic strike "
    "itself (late Friday 27 Nov — today's story is Israel's acknowledgement), and the Thanksgiving "
    "storm's peak (26–27 Nov — today's story is the cleanup, with 360,000 still in the dark)."
)

MORE = [
    (9, "SPAIN", "Spain votes Sunday in snap election; conservatives lead final polls"),
    (10, "PERU", "Air force helicopter crash in VRAEM valley kills eight; pilot survives"),
    (11, "UGANDA", "Africa's first mRNA Ebola vaccine trial begins, against Bundibugyo strain"),
    (12, "US", "Trump calls official GDP figures 'fake', demands Commerce probe"),
    (13, "US", "Trump dismisses China spy fears around Nvidia chief Jensen Huang"),
    (14, "TECH", "OpenAI says Apple pressured suppliers to shun its devices"),
    (15, "US", "Hackers breach US Air Force flagship Cloud One platform"),
    (16, "CRYPTO", "North Korean launderers move Binance haul via obscure services"),
    (17, "KOREA", "Seoul watches for signs of a China visit by North Korea's Kim"),
    (18, "LIBYA", "Russian flotilla bound for Libya turns home after warship sinking"),
    (19, "MEXICO", "Mexico and US fight cartels jointly as Trump pressure looms"),
    (20, "UKRAINE", "Zelenskyy urges US to press Putin, questions 'friend' remark"),
    (21, "CRIMEA", "Ukrainian drones strike an arch of the Crimean Bridge"),
    (22, "US", "Storm cleanup: floods ease, 360,000 still without power"),
    (23, "US", "Black Friday online sales set to cross $13bn, Adobe says"),
    (24, "US", "Two American Airlines jets clip wings at Reagan National"),
    (25, "BUSINESS", "L'Oréal to buy bulk Armani stake as heirs weigh small slice"),
    (26, "US", "Goods trade deficit widened sharply in October"),
    (27, "INDIA", "Opposition bloc unites against delimitation bill in Parliament"),
    (28, "INDIA", "Rahul Gandhi: 850-seat Lok Sabha plan is 'BJP escape plan'"),
    (29, "INDIA", "27 Bangladeshi nationals deported from Gurugram, police say"),
    (30, "GAZA", "Son of Hamas chief survives Israeli strike, group says"),
    (31, "CRICKET", "India crumble to 116 for 6 as Jamieson, Duffy run riot vs NZ"),
    (32, "UKRAINE", "Missile strike hits Kharkiv's Osnovianskyi district"),
    (33, "RUSSIA", "Novoshakhtinsk refinery fire reported after drone attack"),
    (34, "INDIA", "Karthigai lamp lit at 'deepathoon' under retired judges' watch"),
]

FOOTER_SOURCES = "Sources: Reuters · AP · AFP · The Hindu · dpa · MSF · Official statements"
FOOTER_BADGES = [
    ("CONFIRMED", "several sources"),
    ("OFFICIAL", "primary source"),
    ("REPORTED", "single source, as attributed."),
]

# Map pins: label -> (latitude, longitude). "L" is the lead story.
PINS = [
    ("L", 34.87, 71.15),   # Asadabad, Kunar
    ("1", 50.45, 30.52),   # Kyiv
    ("2", 24.60, 58.60),   # Gulf of Oman
    ("3", 24.71, 46.68),   # Riyadh
    ("4", 31.50, 34.47),   # Gaza City
    ("5", 25.03, 121.56),  # Taipei
    ("6", -37.81, 144.96), # Melbourne, Victoria
    ("7", 52.52, 13.40),   # Berlin
    ("8", -4.04, 39.67),   # Mombasa
    ("9", 40.42, -3.70),   # Madrid
    ("10", -12.40, -74.00),# VRAEM valley, Peru
    ("11", 0.35, 32.58),   # Kampala
    ("12", 38.90, -77.04), # Washington
    ("17", 37.57, 126.98), # Seoul
    ("18", 32.89, 13.19),  # Tripoli
    ("19", 19.43, -99.13), # Mexico City
    ("27", 28.61, 77.21),  # New Delhi
]

# Rough continent outlines as (longitude, latitude) rings, used only to decide where land dots go.
LAND = [
    [(-168, 66), (-162, 71), (-140, 70), (-120, 71), (-95, 72), (-82, 70), (-75, 62), (-62, 58),
     (-56, 52), (-66, 45), (-71, 41), (-76, 37), (-81, 31), (-80, 26), (-82, 27), (-84, 30),
     (-90, 29.5), (-97, 27), (-97, 21), (-91, 19), (-87, 21), (-88, 16), (-84, 11), (-79, 9),
     (-77, 8), (-80, 7), (-86, 11), (-92, 14), (-105, 20), (-110, 24), (-112, 30), (-117, 33),
     (-124, 40), (-124, 48), (-133, 56), (-150, 60), (-165, 60)],
    [(-55, 60), (-44, 60), (-20, 70), (-18, 80), (-40, 83), (-65, 80), (-72, 77), (-56, 72)],
    [(-77, 8), (-72, 12), (-62, 10), (-50, 1), (-35, -6), (-39, -14), (-48, -26), (-58, -35),
     (-65, -42), (-68, -52), (-74, -52), (-73, -40), (-71, -30), (-70, -18), (-76, -14), (-81, -5),
     (-80, 0), (-78, 7)],
    [(-10, 36), (-9, 43), (-2, 43.5), (-4.5, 48), (2, 51), (8, 54), (8, 57), (11, 59), (5, 59),
     (5, 62), (15, 69), (25, 71), (40, 68), (60, 70), (80, 73), (100, 77), (115, 74), (140, 72),
     (160, 70), (180, 68), (180, 62), (160, 60), (155, 57), (140, 55), (135, 44), (129, 35),
     (126, 38), (122, 40), (121, 31), (118, 24), (108, 21), (106, 18), (109, 12), (104, 9),
     (100, 13), (100, 7), (104, 1), (98, 8), (97, 17), (92, 22), (87, 21), (80, 15), (77, 8),
     (73, 17), (72, 22), (67, 25), (57, 25), (56, 27), (50, 30), (48, 29), (51, 25), (56, 26),
     (59, 22), (52, 16), (43, 13), (39, 21), (35, 28), (34, 31), (36, 36), (30, 36), (27, 37),
     (26, 40), (23, 40), (23, 36), (21, 38), (19, 42), (13, 45), (16, 41), (18, 40), (15, 38),
     (12, 42), (9, 44), (3, 43), (-1, 37), (-6, 36)],
    [(-17, 21), (-17, 15), (-12, 8), (-8, 4.5), (4, 6), (9, 4), (10, -1), (13, -6), (12, -17),
     (15, -27), (18, -34), (26, -34), (33, -27), (35, -20), (40, -15), (40, -5), (43, 0), (51, 11),
     (43, 12), (38, 18), (33, 28), (32, 31), (20, 32), (19, 30), (10, 34), (10, 37), (0, 36),
     (-6, 36), (-10, 30), (-13, 27)],
    [(44, -25), (47, -25), (50, -15), (49, -12), (44, -17)],
    [(114, -22), (122, -18), (130, -12), (137, -12), (142, -11), (146, -19), (153, -26),
     (151, -34), (146, -39), (140, -38), (135, -34), (131, -31), (124, -34), (115, -34)],
    [(-5, 50), (1, 51), (2, 53), (-2, 56), (-3, 58.5), (-6, 58), (-5, 55), (-3, 54)],
    [(130, 31), (135, 34), (140, 36), (142, 40), (141, 45), (139, 41), (136, 36), (131, 34)],
    [(95, 5), (106, -6), (115, -8), (120, -9), (119, -5), (117, 7), (110, 2), (103, 1)],
    [(172, -35), (178, -38), (174, -41), (167, -46), (171, -44)],
]
MAP_NORTH, MAP_SOUTH = 76.0, -56.0

# Vertical bands of the page (top, bottom).
BAND_MAST = (0, 88)
BAND_LEAD = (91, 179)
BAND_NUMS = (185, 243)
BAND_GRID = (249, 569)
BAND_MID = (575, 723)
BAND_MORE = (729, 993)
BAND_FOOT = (995, 1021)
BEARING = 2  # px of glyph side-bearing overhang tolerated past a box edge (boxes are padded)


# --------------------------------------------------------------------------------------------
# Ink: measured, guarded text.
# --------------------------------------------------------------------------------------------
class Ink:
    def __init__(self, img):
        self.img = img
        self.d = ImageDraw.Draw(img)
        self.fonts = {}
        self.warnings = []
        self.report = []
        self.chars = {}

    def font(self, size, face="sans"):
        key = (face, size)
        if key not in self.fonts:
            self.fonts[key] = ImageFont.truetype(FONT_DIR + FACES[face], size)
        return self.fonts[key]

    def warn(self, msg):
        self.warnings.append(msg)
        print("WARNING: " + msg)

    def note(self, msg):
        self.report.append(msg)

    def width(self, text, f):
        return self.d.textlength(text, font=f)

    # ---- wrapping -------------------------------------------------------------------------
    def split_long_word(self, word, f, maxw):
        parts, cur = [], ""
        for ch in word:
            if cur and self.width(cur + ch, f) > maxw:
                parts.append(cur)
                cur = ch
            else:
                cur += ch
        if cur:
            parts.append(cur)
        return parts

    def wrap(self, text, f, maxw):
        lines, cur = [], ""
        for word in text.split():
            if self.width(word, f) > maxw:
                self.warn(f"word wider than {maxw:.0f}px was split: {word!r}")
                pieces = self.split_long_word(word, f, maxw)
            else:
                pieces = [word]
            for piece in pieces:
                trial = piece if not cur else cur + " " + piece
                if self.width(trial, f) <= maxw:
                    cur = trial
                else:
                    if cur:
                        lines.append(cur)
                    cur = piece
        if cur:
            lines.append(cur)
        return lines

    def ellipsize(self, text, f, maxw):
        if self.width(text, f) <= maxw:
            return text
        words = text.split()
        while words and self.width(" ".join(words) + "…", f) > maxw:
            words.pop()
        if words:
            return " ".join(words).rstrip(",;:—-") + "…"
        cut = text
        while cut and self.width(cut + "…", f) > maxw:
            cut = cut[:-1]
        return cut + "…"

    def fit(self, text, maxw, maxh, sizes, face="sans", leading=1.2, max_lines=None, label=""):
        """Largest size whose wrapped text fits maxw x maxh. Returns (font, lines, line_height)."""
        for size in sizes:
            f = self.font(size, face)
            lines = self.wrap(text, f, maxw)
            lh = round(size * leading)
            if (max_lines is None or len(lines) <= max_lines) and len(lines) * lh <= maxh:
                self.note(f"{label}: {size}px, {len(lines)} line(s)")
                return f, lines, lh
        size = sizes[-1]
        f = self.font(size, face)
        lh = round(size * leading)
        lines = self.wrap(text, f, maxw)
        keep = max(1, int(maxh // lh))
        if max_lines is not None:
            keep = min(keep, max_lines)
        if len(lines) > keep:
            kept = lines[:keep]
            kept[-1] = self.ellipsize(kept[-1] + " " + lines[keep], f, maxw)
            if not kept[-1].endswith("…"):
                kept[-1] = self.ellipsize(kept[-1] + "…", f, maxw)
            self.warn(f"{label}: text cut to {keep} line(s) at {size}px: {text!r}")
            lines = kept
        return f, lines, lh

    def fit_group(self, items, sizes, face="sans", leading=1.2, max_lines=None, label=""):
        """One shared size for a group of texts so sibling boxes read as one system.

        items: list of (text, maxw, maxh). Returns the size and, per item, (font, lines, lh).
        The size is the largest at which every item fits; if none does, the smallest size is
        used and each item that still does not fit is cut (with a warning) by fit().
        """
        for size in sizes:
            f = self.font(size, face)
            lh = round(size * leading)
            laid = [self.wrap(text, f, maxw) for text, maxw, _ in items]
            if all((max_lines is None or len(ls) <= max_lines) and len(ls) * lh <= maxh
                   for ls, (_, _, maxh) in zip(laid, items)):
                self.note(f"{label}: shared {size}px for {len(items)} boxes")
                return size, [(f, ls, lh) for ls in laid]
        size = sizes[-1]
        self.warn(f"{label}: no shared size fits all boxes, using {size}px")
        return size, [self.fit(text, maxw, maxh, [size], face, leading, max_lines, f"{label} {i + 1}")
                      for i, (text, maxw, maxh) in enumerate(items)]

    # ---- guarded drawing ------------------------------------------------------------------
    def put(self, xy, text, f, fill, box, anchor="la", label=""):
        """Draw text only if its ink box stays inside box=(x0, y0, x1, y1)."""
        x0, y0, x1, y1 = box
        bb = self.d.textbbox(xy, text, font=f, anchor=anchor)
        if bb[0] < x0 - BEARING or bb[2] > x1 + BEARING:
            room = (x1 - xy[0]) if anchor[0] == "l" else (x1 - x0)
            short = self.ellipsize(text, f, room)
            self.warn(f"{label or 'text'} too wide for its box, shortened: {text!r} -> {short!r}")
            text = short
            bb = self.d.textbbox(xy, text, font=f, anchor=anchor)
            if bb[0] < x0 - BEARING or bb[2] > x1 + BEARING:
                self.warn(f"{label or 'text'} still too wide, not drawn: {text!r}")
                return False
        if bb[1] < y0 - 0.5 or bb[3] > y1 + 0.5:
            self.warn(f"{label or 'text'} falls outside its box vertically, not drawn: {text!r}")
            return False
        self.d.text(xy, text, font=f, fill=fill, anchor=anchor)
        key = (f.path, f.size)
        self.chars.setdefault(key, set()).update(text)
        return True

    def lines(self, x, y, lines, f, lh, fill, box, label=""):
        for line in lines:
            self.put((x, y), line, f, fill, box, label=label)
            y += lh
        return y

    # ---- rich (mixed-style) text ----------------------------------------------------------
    def rich_wrap(self, spans, size, maxw, indent=0):
        toks = []
        for text, face, color in spans:
            f = self.font(size, face)
            for word in text.split():
                toks.append((word, f, color))
        out, cur, curw = [], [], 0.0
        for tok in toks:
            ww = self.width(tok[0], tok[1])
            avail = maxw - (indent if out else 0)
            if ww > avail:
                self.warn(f"word {tok[0]!r} is wider than its {avail:.0f}px column")
            if not cur:
                cur, curw = [tok], ww
                continue
            gap = self.width(" ", tok[1])
            if curw + gap + ww <= avail:
                cur.append(tok)
                curw += gap + ww
            else:
                out.append(cur)
                cur, curw = [tok], ww
        if cur:
            out.append(cur)
        return out

    def rich_line(self, x, y, toks, box, label=""):
        for i, (word, f, color) in enumerate(toks):
            if i:
                x += self.width(" ", f)
            self.put((x, y), word, f, color, box, label=label)
            x += self.width(word, f)
        return x

    # ---- badge chip -----------------------------------------------------------------------
    def chip(self, x, cy, badge, box, size=9):
        f = self.font(size, "bold")
        tw = self.width(badge, f)
        h = size + 6
        rect = [x, cy - h / 2, x + tw + 10, cy + h / 2]
        if badge == "CONFIRMED":
            self.d.rounded_rectangle(rect, radius=3, fill=ACCENT)
            color = WHITE
        elif badge == "OFFICIAL":
            self.d.rounded_rectangle(rect, radius=3, outline=ACCENT, width=1)
            color = ACCENT
        else:
            self.d.rounded_rectangle(rect, radius=3, fill=GREY)
            color = WHITE
        self.put((x + 5, cy), badge, f, color, box, anchor="lm", label="chip")
        return rect[2] - rect[0]

    # ---- glyph audit ----------------------------------------------------------------------
    def audit_glyphs(self):
        for (path, size), chars in self.chars.items():
            f = ImageFont.truetype(path, size)
            tofu = self._glyph(f, "\U000F0001")
            for ch in sorted(chars):
                if ch.isspace():
                    continue
                if self._glyph(f, ch) == tofu:
                    self.warn(f"font {os.path.basename(path)} has no glyph for {ch!r} (U+{ord(ch):04X})")

    @staticmethod
    def _glyph(f, ch):
        im = Image.new("L", (f.size * 2, f.size * 2), 0)
        ImageDraw.Draw(im).text((2, 2), ch, font=f, fill=255)
        return im.tobytes()


# --------------------------------------------------------------------------------------------
# Sections
# --------------------------------------------------------------------------------------------
def masthead(ink):
    top, bottom = BAND_MAST
    box = (LEFT, top, RIGHT, bottom)
    d = ink.d
    name_f = ink.font(16, "serifbold")
    ink.put((LEFT, 6), MAST_NAME, name_f, INK, box, label="masthead name")
    name_w = ink.width(MAST_NAME, name_f)
    sub_f, sub_lines, _ = ink.fit(MAST_SUB, RIGHT - LEFT - name_w - 20, 16, [11, 10, 9], "bold",
                                  max_lines=1, label="masthead subline")
    ink.put((RIGHT, 9), sub_lines[0], sub_f, ACCENT, box, anchor="ra", label="masthead subline")
    d.rectangle([LEFT, 27, RIGHT, 29], fill=INK)

    best = None
    for size in range(72, 47, -1):
        f = ink.font(size, "bold")
        if ink.width(MAST_DATE, f) <= RIGHT - LEFT:
            best = f
            break
    if best is None or best.size < 56:
        ink.warn(f"date cannot be set at 56px or more (got {best.size if best else 'none'}px)")
    ink.note(f"date: {best.size}px")
    bb = d.textbbox((0, 0), MAST_DATE, font=best, anchor="ls")
    ink_h = -bb[1]
    baseline = (31 + 83) / 2 + ink_h / 2
    ink.put(((LEFT + RIGHT) / 2, baseline), MAST_DATE, best, INK, box, anchor="ms", label="date")
    d.rectangle([LEFT, 84, RIGHT, 84], fill=INK)
    d.rectangle([LEFT, 86, RIGHT, 87], fill=INK)


def lead(ink):
    top, bottom = BAND_LEAD
    box = (LEFT, top, RIGHT, bottom)
    d = ink.d
    kf = ink.font(11, "bold")
    kw = ink.width(LEAD["kicker"], kf)
    d.rectangle([LEFT, top + 1, LEFT + kw + 12, top + 16], fill=ACCENT)
    ink.put((LEFT + 6, top + 9), LEAD["kicker"], kf, WHITE, box, anchor="lm", label="lead kicker")

    sf = ink.font(11, "sans")
    chip_w = ink.width(LEAD["badge"], ink.font(9, "bold")) + 10
    src = f"{LEAD['source']} —"
    sx = RIGHT - chip_w - 6 - ink.width(src, sf)
    ink.put((sx, top + 9), src, sf, SOFT, box, anchor="lm", label="lead source")
    ink.chip(RIGHT - chip_w, top + 9, LEAD["badge"], box)

    hf, hl, hlh = ink.fit(LEAD["headline"], RIGHT - LEFT, 44, list(range(38, 25, -1)), "bold",
                          leading=1.1, max_lines=1, label="lead headline")
    y = top + 19
    y = ink.lines(LEFT, y, hl, hf, hlh, INK, box, label="lead headline")
    sm_f, sm_l, sm_lh = ink.fit(LEAD["summary"], RIGHT - LEFT, bottom - y - 2, [14, 13, 12, 11],
                                "serif", leading=1.25, label="lead summary")
    ink.lines(LEFT, y + 2, sm_l, sm_f, sm_lh, INK, box, label="lead summary")
    d.line([LEFT, bottom + 2, RIGHT, bottom + 2], fill=RULE, width=1)


def numbers(ink):
    top, bottom = BAND_NUMS
    d = ink.d
    tag_w = 86
    d.rectangle([LEFT, top, LEFT + tag_w, bottom], fill=INK)
    tbox = (LEFT + 4, top + 2, LEFT + tag_w - 4, bottom - 2)
    tf, tl, tlh = ink.fit("THE DAY IN NUMBERS", tag_w - 12, bottom - top - 8, [13, 12, 11, 10],
                          "bold", leading=1.15, label="numbers tag")
    ty = top + (bottom - top - len(tl) * tlh) / 2
    ink.lines(LEFT + 6, ty, tl, tf, tlh, WHITE, tbox, label="numbers tag")

    x0 = LEFT + tag_w + 6
    cell_w = (RIGHT - x0) / len(NUMBERS)
    for i, item in enumerate(NUMBERS):
        figure, label = item.split(" ", 1)
        cx0 = x0 + i * cell_w
        cbox = (cx0 + 4, top, cx0 + cell_w - 4, bottom)
        if i:
            d.line([cx0, top + 4, cx0, bottom - 4], fill=RULE, width=1)
        nf, nl, nlh = ink.fit(figure, cell_w - 10, 24, [20, 19, 18, 16, 14], "bold", leading=1.0,
                              max_lines=1, label=f"number {figure}")
        ink.put((cx0 + 6, top + 2), nl[0], nf, ACCENT, cbox, label="number")
        lf, ll, llh = ink.fit(label, cell_w - 10, bottom - top - 24, [11, 10, 9], "sans",
                              leading=1.1, label=f"number label {figure}")
        ink.lines(cx0 + 6, top + 23, ll, lf, llh, INK, cbox, label="number label")
    d.line([LEFT, bottom + 3, RIGHT, bottom + 3], fill=INK, width=2)


def featured(ink):
    top, bottom = BAND_GRID
    cols, rows, gap = 4, 2, 8
    pw = (RIGHT - LEFT - gap * (cols - 1)) / cols
    ph = (bottom - top - gap * (rows - 1)) / rows
    tw = pw - 2 * PANEL_PAD
    # One headline size and one summary size for the whole grid.
    _, heads = ink.fit_group([(it[2], tw, 2 * 23) for it in FEATURED], [19, 18, 17, 16, 15], "bold",
                             leading=1.12, max_lines=2, label="grid headlines")
    head_h = max(len(ls) * lh for _, ls, lh in heads)
    sum_h = ph - PANEL_TOP - head_h - 2 - PANEL_FOOT - PANEL_PAD
    _, sums = ink.fit_group([(it[3], tw, sum_h) for it in FEATURED], [14, 13, 12, 11, 10], "serif",
                            leading=1.22, label="grid summaries")
    for idx, item in enumerate(FEATURED):
        r, c = divmod(idx, cols)
        x0 = LEFT + c * (pw + gap)
        y0 = top + r * (ph + gap)
        panel(ink, (x0, y0, x0 + pw, y0 + ph), item, heads[idx], sums[idx], head_h)


PANEL_PAD = 7
PANEL_TILE = 18
PANEL_TOP = PANEL_PAD + PANEL_TILE + 4   # space above the headline
PANEL_FOOT = 15


def panel(ink, box, item, head, summ, head_h):
    num, kicker, headline, summary, source, badge = item
    x0, y0, x1, y1 = box
    d = ink.d
    d.rectangle(box, outline=INK, width=1)
    pad = PANEL_PAD
    ix0, ix1 = x0 + pad, x1 - pad
    inner = (ix0, y0 + 2, ix1, y1 - 2)

    tile = PANEL_TILE
    d.rectangle([ix0, y0 + pad, ix0 + tile, y0 + pad + tile], fill=ACCENT)
    ink.put((ix0 + tile / 2, y0 + pad + tile / 2), str(num), ink.font(13, "bold"), WHITE, inner,
            anchor="mm", label="panel number")
    ink.put((ix0 + tile + 6, y0 + pad + tile / 2), kicker, ink.font(11, "bold"), ACCENT, inner,
            anchor="lm", label="panel kicker")

    y = y0 + PANEL_TOP
    foot_h = PANEL_FOOT
    foot_top = y1 - pad - foot_h
    hf, hl, hlh = head
    ink.lines(ix0, y, hl, hf, hlh, INK, inner, label=f"panel {num} headline")
    # Summaries start on a common line across the grid, whatever each headline's length.
    y += head_h + 2
    sf, sl, slh = summ
    ink.lines(ix0, y, sl, sf, slh, SOFT, (ix0, y, ix1, foot_top + 1), label=f"panel {num} summary")

    d.line([ix0, foot_top + 2, ix1, foot_top + 2], fill=RULE, width=1)
    cy = foot_top + 2 + (foot_h - 2) / 2 + 1
    ff = ink.font(12, "sans")
    src = f"{source} —"
    ink.put((ix0, cy), src, ff, INK, inner, anchor="lm", label=f"panel {num} source")
    ink.chip(ix0 + ink.width(src, ff) + 5, cy, badge, inner)


def project(lat, lon, area):
    x0, y0, x1, y1 = area
    x = x0 + (lon + 180.0) / 360.0 * (x1 - x0)
    y = y0 + (MAP_NORTH - lat) / (MAP_NORTH - MAP_SOUTH) * (y1 - y0)
    return x, y


def world_map(ink, box):
    x0, y0, x1, y1 = box
    d = ink.d
    tf = ink.font(12, "bold")
    ink.put((x0, y0), "WHERE THE DAY HAPPENED", tf, INK, box, label="map title")
    mw = x1 - x0
    mh = round(mw * (MAP_NORTH - MAP_SOUTH) / 360.0)
    my0 = y0 + 16
    area = (x0, my0, x1, my0 + mh)
    d.rectangle(area, fill=SEA)

    mask = Image.new("L", (int(mw) + 1, mh + 1), 0)
    md = ImageDraw.Draw(mask)
    local = (0, 0, mw, mh)
    for ring in LAND:
        md.polygon([project(lat, lon, local) for lon, lat in ring], fill=255)
    step = 4
    for gy in range(2, mh, step):
        for gx in range(2, int(mw), step):
            if mask.getpixel((gx, gy)):
                d.ellipse([x0 + gx - 1.2, my0 + gy - 1.2, x0 + gx + 1.2, my0 + gy + 1.2], fill=LANDDOT)

    pf = ink.font(8, "bold")
    placed = spread_pins(ink, [(label, *project(lat, lon, area)) for label, lat, lon in PINS], area)
    for label, ax, ay, px, py, r in placed:          # leaders under every pin
        if abs(px - ax) + abs(py - ay) > 3:
            d.line([ax, ay, px, py], fill=INK, width=1)
            d.ellipse([ax - 1.8, ay - 1.8, ax + 1.8, ay + 1.8], fill=INK)
    for label, ax, ay, px, py, r in placed:
        d.ellipse([px - r, py - r, px + r, py + r], fill=INK if label == "L" else ACCENT,
                  outline=WHITE, width=1)
        ink.put((px, py), label, pf, WHITE, area, anchor="mm", label=f"pin {label}")

    cf = ink.font(11, "sans")
    ink.put((x0, my0 + mh + 2), "35 stories · 20+ countries", cf, SOFT, box, label="map caption")
    lf = ink.font(9, "sans")
    ink.put((x1, my0 + mh + 3), "numbers = stories · L = lead", lf, SOFT, box, anchor="ra",
            label="map legend")


def spread_pins(ink, pins, area, rounds=300):
    """Move overlapping pins apart; each stays tied to its true spot by a weak spring.

    pins: list of (label, x, y). Returns (label, anchor_x, anchor_y, x, y, radius) per pin.
    """
    x0, y0, x1, y1 = area
    radius = [7 if len(p[0]) > 1 else 6 for p in pins]
    pos = [[p[1], p[2]] for p in pins]
    for _ in range(rounds):
        moved = False
        for i in range(len(pins)):
            for j in range(i + 1, len(pins)):
                need = radius[i] + radius[j] + 2
                dx, dy = pos[j][0] - pos[i][0], pos[j][1] - pos[i][1]
                dist = (dx * dx + dy * dy) ** 0.5
                if dist >= need:
                    continue
                if dist < 1e-6:                     # identical spots: split along a fixed axis
                    dx, dy, dist = 1.0, 0.3, 1.044
                push = (need - dist) / 2 + 0.1
                ux, uy = dx / dist, dy / dist
                pos[i][0] -= ux * push
                pos[i][1] -= uy * push
                pos[j][0] += ux * push
                pos[j][1] += uy * push
                moved = True
        for k, p in enumerate(pins):
            pos[k][0] += (p[1] - pos[k][0]) * 0.02
            pos[k][1] += (p[2] - pos[k][1]) * 0.02
            pos[k][0] = min(max(pos[k][0], x0 + radius[k] + 1), x1 - radius[k] - 1)
            pos[k][1] = min(max(pos[k][1], y0 + radius[k] + 1), y1 - radius[k] - 1)
        if not moved:
            break
    clashes = [(pins[i][0], pins[j][0]) for i in range(len(pins)) for j in range(i + 1, len(pins))
               if ((pos[i][0] - pos[j][0]) ** 2 + (pos[i][1] - pos[j][1]) ** 2) ** 0.5
               < radius[i] + radius[j]]
    for a, b in clashes:
        ink.warn(f"map pins {a} and {b} still overlap")
    shift = max(((pos[k][0] - p[1]) ** 2 + (pos[k][1] - p[2]) ** 2) ** 0.5 for k, p in enumerate(pins))
    ink.note(f"map pins: {len(pins)} placed, largest shift {shift:.1f}px, {len(clashes)} overlap(s)")
    return [(p[0], p[1], p[2], pos[k][0], pos[k][1], radius[k]) for k, p in enumerate(pins)]


def timeline(ink, box):
    x0, y0, x1, y1 = box
    d = ink.d
    tf, tl, _ = ink.fit("THE DAY IN UTC — AS REPORTED", x1 - x0, 16, [12, 11, 10], "bold",
                        max_lines=1, label="timeline title")
    ink.put((x0, y0), tl[0], tf, INK, box, label="timeline title")
    rows_top = y0 + 20
    row_h = (y1 - rows_top) / len(TIMELINE)
    label_w = 70
    rail_x = x0 + label_w + 6
    d.line([rail_x, rows_top + 6, rail_x, rows_top + row_h * (len(TIMELINE) - 1) + 6], fill=RULE, width=2)
    lf = ink.font(10, "bold")
    _, rows = ink.fit_group([(what, x1 - rail_x - 12, row_h - 2) for _, what in TIMELINE],
                            [12, 11, 10, 9], "sans", leading=1.15, label="timeline rows")
    for i, (when, what) in enumerate(TIMELINE):
        ry = rows_top + i * row_h
        rbox = (x0, ry, x1, ry + row_h)
        ink.put((x0, ry + 1), when.upper(), lf, ACCENT, rbox, label="timeline time")
        d.ellipse([rail_x - 4, ry + 2, rail_x + 4, ry + 10], fill=ACCENT, outline=PAPER, width=1)
        wf, wl, wlh = rows[i]
        ink.lines(rail_x + 10, ry, wl, wf, wlh, INK, rbox, label="timeline text")


def date_check(ink, box):
    x0, y0, x1, y1 = box
    d = ink.d
    d.rectangle(box, outline=ACCENT, width=2)
    d.rectangle([x0, y0, x1, y0 + 18], fill=ACCENT)
    ink.put((x0 + 7, y0 + 9), "✓ DATE CHECK", ink.font(11, "bold"), WHITE, box, anchor="lm",
            label="date check title")
    inner = (x0 + 7, y0 + 22, x1 - 7, y1 - 4)
    f, lines, lh = ink.fit(DATE_CHECK, inner[2] - inner[0], inner[3] - inner[1], [12, 11, 10, 9],
                           "sans", leading=1.17, label="date check")
    ink.lines(inner[0], inner[1], lines, f, lh, INK, inner, label="date check")


def middle_band(ink):
    top, bottom = BAND_MID
    map_w, tl_w, gap = 320, 360, 10
    world_map(ink, (LEFT, top, LEFT + map_w, bottom))
    tx = LEFT + map_w + gap
    ink.d.line([tx - gap / 2, top, tx - gap / 2, bottom], fill=RULE, width=1)
    timeline(ink, (tx, top, tx + tl_w, bottom))
    date_check(ink, (tx + tl_w + gap, top, RIGHT, bottom))
    ink.d.line([LEFT, bottom + 3, RIGHT, bottom + 3], fill=INK, width=2)


def more_of_the_day(ink):
    top, bottom = BAND_MORE
    d = ink.d
    hf = ink.font(13, "bold")
    ink.put((LEFT, top), "MORE OF THE DAY", hf, INK, (LEFT, top, RIGHT, bottom), label="more title")
    d.line([LEFT + ink.width("MORE OF THE DAY", hf) + 8, top + 8, RIGHT, top + 8], fill=RULE, width=1)
    body_top = top + 18
    cols, gap = 3, 14
    cw = (RIGHT - LEFT - gap * (cols - 1)) / cols
    per_col = -(-len(MORE) // cols)
    columns = [MORE[i * per_col:(i + 1) * per_col] for i in range(cols)]
    indent = 10

    def spans(item):
        n, region, head = item
        return [(f"{n} ·", "bold", ACCENT), (f"{region} —", "bold", INK), (head, "sans", INK)]

    chosen = None
    for size in [14, 13, 12, 11, 10, 9]:
        lh = round(size * 1.18)
        ok = True
        for col in columns:
            h = sum(len(ink.rich_wrap(spans(it), size, cw, indent)) * lh + 2 for it in col)
            if h > bottom - body_top:
                ok = False
        if ok:
            chosen = size
            break
    if chosen is None:
        chosen = 9
        ink.warn("MORE OF THE DAY does not fit even at 9px; items may be cut")
    ink.note(f"more of the day: {chosen}px")
    lh = round(chosen * 1.18)
    for c, col in enumerate(columns):
        cx = LEFT + c * (cw + gap)
        cbox = (cx, body_top, cx + cw, bottom)
        if c:
            d.line([cx - gap / 2, body_top, cx - gap / 2, bottom], fill=RULE, width=1)
        y = body_top
        for it in col:
            for j, toks in enumerate(ink.rich_wrap(spans(it), chosen, cw, indent)):
                ink.rich_line(cx + (indent if j else 0), y, toks, cbox, label=f"more {it[0]}")
                y += lh
            y += 2


def footer(ink):
    top, bottom = BAND_FOOT
    box = (LEFT, top, RIGHT, bottom + 3)
    d = ink.d
    d.line([LEFT, top, RIGHT, top], fill=INK, width=1)
    f = ink.font(10, "sans")
    fb = ink.font(10, "bold")
    cy = top + (bottom - top) / 2 + 1
    x = LEFT
    ink.put((x, cy), FOOTER_SOURCES, f, SOFT, box, anchor="lm", label="footer sources")
    x += ink.width(FOOTER_SOURCES, f) + 8
    ink.put((x, cy), "— Badges:", fb, INK, box, anchor="lm", label="footer badges")
    x += ink.width("— Badges:", fb) + 6
    for i, (badge, meaning) in enumerate(FOOTER_BADGES):
        x += ink.chip(x, cy, badge, box) + 4
        text = f"= {meaning}" + (" ·" if i < len(FOOTER_BADGES) - 1 else "")
        ink.put((x, cy), text, f, SOFT, box, anchor="lm", label="footer badge meaning")
        x += ink.width(text, f) + 6


def main():
    img = Image.new("RGB", (SIZE, SIZE), PAPER)
    ink = Ink(img)
    masthead(ink)
    lead(ink)
    numbers(ink)
    featured(ink)
    middle_band(ink)
    more_of_the_day(ink)
    footer(ink)
    ink.audit_glyphs()
    img.save(OUT, "PNG", optimize=True)

    for line in ink.report:
        print("fit  " + line)
    size = os.path.getsize(OUT)
    print(f"saved {OUT}: {img.size[0]}x{img.size[1]}, {size} bytes, {len(ink.warnings)} warning(s)")
    if size > 1048576:
        print("WARNING: entry.png is over 1 MiB")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
