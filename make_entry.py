# Generator for news-image-20261204 entry.png (original implementation).
# Draws a 1024x1024 editorial broadsheet: 32 verified stories of Friday 4 Dec 2026.
# Run: python3 gen_entry.py <out.png>
import sys, math
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (10, 17, 32)
PANEL = (19, 30, 52)
PANEL2 = (16, 25, 44)
LINE = (43, 63, 96)
WHITE = (245, 248, 255)
MUTE = (159, 181, 214)
GOLD = (255, 201, 77)
RED = (255, 92, 92)
TEAL = (45, 226, 196)
ORANGE = (255, 150, 60)
PURPLE = (160, 140, 255)
BLUE = (100, 170, 255)
GREEN = (120, 230, 150)
PINK = (255, 130, 180)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def f(path, size): return ImageFont.truetype(path, int(size))

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

def tw(text, font):
    b = d.textbbox((0, 0), text, font=font)
    return b[2] - b[0]

def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if tw(t, font) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def card(x, y, w, h, accent):
    d.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=PANEL, outline=LINE, width=1)
    d.rounded_rectangle([x, y, x + 6, y + h], radius=3, fill=accent)

def icon(kind, cx, cy, s, col):
    if kind == "jet":
        d.polygon([(cx - s, cy + s * .5), (cx + s, cy - s * .6), (cx + s * .25, cy + s * .55), (cx - s * .1, cy + s * .2)], fill=col)
    elif kind == "candle":
        d.rectangle([cx - s * .3, cy, cx + s * .3, cy + s], fill=col)
        d.ellipse([cx - s * .22, cy - s * .8, cx + s * .22, cy - s * .05], fill=GOLD)
    elif kind == "flame":
        d.polygon([(cx, cy - s), (cx + s * .7, cy + s * .3), (cx + s * .4, cy + s), (cx - s * .4, cy + s), (cx - s * .7, cy + s * .3)], fill=col)
        d.polygon([(cx, cy - s * .3), (cx + s * .3, cy + s * .5), (cx, cy + s * .85), (cx - s * .3, cy + s * .5)], fill=GOLD)
    elif kind == "atom":
        d.ellipse([cx - s * .18, cy - s * .18, cx + s * .18, cy + s * .18], fill=col)
        for a in (0, 60, 120):
            pts = []
            for t in range(0, 360, 12):
                r = math.radians(t); A = math.radians(a)
                ex, ey = s * math.cos(r), s * .38 * math.sin(r)
                pts.append((cx + ex * math.cos(A) - ey * math.sin(A), cy + ex * math.sin(A) + ey * math.cos(A)))
            d.line(pts + [pts[0]], fill=col, width=2)
    elif kind == "shield":
        d.polygon([(cx, cy - s), (cx + s * .8, cy - s * .6), (cx + s * .8, cy + s * .3), (cx, cy + s), (cx - s * .8, cy + s * .3), (cx - s * .8, cy - s * .6)], outline=col, width=3)
        d.line([(cx - s * .35, cy), (cx - s * .05, cy + s * .35), (cx + s * .4, cy - s * .3)], fill=col, width=3)
    elif kind == "chart":
        d.line([(cx - s, cy - s * .6), (cx - s * .3, cy - s * .1), (cx + s * .2, cy - s * .4), (cx + s, cy + s * .7)], fill=col, width=3)
        d.polygon([(cx + s, cy + s * .7), (cx + s * .45, cy + s * .65), (cx + s * .8, cy + s * .2)], fill=col)
    elif kind == "ship":
        d.polygon([(cx - s, cy + s * .3), (cx + s, cy + s * .3), (cx + s * .6, cy + s * .8), (cx - s * .6, cy + s * .8)], fill=col)
        d.rectangle([cx - s * .5, cy - s * .2, cx + s * .3, cy + s * .3], fill=col)
    elif kind == "pct":
        d.line([(cx + s * .7, cy - s), (cx - s * .7, cy + s)], fill=col, width=3)
        d.ellipse([cx - s * .9, cy - s, cx - s * .3, cy - s * .4], outline=col, width=3)
        d.ellipse([cx + s * .3, cy + s * .4, cx + s * .9, cy + s], outline=col, width=3)

# ---------- masthead ----------
d.rectangle([36, 26, 988, 32], fill=RED)
d.text((36, 42), "THE WORLD IN ONE DAY", font=f(FB, 44), fill=WHITE)
badge = "32 STORIES - 6 CONTINENTS"
bf = f(FB, 17)
bw = tw(badge, bf) + 24
d.rounded_rectangle([988 - bw, 46, 988, 82], radius=8, outline=LINE, width=1)
d.text((988 - bw + 12, 54), badge, font=bf, fill=WHITE)
d.text((36, 96), "FRIDAY  -  4 DECEMBER 2026", font=f(FB, 30), fill=GOLD)
d.text((36, 134), "Every story first reported on this one day - checked, sourced, no speculation shown as fact.", font=f(FR, 15), fill=MUTE)

# ---------- heroes ----------
heroes = [
    ("MIDDLE EAST - HORMUZ", RED, "jet", "US F-16 goes down near Hormuz", "Pilot rescued by drone boat; cause under investigation (CENTCOM)"),
    ("EUROPE - KYIV", BLUE, "candle", "Kyiv mourns 13 killed in strikes", "Day of mourning for 2-3 Dec attacks; prosecutor counts 14"),
    ("ASIA - PAPUA", ORANGE, "flame", "Papua unrest toll rises to 62", "69 injured - 11,111 displaced after dormitory arson"),
]
hx, hy, hw, hh, gap = 36, 166, 304, 128, 12
for i, (tag, col, ic, head, sub) in enumerate(heroes):
    x = hx + i * (hw + gap)
    card(x, hy, hw, hh, col)
    icon(ic, x + 34, hy + 62, 20, col)
    d.text((x + 66, hy + 12), tag, font=f(FB, 13), fill=col)
    yy = hy + 32
    for ln in wrap(head, f(FB, 21), hw - 80):
        d.text((x + 66, yy), ln, font=f(FB, 21), fill=WHITE); yy += 25
    for ln in wrap(sub, f(FR, 12), hw - 80):
        d.text((x + 66, yy + 2), ln, font=f(FR, 12), fill=MUTE); yy += 16

# ---------- tier 2 ----------
tier2 = [
    ("RUSSIA", RED, "atom", "Sarov nuclear centre blast kills 5", "Powder charge; no radiation leaked, officials say"),
    ("GAZA", TEAL, "shield", "Gaza force: 500 troops in 60 days", "Pilot starts in Rafah; Board of Peace: 30-60 days"),
    ("USA - JOBS", GOLD, "chart", "US sheds 6,000 jobs in November", "Expected +90,000; jobless rate 4.0% before Fed"),
    ("MARKETS - AI", PURPLE, "chart", "AI-stock rout: KOSPI -5.0%", "Nvidia -7.8% as OpenAI sales report hits chips"),
    ("HORMUZ", PINK, "ship", "Iran: 3 tankers hit mines - claim", "IRGC claim, ships unnamed; not independently verified"),
    ("INDIA", GREEN, "pct", "RBI surprises: rate up to 6.00%", "+50bp in 5-1 vote as inflation runs hot"),
]
tx, ty, twd, th = 36, 306, 464, 82
for i, (tag, col, ic, head, sub) in enumerate(tier2):
    x = tx + (i % 2) * (twd + 12); y = ty + (i // 2) * (th + 10)
    card(x, y, twd, th, col)
    icon(ic, x + 30, y + 41, 15, col)
    d.text((x + 58, y + 9), tag, font=f(FB, 12), fill=col)
    d.text((x + 58, y + 27), head, font=f(FB, 17), fill=WHITE)
    d.text((x + 58, y + 52), sub, font=f(FR, 12), fill=MUTE)

# ---------- briefs ----------
d.text((36, 578), "THE REST OF THE DAY - 23 MORE, EVERY CONTINENT", font=f(FB, 15), fill=GOLD)
briefs = [
    ("YEMEN/SAUDI", "Houthi strike kills Syria navy chief +3 at Saudi base"),
    ("LONDON/PARIS", "Kremlin transcript denounced as fake by UK and France"),
    ("EUROPE", "EU sends €1.8bn more for Ukraine air defence"),
    ("UKRAINE", "Kyiv: Russia lost record 68,104 in Nov for <20 sq km"),
    ("BEIRUT", "Attack wounds 3 Lebanese soldiers; Hezbollah blocks roads"),
    ("BAGHDAD", "Tens of thousands answer Sadr prayer vs corruption"),
    ("SEOUL", "Yoon drone-case sentence cut 30 to 23 years"),
    ("MANILA", "Sara Duterte testifies in impeachment trial"),
    ("MYANMAR", "Monks march against ICJ Rohingya genocide ruling"),
    ("THE GAMBIA", "Voters to cast marbles Saturday; Barrow seeks 3rd term"),
    ("PNG", "Parliament 81-25 says no to Bougainville independence"),
    ("FRANCE", "6 human-zoo victims sent home after 134 years"),
    ("SYDNEY", "39°C heatwave, west over 40°C; total fire bans"),
    ("KAMCHATKA", "Shiveluch erupts: ash 10 km, red aviation alert"),
    ("TUNISIA", "Migrant boat sinks: at least 23 dead, 4 children"),
    ("VENEZUELA", "Edmundo Gonzalez returns home from exile"),
    ("CUBA", "Leaflets over Havana demand free elections; US denies role"),
    ("DR CONGO", "Rebels take Luvungi, advance toward Uvira"),
    ("ITALY", "24-hour general strike halts trains, flights, schools"),
    ("USA", "Bolton sentenced to 6 months in classified-info case"),
    ("USA", "Trump defends Nvidia chief Huang after Senate grilling"),
    ("KOREA/CHINA", "Kim Jong Un returns home from China state visit"),
    ("UN", "Nuclear nations urged: keep weapons under human control"),
]
bx, by, bwd, bh = 36, 602, 464, 30
for i, (tag, txt) in enumerate(briefs):
    x = bx + (i % 2) * (bwd + 12); y = by + (i // 2) * bh
    d.rounded_rectangle([x, y, x + bwd, y + bh - 4], radius=6, fill=PANEL2, outline=LINE, width=1)
    d.text((x + 10, y + 6), tag, font=f(FB, 10), fill=GOLD)
    tagw = tw(tag, f(FB, 10)) + 18
    d.text((x + tagw, y + 5), txt, font=f(FB, 11), fill=WHITE)

# ---------- footer ----------
fy = 962
d.line([(36, fy), (988, fy)], fill=LINE, width=1)
d.text((36, fy + 8), "DATE CHECK: all 32 first reported Fri 4 Dec 2026 (any time zone) - Claims labelled as claims", font=f(FB, 12), fill=WHITE)
d.text((36, fy + 28), "Sources: Reuters - AP - BBC - Al Jazeera - CNN/WSJ - CENTCOM - VAAC Tokyo - Just Security", font=f(FR, 11), fill=MUTE)
d.text((988 - tw("4 DEC 2026", f(FB, 15)), fy + 12), "4 DEC 2026", font=f(FB, 15), fill=GOLD)

out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
img.save(out, "PNG", optimize=True)
print("wrote", out, img.size)
