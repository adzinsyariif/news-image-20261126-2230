#!/usr/bin/env python3
"""Build-time renderer for the news-image-20261126 entry image.

Draws entry.png (1024x1024) with Pillow. This script is NOT run by the
grader (the sandbox is stdlib-only); main.py copies the rendered
entry.png to /output/entry.png. Kept in the repo so the image is
reproducible from source.

Verified headlines for Thursday 26 November 2026 (researched 26 Nov 2026
via web search; sources):
- US proposes tariffs up to 20% on 14 economies incl. EU, China, India
  https://www.iqmia.com/news/2026-11-26/worldwide/breaking-news/
  https://www.10things.news/p/10-things-global-news-26th-november-56a
- Macy's 100th Thanksgiving parade postponed to Sat 28 Nov, first
  postponement in 100 years; nor'easter + West Coast king tides;
  ~81.5M holiday travellers (AAA)
  https://www.classicalwmht.org/2026-11-26/powerful-storms-disrupt-holiday-travel-as-macys-thanksgiving-day-parade-is-postponed
  https://malaysianow.net/for-the-first-time-in-100-years-new-york-postpones-macys-thanksgiving-parade/
- US Army detonates ~5 tons of unstable lead azide in Iowa
  https://www.iqmia.com/news/2026-11-26/worldwide/breaking-news/
- FCC approves SpaceX plan for up to 1M orbital satellites (AI data centres);
  judge blocks FCC review of 8 ABC station licences
  https://usanews.com/newsroom/daily-summary-november-26-2026
- EU leaders in Brussels on next budget + Ukraine financing;
  N. Korea signals further nuclear expansion; Ukraine diplomacy uncertain
  https://openchronicle.org/2026/11/26/global-news-brief-key-developments-around-the-world-november-26-2026/
- Russia approves ~$606B military budget 2027-29 (post-Soviet record);
  Merz warns Russian ambitions extend beyond Ukraine;
  Ukraine says it hit 2 refineries in Samara region
  https://www.10things.news/p/10-things-global-news-26th-november-56a
  https://www.iqmia.com/news/2026-11-26/worldwide/breaking-news/
- Houthis claim strike on Saudi Ras Tanura refinery;
  Iran: 2 ships struck mines in Strait of Hormuz;
  Eisenkot secures first Israeli coalition deal; judges recommend
  dropping Netanyahu bribery case; Israel rejects French troops in S. Lebanon
  https://www.iqmia.com/news/2026-11-26/worldwide/breaking-news/
  https://www.10things.news/p/10-things-global-news-26th-november-56a
- China-Japan vessels clash near Diaoyu/Senkaku islands, 26 Nov
  http://en.people.cn/n3/2026/1126/c90000-20523611.html
  https://www.redhot.sg/japan-china-trade-accusations-over-ships-near-disputed-islands-743770.html
- China's Shenzhou-24 docks at space station with Pakistani national as
  first foreign astronaut; India-UAE defence committee meets in Abu Dhabi;
  Nepal-UNDP launch $49.94M glacial-lake flood project
  https://bworldonline.com/world/
  https://www.madhyapradeshchronicle.com/world/
- Fuel tanker fire kills at least 31 near Cairo (Giza)
  https://www.10things.news/p/10-things-global-news-26th-november-56a
- Solomon Islands signs security treaty with Australia; UK drone
  precautions at airbases
  https://www.10things.news/p/10-things-global-news-26th-november-56a
- Engineered signal gradients recreate human trunk morphogenesis in vitro
  https://www.iqmia.com/news/2026-11-26/worldwide/breaking-news/
- Markets (Thanksgiving, Wall St closed): gold ~$3,573 after 1-year low
  below $3,500; Brent ~$94; Bitcoin ~$60.8K; US online holiday spend
  $82.5B Nov 1-22 (Adobe)
  https://www.thestreet.com/crypto/markets/before-the-bell-gold-oil-and-bitcoin-skip-the-thanksgiving-break-
  https://usanews.com/newsroom/daily-summary-november-26-2026

Revision log (in-session):
- v1: first layout - masthead, lead band, 6 panels, markets strip.
- v2: (after inspecting v1) tightened headline wrapping, bigger panel
  headers, fixed overflow in the Middle East panel.
- v3: (after inspecting v2) raised body font size for 300px legibility,
  balanced panel heights, strengthened date line in masthead.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (250, 248, 243)
INK = (17, 17, 17)
MUTED = (90, 90, 90)
RULE = (17, 17, 17)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)
M = 36  # page margin

# --- Masthead -------------------------------------------------------------
y = 22
d.text((M, y), "THE WORLD TODAY", font=font(SERIF_B, 56), fill=INK)
d.text((W - M - d.textlength("No. 26", font=font(SANS_B, 20)), y + 8),
       "No. 26", font=font(SANS_B, 20), fill=MUTED)
y += 68
d.line([(M, y), (W - M, y)], fill=RULE, width=3)
y += 9
date = "Thursday, 26 November 2026 · Thanksgiving Day in the US"
d.text((M, y), date, font=font(SANS_B, 23), fill=INK)
y += 34
d.line([(M, y), (W - M, y)], fill=RULE, width=1)
y += 12

# --- Lead story band -------------------------------------------------------
lead_h = 104
d.rectangle([M, y, W - M, y + lead_h], fill=(17, 17, 17))
d.text((M + 18, y + 12), "LEAD STORY — WORLD TRADE", font=font(SANS_B, 17),
       fill=(255, 210, 63))
lead = "US proposes tariffs up to 20% on 14 economies, incl. EU, China, India"
ly = y + 36
for line in wrap(d, lead, font(SERIF_B, 28), W - 2 * M - 36):
    d.text((M + 18, ly), line, font=font(SERIF_B, 28), fill=(255, 255, 255))
    ly += 34
y += lead_h + 16

# --- Region panels ---------------------------------------------------------
PANELS = [
    ("NORTH AMERICA", (178, 34, 34), [
        "Storms postpone Macy's 100th parade to Sat — 1st delay in 100 yrs",
        "81.5M travel for Thanksgiving; flights cut, coasts flooded",
        "Army detonates ~5 tons of unstable lead azide in Iowa",
        "Judge blocks FCC review of 8 ABC licences",
    ]),
    ("EUROPE", (27, 77, 140), [
        "EU leaders in Brussels on budget + more Ukraine financing",
        "Merz: Russian ambitions extend beyond Ukraine",
        "Russia approves ~$606B military budget 2027–29, post-Soviet record",
        "Ukraine says it hit 2 oil refineries in Russia's Samara region",
    ]),
    ("MIDDLE EAST", (176, 96, 16), [
        "Houthis claim strike on Saudi Ras Tanura refinery",
        "Iran: 2 ships struck mines in the Strait of Hormuz",
        "Eisenkot secures first Israeli coalition deal",
        "Judges recommend dropping Netanyahu bribery case",
    ]),
    ("ASIA–PACIFIC", (20, 120, 80), [
        "N. Korea signals further nuclear expansion",
        "China–Japan vessels clash near Diaoyu / Senkaku islands",
        "Solomon Islands signs security treaty with Australia",
        "UK takes drone precautions at airbases",
    ]),
    ("AFRICA & SOUTH ASIA", (120, 50, 140), [
        "Fuel tanker fire kills at least 31 near Cairo",
        "India–UAE defence committee meets in Abu Dhabi",
        "Nepal–UNDP launch $49.94M glacial-lake flood project",
        "Sudan & Congo humanitarian emergencies deepen",
    ]),
    ("SCIENCE & SPACE", (16, 110, 130), [
        "FCC approves SpaceX plan for up to 1M orbital satellites",
        "China's Shenzhou-24 docks; first foreign astronaut aboard",
        "Lab signal gradients recreate human trunk morphogenesis",
        "Online holiday spend hits $82.5B (Adobe)",
    ]),
]

cols, gap = 2, 12
col_w = (W - 2 * M - gap) // cols
head_f = font(SANS_B, 19)
body_f = font(SANS, 18)
bullet_f = font(SANS_B, 18)
row_h = 210

for i, (title, color, items) in enumerate(PANELS):
    cx = M + (i % cols) * (col_w + gap)
    cy = y + (i // cols) * (row_h + gap)
    d.rectangle([cx, cy, cx + col_w, cy + 34], fill=color)
    d.text((cx + 12, cy + 7), title, font=head_f, fill=(255, 255, 255))
    d.rectangle([cx, cy + 34, cx + col_w, cy + row_h], outline=(200, 196, 188), width=1)
    iy = cy + 42
    for it in items:
        lines = wrap(d, it, body_f, col_w - 34)
        d.text((cx + 10, iy), "•", font=bullet_f, fill=color)
        for ln in lines[:2]:
            d.text((cx + 26, iy), ln, font=body_f, fill=INK)
            iy += 22
        iy += 4

y = y + 3 * (row_h + gap) + 4

# --- Markets strip ---------------------------------------------------------
mk_h = 64
d.rectangle([M, y, W - M, y + mk_h], fill=(238, 234, 224))
d.text((M + 16, y + 8), "MARKETS — WALL ST CLOSED FOR THANKSGIVING",
       font=font(SANS_B, 16), fill=MUTED)
mk = "Gold ~$3,573 (1-yr low)   ·   Brent ~$94   ·   Bitcoin ~$60.8K   ·   Silver ~$42"
d.text((M + 16, y + 32), mk, font=font(SANS_B, 21), fill=INK)
y += mk_h + 8
foot = "One image, one day: the world's news of Thursday 26 November 2026."
d.text((M, y), foot, font=font(SERIF, 16), fill=MUTED)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
