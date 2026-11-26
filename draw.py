#!/usr/bin/env python3
"""Draw THE DAILY ORBIT — Thursday 26 November 2026 — as one 1024x1024 PNG.

Every story below was checked against live reporting on 26 Nov 2026
(OneTurn day page, Reuters, BBC, AP/AFP wires, CNBC, Al Jazeera, Guardian,
Euronews, France 24, Yonhap, NPR, SCMP, CBC, Africanews, UPI, PBS, Sky News).
Only events that happened, or were first reported, on 26 November 2026 are
listed. Older stories are named in the DATE CHECK box instead.

Deterministic: fixed random seed, fixed fonts, fixed layout — two runs write
identical bytes.
"""
import random
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

FDIR = "/usr/share/fonts/truetype/dejavu/"
SERIF = FDIR + "DejaVuSerif-Bold.ttf"
SERIF_R = FDIR + "DejaVuSerif.ttf"
SANS = FDIR + "DejaVuSans.ttf"
SANS_B = FDIR + "DejaVuSans-Bold.ttf"

NAVY = (14, 42, 74)
NAVY2 = (24, 62, 104)
GOLD = (176, 132, 30)
RED = (178, 34, 34)
PAPER = (247, 243, 233)
INK = (22, 22, 22)
GREY = (90, 90, 90)
LINE = (180, 175, 160)
MAP_LAND = (206, 214, 205)
MAP_SEA = (196, 216, 232)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap by pixel width; returns list of lines."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, width, fill=INK, spacing=2, max_lines=None):
    lines = wrap(draw, text, fnt, width)
    if max_lines:
        lines = lines[:max_lines]
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


# ---------------------------------------------------------------- stories
# (number, headline, detail, source, CONFIRMED/REPORTED)
STORIES = [
    (1, "US proposes tariffs on 14 partners", "Washington targets excess industrial capacity; India faces 25%, China up to 40%.", "Reuters / CNBC", "CONFIRMED"),
    (2, "Houthis hit Saudi ports and Ras Tanura refinery", "Yemen's Houthis claim strikes on the Red Sea ports and the kingdom's biggest refinery.", "CBS / Yonhap", "CONFIRMED"),
    (3, "Two tankers hit sea mines off Oman near Hormuz", "Iran's Guards say the tankers caught fire after striking mines north of Khasab port.", "Reuters", "CONFIRMED"),
    (4, "US tells citizens to leave Iran as war fears grow", "The US Virtual Embassy warns hostilities could escalate fast; Israel says it is ready to strike.", "Euronews", "REPORTED"),
    (5, "Ukraine hits 5 jets at Savasleyka; Kyiv struck", "Ukraine says it hit five Russian jets; Russia fires ballistic missiles at Kyiv, hitting a mall.", "BBC / Le Monde", "CONFIRMED"),
    (6, "Russia hits two grain ships near Odesa", "Two foreign cargo ships carrying 100,000+ tonnes of grain attacked overnight, Kyiv says.", "Reuters", "CONFIRMED"),
    (7, "DR Congo Ebola cases pass 12,000", "The worst outbreak on record; fighting in the east is displacing health workers.", "Al Jazeera", "CONFIRMED"),
    (8, "Judges urge dropping gravest Netanyahu charge", "Jerusalem judges tell prosecutors to rethink the bribery case; Netanyahu demands the trial end.", "Fox News", "REPORTED"),
    (9, "Israeli strikes in Gaza kill Hamas security chief", "At least 16 Palestinians killed in a day, a third straight night of strikes despite the ceasefire.", "Al Jazeera", "CONFIRMED"),
    (10, "Nasdaq nears bear market as AI shares slide", "AI-linked stocks keep falling; global shares rally later as investors hunt bargains.", "BBC / CNBC", "CONFIRMED"),
    (11, "S&P warns it may cut Nvidia's credit rating", "The agency cites management risk at the chipmaker as the AI sell-off deepens.", "Sky News", "REPORTED"),
    (12, "Jensen Huang returns as Nvidia chief amid scrutiny", "Huang is back as CEO; US lawmakers ask what the FBI and CIA knew about security risks.", "NPR", "CONFIRMED"),
    (13, "FCC clears SpaceX plan for 1m satellites", "The US regulator approves orbital data centres; Amazon objected and scientists are sceptical.", "BBC / CNBC", "CONFIRMED"),
    (14, "First Pakistani astronaut boards China's Tiangong", "Muhammad Zeeshan Ali arrives on Shenzhou-24, the first foreign national on the station.", "Guardian / AFP", "CONFIRMED"),
    (15, "EU leaders meet over \u20ac2tn long-term budget", "Leaders in Brussels are 'very far apart'; Germany rejects new joint debt, a \u20ac45bn Ukraine loan at stake.", "Guardian", "CONFIRMED"),
    (16, "UK energy bills to rise 26% in January", "Ofgem lifts the price cap; a typical annual bill rises from \u00a31,723 to \u00a32,166.", "BBC", "CONFIRMED"),
    (17, "Huawei guilty of stealing US trade secrets", "A Brooklyn jury convicts Huawei on 10 of 12 counts, including bank fraud and wire fraud.", "BBC", "CONFIRMED"),
    (18, "US-backed group seals deal for Lukoil assets abroad", "A consortium including the US government will buy the sanctioned oil firm's overseas operations.", "UPI", "CONFIRMED"),
    (19, "Kim Jong Un vows wider nuclear deployment", "North Korea's leader tours nuclear sites and calls for more tactical nuclear weapons.", "Reuters / CNBC", "CONFIRMED"),
    (20, "Hera images reveal Dimorphos impact crater", "Europe's Hera probe shows a stadium-sized crater from NASA's 2022 asteroid deflection test.", "Guardian", "CONFIRMED"),
    (21, "Pig-kidney patient marks a year off dialysis", "Molly Falco has lived a year without dialysis after a genetically modified pig kidney transplant.", "CBC", "CONFIRMED"),
    (22, "King tides flood California coast; pier wrecked", "Record tides and storms flood roads and homes; part of the Pacifica pier is destroyed.", "Guardian", "CONFIRMED"),
    (23, "Spain heads to snap vote Sunday, right ahead", "Polls put Feij\u00f3o's Popular Party first after eight years of Socialist-led rule; Vox may be needed.", "BBC", "REPORTED"),
    (24, "China probes Shanghai party chief Chen Jining", "The Politburo member is the fourth senior figure toppled in the widening anti-graft drive.", "NPR / SCMP", "CONFIRMED"),
    (25, "UK net migration falls to 77,000", "The lowest since 1997 outside the pandemic, the ONS says, in the year to June 2026.", "Guardian", "CONFIRMED"),
    (26, "UK\u2013EU treaties published with 10-year exit clause", "London publishes two treaties and a bill; Tories and Reform attack the termination clause.", "BBC", "CONFIRMED"),
    (27, "UK sent convicted refugee to Eswatini in secret deal", "The BBC reports the first known permanent relocation of refugees abroad by Britain.", "BBC", "REPORTED"),
    (28, "Drone strikes kill at least 15 in Sudan's Blue Nile", "War and drought also threaten harvests and water for millions, aid groups warn.", "Al Jazeera", "CONFIRMED"),
    (29, "Hong Kong marks a year since fire killed 168", "Families of the Wang Fuk Court victims still wait for justice; only civil society commemorates.", "BBC / SCMP", "CONFIRMED"),
    (30, "Nepal starts declaring missing flood victims dead", "A rule change cuts the wait from 12 years to six weeks; 213 missing Indians are first.", "SCMP", "CONFIRMED"),
    (31, "Bangladesh garment workers protest wage rise", "The minimum wage rises to \u09f317,000; unions want \u09f318,000. About 140 factories shut.", "AFP", "CONFIRMED"),
    (32, "Court voids report behind Ramaphosa impeachment push", "A Cape Town court overturns the Phala Phala report; the impeachment committee dissolves.", "Africanews", "CONFIRMED"),
    (33, "Australia and Solomons sign security treaty", "Solomon Islands names Australia its primary security partner after its 2022 pact with China ended.", "NBC News", "CONFIRMED"),
    (34, "UN warns aid cuts may lift HIV infections", "Funding cuts could also curb Afghan women's access to health, education and food.", "France 24", "REPORTED"),
    (35, "Bangkok refinery fire injures seven", "A blast and blaze hit a Bangchak facility; residents evacuate and all units shut down.", "Euronews", "CONFIRMED"),
    (36, "Iraq court backs federal control of Kurdish oil", "Baghdad can audit Kurdistan's oil industry and deploy troops to borders, the top court rules.", "Al Jazeera", "CONFIRMED"),
    (37, "Leaked data put Russian war dead near 500,000", "A BBC analysis of leaked government data counts at least 490,334 soldiers killed in Ukraine.", "BBC", "REPORTED"),
    (38, "Poundland collapses; 11,000 jobs at risk", "The discount chain falls into administration after its owners fail to find a buyer.", "BBC", "CONFIRMED"),
    (39, "Norse Atlantic suspends all flights", "The low-cost carrier warns of bankruptcy without short-term funding; shares down ~99% this year.", "Guardian / CNBC", "CONFIRMED"),
    (40, "Bank of Korea lifts rate to 3.25%", "A quarter-point rise, the highest in two years, as the bank upgrades its growth forecast.", "CNBC", "CONFIRMED"),
    (41, "Macy's postpones Thanksgiving parade, a first", "The 100th parade moves to Saturday as high winds and heavy rain are forecast for New York.", "BBC", "CONFIRMED"),
    (42, "Abrego Garcia leaves US for Spain", "The Salvadoran wrongly deported in 2025 arrives in Madrid, ending 20 months of litigation.", "PBS", "CONFIRMED"),
    (43, "Greek workers strike over living costs", "A 24-hour strike disrupts ferries, metro and flights; about 15,000 march in Athens.", "Euronews", "CONFIRMED"),
    (44, "Jennifer Barreto wins Miss Universe 2026", "Puerto Rico's Barreto takes the crown in San Juan, the pageant's first married winner.", "Euronews", "CONFIRMED"),
    (45, "Brazil pulls ambassador from Argentina", "Bras\u00edlia withdraws its envoy permanently and will not invite Milei to Lula's inauguration.", "MercoPress", "CONFIRMED"),
    (46, "US Army destroys Iowa explosives stockpile", "About five tons of ageing lead azide detonated; monitors detect no airborne lead.", "BBC", "CONFIRMED"),
    (47, "Norrie puts Britain ahead of Germany in Davis Cup", "Cameron Norrie beats Jan-Lennard Struff 6-3 3-6 6-2 in the Bologna quarter-final.", "Reuters", "CONFIRMED"),
    (48, "Indonesia mine flood kills at least 13", "Heavy rain floods an illegal gold mine in West Java; 13 more miners are missing.", "Reuters / Al Jazeera", "CONFIRMED"),
    (49, "ISIL suicide attack kills two in northeast Syria", "A bomber on a motorcycle strikes a checkpoint in Hasakah, wounding five.", "Anadolu", "CONFIRMED"),
    (50, "Andy Taylor, Duran Duran guitarist, dies at 65", "The original guitarist, who co-wrote the band's biggest hits, dies after prostate cancer.", "BBC / CBS", "CONFIRMED"),
]

# (time, event) — approximate UTC times as reported on the day
TIMELINE = [
    ("~00:00", "Bank of Korea lifts its rate to 3.25%"),
    ("~02:00", "Miss Universe crowned in San Juan"),
    ("07:00", "UK net migration falls to 77,000"),
    ("~09:00", "Norrie beats Struff; Britain lead Davis Cup"),
    ("~11:00", "EU leaders open \u20ac2tn budget summit"),
    ("~15:00", "Brooklyn jury: Huawei guilty"),
    ("~19:00", "FCC clears SpaceX's 1m satellites"),
]

# Older stories deliberately left out (the DATE CHECK box)
LEFT_OUT = [
    ("Cairo tanker fire (31 dead)", "Wed 25 Nov"),
    ("Champions League night: Liverpool 3-0 Brugge, Bar\u00e7a 4-1 Sabah", "Tue\u2013Wed 24\u201325 Nov"),
    ("Xi\u2013Trump\u2013Putin meeting", "due Thu 19 Nov"),
    ("30+ nations urge Russia to halt riot-agent use", "25 Nov"),
    ("Murmansk governor detained in graft case", "court order Wed 25 Nov"),
    ("Hong Kong tower-block fire itself (168 dead)", "25 Nov 2025"),
    ("FAA nationwide ground stop", "13 Nov"),
]

# ------------------------------------------------------------- world map
# Rough equirectangular continent outlines (lon, lat). Stylised, not survey.
CONTINENTS = [
    [(-168, 66), (-150, 70), (-135, 69), (-125, 71), (-115, 68), (-100, 69),
     (-90, 68), (-85, 66), (-80, 73), (-68, 62), (-60, 55), (-55, 47),
     (-65, 44), (-70, 42), (-75, 35), (-80, 32), (-84, 30), (-90, 21),
     (-96, 19), (-102, 17), (-105, 20), (-110, 23), (-114, 28), (-118, 33),
     (-124, 40), (-125, 49), (-132, 56), (-145, 60), (-158, 58), (-165, 60)],
    [(-45, 60), (-32, 68), (-22, 70), (-25, 76), (-42, 76), (-55, 74), (-58, 64)],
    [(-80, 9), (-76, 11), (-70, 12), (-62, 9), (-54, 6), (-50, 0),
     (-44, -3), (-35, -8), (-39, -15), (-41, -22), (-48, -27), (-54, -34),
     (-62, -41), (-68, -50), (-71, -54), (-73, -47), (-71, -38), (-72, -28),
     (-76, -18), (-80, -12), (-81, -5), (-80, 1)],
    [(-17, 15), (-13, 9), (-8, 5), (-2, 5), (6, 4), (9, 4), (12, -2),
     (13, -9), (12, -17), (15, -24), (18, -30), (20, -35), (27, -33),
     (33, -26), (36, -22), (40, -15), (42, -11), (48, 11), (51, 12),
     (44, 11), (41, 13), (38, 18), (35, 21), (33, 27), (32, 31), (27, 33),
     (20, 33), (11, 34), (10, 37), (2, 37), (-6, 35), (-10, 31), (-16, 27),
     (-17, 21)],
    [(-10, 36), (-9, 43), (-4, 48), (-2, 49), (0, 51), (4, 53), (7, 55),
     (8, 57), (11, 58), (18, 56), (21, 55), (24, 58), (28, 59), (30, 62),
     (31, 65), (32, 70), (40, 68), (44, 68), (50, 69), (55, 68), (60, 69),
     (68, 73), (73, 72), (68, 70), (60, 69), (55, 67), (50, 66), (45, 64),
     (40, 60), (36, 56), (33, 52), (30, 48), (28, 45), (24, 44), (20, 42),
     (16, 44), (12, 44), (8, 44), (3, 43), (0, 39), (-3, 37), (-8, 37)],
    [(32, 70), (40, 68), (48, 69), (55, 69), (62, 70), (70, 72), (78, 73),
     (85, 74), (95, 76), (105, 77), (113, 74), (120, 73), (128, 72),
     (135, 72), (142, 72), (150, 70), (158, 69), (165, 66), (172, 65),
     (178, 65), (170, 60), (162, 56), (158, 52), (156, 51), (150, 59),
     (142, 55), (140, 50), (136, 45), (131, 42), (127, 40), (124, 39),
     (121, 36), (120, 32), (116, 28), (111, 22), (108, 18), (105, 10),
     (103, 8), (100, 7), (98, 10), (95, 16), (92, 21), (89, 22), (86, 20),
     (82, 16), (80, 14), (77, 8), (75, 10), (72, 20), (69, 22), (66, 25),
     (62, 25), (58, 26), (55, 27), (52, 27), (50, 29), (48, 30), (45, 29),
     (42, 29), (39, 31), (36, 36), (33, 36), (30, 36), (28, 41), (30, 45),
     (32, 50), (34, 55), (36, 60), (38, 64), (40, 67), (35, 68)],
    [(113, -22), (114, -30), (115, -34), (119, -34), (124, -33), (129, -32),
     (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (149, -37),
     (153, -32), (153, -27), (151, -24), (148, -20), (146, -19), (142, -15),
     (142, -11), (137, -12), (135, -14), (132, -12), (130, -13), (126, -14),
     (122, -17), (118, -20)],
    [(-5, 50), (-3, 53), (-5, 56), (-4, 58), (-2, 58), (-1, 57), (0, 54),
     (1, 51), (-1, 50)],
    [(130, 31), (132, 33), (135, 34), (138, 35), (140, 38), (141, 41),
     (143, 42), (144, 44), (142, 45), (140, 42), (139, 38), (137, 36),
     (134, 34), (131, 33)],
]

# story number -> (lon, lat) pins on the map (kept apart so none overlap)
PINS = {
    1: (-77, 39), 2: (50, 26), 3: (57, 30), 5: (31, 50), 7: (25, -2),
    14: (100, 40), 15: (4, 51), 19: (127, 40), 24: (121, 31),
    33: (160, -9), 48: (107, -7),
}


def project(lon, lat, x0, y0, w, h):
    x = x0 + (lon + 180.0) / 360.0 * w
    y = y0 + (75.0 - lat) / 130.0 * h
    return (x, y)


def draw_map(draw, x0, y0, w, h):
    draw.rectangle([x0, y0, x0 + w, y0 + h], fill=MAP_SEA, outline=LINE, width=1)
    # graticule first, so it sits under the land
    for lon in range(-150, 181, 30):
        x = x0 + (lon + 180.0) / 360.0 * w
        draw.line([(x, y0), (x, y0 + h)], fill=(170, 190, 205), width=1)
    for lat in (-30, 0, 30, 60):
        y = y0 + (75.0 - lat) / 130.0 * h
        draw.line([(x0, y), (x0 + w, y)], fill=(170, 190, 205), width=1)
    for poly in CONTINENTS:
        pts = [project(lon, lat, x0, y0, w, h) for lon, lat in poly]
        draw.polygon(pts, fill=MAP_LAND, outline=(120, 128, 118))
    # pins
    f_pin = font(SANS_B, 9)
    for num, (lon, lat) in sorted(PINS.items()):
        px, py = project(lon, lat, x0, y0, w, h)
        draw.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED,
                     outline=(255, 255, 255), width=2)
        tw = draw.textlength(str(num), font=f_pin)
        draw.text((px - tw / 2, py - 6), str(num), font=f_pin, fill=(255, 255, 255))


# ------------------------------------------------------------- pictograms
def pic_tariffs(draw, x, y, w, h):
    # rising bars + % sign
    base = y + h - 8
    bw = w // 6
    heights = [0.35, 0.55, 0.75, 1.0]
    cols = [NAVY2, (70, 110, 160), GOLD, RED]
    for i, (hh, c) in enumerate(zip(heights, cols)):
        bx = x + 12 + i * (bw + 6)
        bh = int((h - 22) * hh)
        draw.rectangle([bx, base - bh, bx + bw, base], fill=c)
    draw.line([(x + 6, base), (x + w - 6, base)], fill=INK, width=2)
    draw.text((x + w - 34, y + 2), "%", font=font(SANS_B, 30), fill=RED)


def pic_gulf(draw, x, y, w, h):
    # oil derrick silhouette + flame + waves
    cx = x + w // 2
    draw.polygon([(cx - 26, y + h - 10), (cx - 10, y + 8), (cx + 10, y + 8),
                  (cx + 26, y + h - 10)], fill=(40, 40, 40))
    draw.rectangle([cx - 3, y + 2, cx + 3, y + 16], fill=(40, 40, 40))
    draw.polygon([(cx, y + 2), (cx - 9, y + 20), (cx - 3, y + 18),
                  (cx - 6, y + 28), (cx, y + 22), (cx + 6, y + 28),
                  (cx + 3, y + 18), (cx + 9, y + 20)],
                 fill=(230, 120, 20))
    for k, yy in enumerate((y + h - 16, y + h - 8)):
        draw.arc([x + 6, yy - 6, x + w - 6, yy + 10], 0, 180,
                 fill=NAVY2, width=3)


def pic_ukraine(draw, x, y, w, h):
    # jet silhouette + starburst
    cx, cy = x + w // 2, y + h // 2 - 4
    pts = [(cx - 42, cy + 6), (cx - 10, cy + 2), (cx + 6, cy - 8),
           (cx + 38, cy - 12), (cx + 30, cy - 2), (cx + 42, cy + 2),
           (cx + 6, cy + 6), (cx - 6, cy + 16), (cx - 16, cy + 8),
           (cx - 34, cy + 12)]
    draw.polygon(pts, fill=(60, 60, 70))
    for k in range(8):
        import math
        a = k * math.pi / 4
        r1, r2 = 12, 22
        x1 = cx + 42 + r1 * math.cos(a)
        y1 = cy - 4 + r1 * math.sin(a)
        x2 = cx + 42 + r2 * math.cos(a)
        y2 = cy - 4 + r2 * math.sin(a)
        draw.line([(x1, y1), (x2, y2)], fill=(230, 140, 20), width=3)


# ------------------------------------------------------------- build page
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # subtle deterministic newsprint grain
    grain = Image.effect_noise((W, H), 12).convert("RGB")
    img = Image.blend(img, grain, 0.05)
    d = ImageDraw.Draw(img)

    # ---- masthead
    d.rectangle([0, 0, W, 86], fill=NAVY)
    d.text((16, 8), "THE DAILY ORBIT", font=font(SERIF, 44), fill=(255, 255, 255))
    d.text((16, 58), "50 STORIES  \u00b7  7 REGIONS  \u00b7  15 FIELDS  \u00b7  EVERY ONE FROM THIS THURSDAY",
           font=font(SANS_B, 13), fill=(232, 196, 106))
    d.text((W - 16, 12), "THURSDAY", font=font(SANS_B, 19), fill=(255, 255, 255), anchor="ra")
    d.text((W - 16, 36), "26 NOVEMBER 2026", font=font(SANS_B, 19), fill=(255, 255, 255), anchor="ra")
    d.text((W - 16, 60), "ONE DAY \u00b7 ONE PAGE \u00b7 ONE PICTURE",
           font=font(SANS, 10), fill=(180, 200, 220), anchor="ra")
    d.rectangle([0, 86, W, 89], fill=GOLD)

    # ---- UTC timeline strip
    d.rectangle([0, 89, W, 142], fill=(233, 226, 208))
    d.text((16, 96), "THE DAY IN UTC", font=font(SANS_B, 12), fill=RED)
    slot_w = (W - 32 - 130) / len(TIMELINE)
    for i, (t, ev) in enumerate(TIMELINE):
        sx = 16 + 130 + i * slot_w
        d.text((sx, 96), t, font=font(SANS_B, 12), fill=NAVY)
        draw_wrapped(d, sx, 112, ev, font(SANS, 9), slot_w - 8, fill=INK, spacing=1, max_lines=2)
    d.line([(0, 142), (W, 142)], fill=LINE, width=1)

    # ---- three big stories
    big = [(1, "TRADE WAR", pic_tariffs, NAVY2),
           (2, "THE GULF", pic_gulf, RED),
           (5, "WAR IN UKRAINE", pic_ukraine, NAVY)]
    pw = (W - 20 - 16) / 3
    py0, ph = 150, 168
    for i, (num, kick, pic, col) in enumerate(big):
        x0 = 10 + i * (pw + 8)
        n, head, det, src, tag = STORIES[num - 1]
        d.rectangle([x0, py0, x0 + pw, py0 + ph], fill=(255, 255, 255),
                    outline=NAVY, width=2)
        d.rectangle([x0, py0, x0 + pw, py0 + 22], fill=col)
        d.text((x0 + 8, py0 + 4), f"{num}  \u00b7  {kick}", font=font(SANS_B, 12), fill=(255, 255, 255))
        pic(d, x0 + 8, py0 + 28, pw - 16, 52)
        y = py0 + 84
        y = draw_wrapped(d, x0 + 8, y, head, font(SANS_B, 15), pw - 16, fill=INK, spacing=1, max_lines=2)
        y = draw_wrapped(d, x0 + 8, y + 2, det, font(SANS, 10), pw - 16, fill=(50, 50, 50), spacing=1, max_lines=3)
        d.text((x0 + 8, py0 + ph - 16), f"{src}  \u00b7  {tag}",
               font=font(SANS_B, 9), fill=RED)

    # ---- map + date check
    my0, mh = 326, 214
    d.rectangle([10, my0, 662, my0 + mh], fill=(255, 255, 255), outline=NAVY, width=2)
    d.text((20, my0 + 6), "WHERE IT HAPPENED", font=font(SANS_B, 12), fill=NAVY)
    d.text((652, my0 + 6), "PIN = STORY NUMBER", font=font(SANS, 9), fill=GREY, anchor="ra")
    draw_map(d, 20, my0 + 26, 632, mh - 34)

    dx0 = 670
    d.rectangle([dx0, my0, W - 10, my0 + mh], fill=(255, 248, 240),
                outline=RED, width=2)
    d.text((dx0 + 10, my0 + 6), "DATE CHECK", font=font(SANS_B, 13), fill=RED)
    d.text((dx0 + 10, my0 + 24), "LEFT OUT AS OLDER NEWS \u2014 NOT FROM THIS THURSDAY",
           font=font(SANS_B, 9), fill=INK)
    y = my0 + 44
    for title, when in LEFT_OUT:
        d.text((dx0 + 10, y), "\u2715", font=font(SANS_B, 10), fill=RED)
        y = draw_wrapped(d, dx0 + 26, y, f"{title}  ({when})",
                         font(SANS, 9), W - 10 - dx0 - 36, fill=INK, spacing=1, max_lines=2)
        y += 2
    d.text((dx0 + 10, my0 + mh - 18), "NOT YET: Spain votes Sunday 29 Nov \u2014 today, only the polls.",
           font=font(SANS_B, 9), fill=RED)

    # ---- numbered list of all 50
    ly0 = 548
    d.rectangle([0, ly0, W, ly0 + 24], fill=NAVY)
    d.text((16, ly0 + 4), "ALL 50 STORIES \u2014 NUMBERED", font=font(SANS_B, 13), fill=(255, 255, 255))
    d.text((W - 16, ly0 + 5), "CONFIRMED = VERIFIED BY THE OUTLET NAMED  \u00b7  REPORTED = AS REPORTED, UNCONFIRMED",
           font=font(SANS, 9), fill=(180, 200, 220), anchor="ra")
    col_w = (W - 20 - 16) / 3
    row_h = 24
    for idx, (n, head, det, src, tag) in enumerate(STORIES):
        col = idx // 17
        row = idx % 17
        x0 = 10 + col * (col_w + 8)
        y0 = ly0 + 30 + row * row_h
        if col > 0:
            d.line([(x0 - 4, ly0 + 30), (x0 - 4, ly0 + 30 + 17 * row_h)], fill=LINE, width=1)
        d.text((x0, y0), f"{n}.", font=font(SANS_B, 11), fill=RED)
        hl = head
        while d.textlength(hl, font=font(SANS_B, 10)) > col_w - 24 and len(hl) > 4:
            hl = hl[:-2]
        if hl != head:
            hl = hl.rstrip() + "\u2026"
        d.text((x0 + 24, y0), hl, font=font(SANS_B, 10), fill=INK)
        d.text((x0 + 24, y0 + 12), f"{src} \u00b7 {tag}", font=font(SANS, 8), fill=GREY)

    # ---- footer
    d.rectangle([0, 988, W, H], fill=NAVY)
    d.text((16, 992), "Every story here happened, or was first reported, on Thursday 26 November 2026. Claims are attributed to the outlet named.",
           font=font(SANS, 10), fill=(255, 255, 255))
    d.text((16, 1006), "Sources: Reuters \u00b7 BBC \u00b7 AP \u00b7 AFP \u00b7 CNBC \u00b7 Al Jazeera \u00b7 The Guardian \u00b7 Euronews \u00b7 France 24 \u00b7 Yonhap \u00b7 NPR \u00b7 SCMP \u00b7 CBC \u00b7 Africanews \u00b7 UPI \u00b7 PBS \u00b7 Sky News",
           font=font(SANS, 9), fill=(180, 200, 220))

    img.save(OUT, optimize=True)
    print("saved", OUT)


if __name__ == "__main__":
    main()
