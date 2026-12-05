#!/usr/bin/env python3
"""Render the Friday 4 December 2026 front page (1024x1024) with Pillow."""
from PIL import Image, ImageDraw, ImageFont
import math, os

W = H = 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size):
    try:
        return ImageFont.truetype(FD + name, size)
    except Exception:
        return ImageFont.load_default()
B = lambda s: F("DejaVuSans-Bold.ttf", s)
R = lambda s: F("DejaVuSans.ttf", s)
SERIF = lambda s: F("DejaVuSerif-Bold.ttf", s)

img = Image.new("RGB", (W, H), (26, 32, 40))
d = ImageDraw.Draw(img)
INK = (24, 26, 30); GREEN = (10, 92, 58); DGREEN = (6, 62, 40)
RED = (178, 34, 34); GOLD = (196, 138, 20); BLUE = (28, 78, 140)
TEAL = (12, 110, 110); PAPER = (255, 252, 244); GREY = (92, 96, 104)

def wrap(text, font, width):
    lines, cur = [], ""
    for word in text.split():
        t = (cur + " " + word).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            if cur: lines.append(cur)
            cur = word
    if cur: lines.append(cur)
    return lines

def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)

def para(x, y, s, font, width, fill=INK, lh=None, max_lines=9):
    lh = lh or int(font.size * 1.22)
    for i, ln in enumerate(wrap(s, font, width)[:max_lines]):
        text(x, y + i * lh, ln, font, fill)
    return y + min(len(wrap(s, font, width)), max_lines) * lh

def box(x0, y0, x1, y1, fill=PAPER, outline=(190, 184, 168), width=1):
    d.rounded_rectangle([x0, y0, x1, y1], 6, fill=fill, outline=outline, width=width)

# ---------- top strip ----------
d.rectangle([0, 0, W, 27], fill=(245, 220, 150))
strip = ("BTC ~$51,100  •  BRENT ~$93  •  GOLD ~$3,735/oz  •  SENSEX 83,796.94  •  "
         "STOXX 654.91  •  PAYROLLS -6,000  •  RBI 6.00%")
text(512, 6, strip, B(13), (30, 26, 16), "ma")

# ---------- masthead, cream, top-right ----------
d.rectangle([396, 27, 1024, 120], fill=(255, 252, 244))
d.rectangle([396, 112, 1024, 120], fill=GREEN)
text(412, 34, "THE DAILY SIGNAL", SERIF(44), DGREEN)
text(414, 88, "FRIDAY 4 DECEMBER 2026  •  WORLD FRONT PAGE  •  41 VERIFIED STORIES", B(14), INK)

# ---------- DATE CHECK, top-left, dark red ----------
box(8, 32, 388, 116, fill=(128, 22, 26), outline=GOLD, width=2)
text(20, 37, "DATE CHECK — READ THE DATES", B(15), (255, 225, 140))
para(20, 58, "Hormuz 3-tanker story = IRGC CLAIM made Friday. Not the 1 Dec claim, "
              "not Thursday's 1-tanker claim. Older facts below carry their own dates.",
     R(12), 356, (255, 244, 220), lh=15, max_lines=3)

# ---------- hero: Hormuz CLAIM ----------
box(8, 126, 712, 296, fill=(16, 34, 58), outline=GOLD, width=2)
d.rectangle([8, 126, 712, 152], fill=(245, 220, 150))
text(18, 131, "1  •  IRAN · HORMUZ  —  CLAIM, NOT INDEPENDENTLY VERIFIED", B(15), (128, 22, 26))
text(18, 160, "IRGC claims 3 tankers", SERIF(28), (255, 255, 255))
text(18, 194, "hit mines, burned overnight", SERIF(25), (255, 225, 140))
para(18, 230, "Iran's IRGC claimed Friday that three tankers struck mines overnight in the Strait of "
              "Hormuz and caught fire — two north of Khasab, one near Musandam. No ship names or "
              "casualties were given. AP · Arab News", R(13), 392, (230, 238, 248), lh=16, max_lines=4)
# hero scene: sea, tankers, mines, flames
sx0, sy0, sx1, sy1 = 424, 158, 702, 288
d.rectangle([sx0, sy0, sx1, sy1], fill=(150, 205, 225))
d.rectangle([sx0, sy0 + 78, sx1, sy1], fill=(24, 92, 140))
for i in range(7):
    yy = sy0 + 86 + i * 7
    for xx in range(sx0 + 8 + (i % 2) * 18, sx1 - 20, 44):
        d.arc([xx, yy, xx + 26, yy + 9], 0, 180, fill=(190, 228, 245), width=2)
d.polygon([(sx0, sy0 + 78), (sx0 + 70, sy0 + 30), (sx0 + 130, sy0 + 78)], fill=(150, 128, 92))
d.polygon([(sx1 - 120, sy0 + 78), (sx1 - 45, sy0 + 22), (sx1, sy0 + 78)], fill=(128, 108, 78))
for cx, sc in [(sx0 + 78, 1.0), (sx0 + 168, 0.82), (sx0 + 238, 0.66)]:
    by = sy0 + 92
    d.polygon([(cx - 42 * sc, by), (cx + 42 * sc, by), (cx + 30 * sc, by + 16 * sc), (cx - 30 * sc, by + 16 * sc)], fill=(40, 44, 52))
    d.rectangle([cx - 34 * sc, by - 12 * sc, cx + 20 * sc, by], fill=(200, 70, 50))
    d.rectangle([cx + 22 * sc, by - 24 * sc, cx + 36 * sc, by], fill=(240, 240, 235))
    for fx in (-22, -4, 14):
        d.polygon([(cx + fx * sc, by - 12 * sc), (cx + (fx + 7) * sc, by - 34 * sc), (cx + (fx + 14) * sc, by - 12 * sc)], fill=(245, 140, 30))
        d.polygon([(cx + (fx + 3) * sc, by - 12 * sc), (cx + (fx + 7) * sc, by - 25 * sc), (cx + (fx + 11) * sc, by - 12 * sc)], fill=(250, 205, 60))
for mx, my in [(sx0 + 40, sy1 - 18), (sx0 + 140, sy1 - 12), (sx0 + 225, sy1 - 20)]:
    d.ellipse([mx - 8, my - 8, mx + 8, my + 8], fill=(30, 30, 34))
    for a in range(0, 360, 45):
        d.line([mx, my, mx + 13 * math.cos(math.radians(a)), my + 13 * math.sin(math.radians(a))], fill=(30, 30, 34), width=3)
text(sx0 + 6, sy0 + 4, "STRAIT OF HORMUZ — CLAIM", B(11), (20, 50, 80))

# ---------- 12 main cards, 3 x 4, varied scenes ----------
CARDS = [
 ("2 · PAPUA", "62 dead in Papua, 2 in Kendari", "Police said Friday: 64 dead in the unrest series (mainly 1–2 Dec), 69 injured, 11,111 displaced; Wamena 39 dead. Reuters · AP", (96, 140, 70), "mount"),
 ("3 · SAROV, RUSSIA", "5 killed at Sarov centre", "Thursday-night blast disclosed Friday: gunpowder self-detonated in a conventional ammo unit; radiation normal, no public threat. Reuters · AP", (90, 90, 150), "atom"),
 ("4 · UKRAINE WAR", "Kyiv says it hit explosives plant", "Ukraine said it struck the Sverdlov plant in Dzerzhinsk overnight into Friday; the 53rd GRAU Arsenal was also targeted. Reuters · Ukr. General Staff", (70, 110, 170), "factory"),
 ("5 · GAZA AID", "Displacement sites 'disaster zones'", "Winter committee urged Friday a move to higher ground. 22,500 flooded/damaged tents were announced Thursday. Anadolu · ANTARA", (170, 130, 70), "tent"),
 ("6 · RUSSIA–UK/FRANCE", "Call-transcript row escalates", "Ambassador Nigel Casey told Moscow Friday the Burnham–Macron transcript is fake; France summoned a senior Russian official. Reuters · AP", (120, 70, 130), "phone"),
 ("7 · US JOBS", "Payrolls fall 6,000 in November", "Released Friday vs +90,000 forecast; jobless rate 4.1%→4.0% as labour force shrank. October revised to +144,000. Reuters · BLS", (30, 120, 120), "chartdown"),
 ("8 · INDIA RATES", "RBI hikes repo rate to 6.00%", "Friday: +50bp from 5.50%, MPC vote 5–1; October retail inflation 6.09%, above the 6% tolerance cap. RBI · Reuters", (190, 110, 40), "bank"),
 ("9 · BITCOIN", "BTC tests $50,000, near $51,100", "Friday snapshot, lowest since Aug 2024 (CoinDesk); US spot BTC ETFs lost $715.6m on Thursday. CoinDesk · Reuters", (200, 140, 20), "coin"),
 ("10 · OPENAI", "~$50bn revenue run-rate reported", "WSJ: annualised revenue to end-November flat ~2 months, ~20% under Q4 internal target; Nvidia ~-4% early. WSJ · Investopedia", (60, 60, 90), "chip"),
 ("11 · SOUTH KOREA", "Yoon sentence cut 30 → 23 years", "Seoul appeals court ruled Friday in the North-Korea drone case; Kim Yong-hyun 23 years, Yeo In-hyung 10. Reuters · Yonhap", (140, 60, 90), "scales"),
 ("12 · NORTH KOREA", "Nuclear sub 'final stage'", "South Korean military intel disclosed Friday: 8,700-ton boat; unclear if a working reactor is fitted. Reuters · Yonhap", (40, 90, 130), "sub"),
 ("13 · SAUDI–HOUTHI", "Cruise missile intercepted", "Saudi air defences stopped a Houthi cruise missile toward Riyadh Friday, a second straight night. Al Jazeera · Gulf News/SPA", (150, 90, 50), "missile"),
]

def scene(kind, x0, y0, x1, y1, col):
    d.rectangle([x0, y0, x1, y1], fill=col)
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    WHT = (255, 255, 255)
    if kind == "mount":
        d.polygon([(x0+8,y1-4),(cx-18,y0+8),(cx+16,y1-4)], fill=WHT)
        d.polygon([(cx-6,y1-4),(cx+34,y0+14),(x1-8,y1-4)], fill=(230,240,225))
    elif kind == "atom":
        d.ellipse([cx-5,cy-5,cx+5,cy+5], fill=WHT)
        for a in (0,60,120):
            d.ellipse([cx-30,cy-11,cx+30,cy+11], outline=WHT, width=2)
            d.ellipse([cx-11,cy-30,cx+11,cy+30], outline=WHT, width=2) if a==60 else None
    elif kind == "factory":
        d.rectangle([cx-34,y1-22,cx+34,y1-4], fill=WHT)
        d.rectangle([cx-28,y0+8,cx-16,y1-20], fill=WHT); d.rectangle([cx+12,y0+14,cx+24,y1-20], fill=WHT)
        d.ellipse([cx-30,y0+2,cx-12,y0+12], fill=(255,220,150))
    elif kind == "tent":
        d.polygon([(cx-36,y1-4),(cx,y0+8),(cx+36,y1-4)], fill=WHT)
        d.polygon([(cx-11,y1-4),(cx,y0+24),(cx+11,y1-4)], fill=col)
        d.line([x0+6,y1-8,x1-6,y1-8], fill=(120,190,230), width=4)
    elif kind == "phone":
        d.rounded_rectangle([cx-14,y0+5,cx+14,y1-5], 5, fill=WHT)
        d.rectangle([cx-9,y0+12,cx+9,y1-14], fill=col)
        d.ellipse([cx-3,y1-11,cx+3,y1-5], fill=col)
    elif kind == "chartdown":
        pts=[(x0+14,y0+10),(cx-16,y0+18),(cx+2,cy),(x1-16,y1-10)]
        d.line(pts, fill=WHT, width=4)
        d.polygon([(x1-16,y1-10),(x1-28,y1-12),(x1-18,y1-22)], fill=(255,120,110))
    elif kind == "bank":
        d.polygon([(cx-38,y0+16),(cx,y0+5),(cx+38,y0+16)], fill=WHT)
        for i in range(4): d.rectangle([cx-32+i*18,y0+20,cx-24+i*18,y1-10], fill=WHT)
        d.rectangle([cx-38,y1-9,cx+38,y1-4], fill=WHT)
    elif kind == "coin":
        d.ellipse([cx-19,y0+4,cx+19,y1-4], fill=(255,205,60), outline=WHT, width=2)
        text(cx, cy-13, "B", B(24), (120,80,0), "ma")
    elif kind == "chip":
        d.rounded_rectangle([cx-18,y0+7,cx+18,y1-7], 4, fill=WHT)
        d.rectangle([cx-9,cy-9,cx+9,cy+9], outline=col, width=3)
        for i in range(-2,3):
            d.line([cx+i*9,y0+2,cx+i*9,y0+7], fill=WHT, width=3)
            d.line([cx+i*9,y1-7,cx+i*9,y1-2], fill=WHT, width=3)
    elif kind == "scales":
        d.line([cx,y0+7,cx,y1-6], fill=WHT, width=4); d.line([cx-34,y0+13,cx+34,y0+13], fill=WHT, width=4)
        for s in (-34,34):
            d.line([cx+s,y0+13,cx+s-13,y1-14], fill=WHT, width=2); d.line([cx+s,y0+13,cx+s+13,y1-14], fill=WHT, width=2)
            d.arc([cx+s-15,y1-24,cx+s+15,y1-4], 0, 180, fill=WHT, width=4)
    elif kind == "sub":
        d.rounded_rectangle([cx-34,cy-4,cx+26,cy+14], 9, fill=WHT)
        d.rectangle([cx-8,cy-16,cx+12,cy-3], fill=WHT)
        d.polygon([(cx+26,cy-2),(cx+36,cy-12),(cx+36,cy+16)], fill=WHT)
        for i in range(4): d.ellipse([cx-26+i*14,cy+2,cx-19+i*14,cy+10], fill=col)
    elif kind == "missile":
        d.polygon([(cx-38,y1-8),(cx+18,y0+12),(cx+38,y0+6),(cx+24,y0+26),(cx-20,y1-4)], fill=WHT)
        d.polygon([(cx-38,y1-8),(cx-50,y1-2),(cx-28,y1-16)], fill=(255,150,60))
        d.ellipse([cx+16,y0+12,cx+26,y0+22], fill=col)

cw, chh, gx, gy = 232, 116, 4, 4
for i, (kicker, head, body, col, kind) in enumerate(CARDS):
    cx0 = 8 + (i % 3) * (cw + gx); cy0 = 302 + (i // 3) * (chh + gy)
    dark_card = ((i % 3) + (i // 3)) % 2 == 0
    box(cx0, cy0, cx0 + cw, cy0 + chh, fill=(34, 42, 54) if dark_card else PAPER,
        outline=(90, 104, 124) if dark_card else (190, 184, 168))
    scene(kind, cx0 + 4, cy0 + 4, cx0 + 76, cy0 + 48, col)
    text(cx0 + 82, cy0 + 5, kicker, B(10), (255, 225, 140) if dark_card else col)
    para(cx0 + 82, cy0 + 19, head, B(13), cw - 88,
         (255, 255, 255) if dark_card else INK, lh=15, max_lines=3)
    para(cx0 + 7, cy0 + 54, body, R(11), cw - 14,
         (222, 230, 240) if dark_card else (45, 48, 54), lh=13, max_lines=4)

# ---------- KPI rail + pinned map, centre-bottom ----------
box(596, 786, 712, 956, fill=(245, 220, 150), outline=GOLD)
for j, (num, lab) in enumerate([("64", "Papua series\ndead"), ("-6,000", "US Nov\npayrolls"),
                                ("6.00%", "RBI repo\nrate"), ("$51,100", "BTC Friday\nsnapshot")]):
    yy = 788 + j * 40
    text(654, yy, num, B(16), (128, 22, 26), "ma")
    for k, ln in enumerate(lab.split("\n")):
        text(654, yy + 20 + k * 11, ln, R(9), (40, 36, 24), "ma")

mx0, my0, mx1, my1 = 8, 786, 590, 956
box(mx0, my0, mx1, my1, fill=(14, 40, 72), outline=GOLD, width=2)
text(mx0 + 10, my0 + 5, "WHERE IT HAPPENED — PINS 1–13 MATCH THE CARDS ABOVE", B(12), (255, 225, 140))
# stylised continents
land = (214, 226, 170)
for poly in [[(36,850),(101,822),(148,838),(134,882),(91,905),(54,890)],
             [(124,892),(158,888),(168,928),(144,950),(126,924)],
             [(216,830),(306,818),(356,842),(326,878),(246,882),(216,862)],
             [(238,884),(296,882),(314,922),(284,948),(248,930)],
             [(364,826),(486,820),(558,846),(526,884),(406,888),(364,862)],
             [(446,896),(526,892),(554,922),(506,944),(456,928)]]:
    d.polygon(poly, fill=land, outline=(120, 155, 110))
PINS = [(356,868,"1"),(498,922,"2"),(284,838,"3"),(288,846,"4"),(318,872,"5"),(238,836,"6"),
        (91,858,"7"),(406,880,"8"),(76,880,"9"),(54,850,"10"),(471,852,"11"),(464,842,"12"),(338,884,"13")]
for px, py, n in PINS:
    d.ellipse([px-10, py-10, px+10, py+10], fill=RED, outline=(255,255,255), width=2)
    text(px, py-7, n, B(10), (255,255,255), "ma")
text(mx0 + 10, my1 - 19, "1 Hormuz CLAIM · 2 Papua · 3 Sarov · 4 Ukraine · 5 Gaza · 6 Transcript · 7 Jobs · 8 RBI · 9 BTC · 10 OpenAI · 11 Yoon · 12 Sub · 13 Saudi", R(8), (220, 232, 245))

# ---------- ALSO right column: 28 short stories ----------
ALSO = [
 "14 OECD lifts global growth to 3.2% in 2026, 3.3% in 2027–28 — OECD·Reuters",
 "15 EU anti-subsidy duties: China tyres 23.89–24.01%, thermal paper 28.8–70.5%, 5 yrs — Reuters·MLex",
 "16 Mercosur leaders meet in Montevideo amid Milei–Lula tension — Reuters·CNA",
 "17 Abby Choi's ex-husband + 2 ex-in-laws jailed for life in Hong Kong — AP·BBC",
 "18 Ethiopia parliament: amended constitution effective 8 Dec — Abay Times/Fana·EBC",
 "19 France/UK lead Paris 'shadow fleet' talks with ~40 countries — Reuters·Le Monde",
 "20 Estonia FM: would close Baltic Sea to Russia if it attacks EU/NATO — RND·DW",
 "21 Kyiv mourning day Friday; power sometimes 700MW of 1,600MW needed — Reuters·SRN",
 "22 Bodies of 4 Syrian officers reach Damascus; died Thursday in Saudi — SANA·MEE",
 "23 Trump: Putin not expected at Florida G20 14–15 Dec — AP·NY Post",
 "24 John Bolton sentencing Fri 09:30 EST; prosecutors seek 5 yrs + $2.25m — Reuters·AP",
 "25 Japan weighs ~¥70tn ($439bn) 5-yr defence budget vs ¥43tn plan — Reuters",
 "26 France to back EU authorisation of Tesla assisted driving — Reuters",
 "27 Six EU public banks plan ≥€500m defence-infrastructure funds — Reuters·Euronext",
 "28 Tesla starts sending assisted-driving upgrade in China — Reuters·CarNewsChina",
 "29 Kioxia files for US listing; buyback up to 25%, ¥2.2tn — Reuters·Morningstar",
 "30 AirAsia carbon surcharge RM2–RM15 from 15 Jan, intl flights — Reuters·AFP",
 "31 Sensex +429.57 (+0.52%) to 83,796.94; Nifty +50.40 to 25,698.90 — HBL·TradeBrains",
 "32 STOXX 600 -0.25% to 654.91 at 08:00 GMT after 6 up sessions — Reuters·Sharecast",
 "33 Brent ~$93, gold ~$3,735/oz in Friday snapshot — Moneycontrol·HBL",
 "34 Verstappen fastest in Abu Dhabi FP1, 1:26.381; Leclerc +0.254 — BBC·F1i",
 "35 Real Madrid extend captain Fede Valverde to 30 June 2031 — Real Madrid·Reuters",
 "36 Andhra chase 204/5, beat Punjab 203/8, reach first SMAT final — IANS",
 "37 KL Rahul replaces Shreyas Iyer as India ODI vice-captain — Reuters·ESPNcricinfo",
 "38 Captain Amarinder Singh quits BJP, returns to Congress — HBL·Devdiscourse",
 "39 Esther Wanja Muthoni back in Kenya with baby after sentence annulled 28 Nov — People Daily",
 "40 M5.3 quake 12:47 UTC Fri, 113km NW of Lata, Solomon Is., 10km deep — USGS",
 "41 Baroda 167/3 chase 162, beat Vidarbha by 7 wickets; final Sunday — Hollywoodbets",
]
box(720, 126, 1016, 956, fill=(18, 66, 66), outline=GOLD)
d.rectangle([720, 126, 1016, 150], fill=(245, 220, 150))
text(730, 131, "ALSO FRIDAY — 28 MORE, SOURCED", B(13), (24, 40, 40))
yy = 154
for item in ALSO:
    lines = wrap(item, R(10), 282)[:2]
    for k, ln in enumerate(lines):
        text(728, yy + k * 11, ln, B(10) if k == 0 and False else R(10), (240, 248, 246))
    yy += 28
    d.line([728, yy - 3, 1008, yy - 3], fill=(52, 110, 110))

# ---------- ticker, bottom ----------
d.rectangle([0, 962, 1024, 1024], fill=(245, 220, 150))
text(12, 969, "TICKER  •  HORMUZ: CLAIM ONLY  •  PAPUA TOLL 64  •  SAROV RADIATION NORMAL  •  PAYROLLS -6,000  •  RBI 6.00%  •  BTC ~$51,100", B(13), (128, 22, 26))
text(12, 990, "Sources on every card. Facts are Friday 4 December 2026 developments; earlier events are dated in the text.  •  THE DAILY SIGNAL", R(12), (40, 36, 24))

img.save(OUT)
print("wrote", OUT, img.size)
