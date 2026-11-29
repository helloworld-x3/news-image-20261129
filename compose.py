#!/usr/bin/env python3
"""Compose the 29 November 2026 news card: 1024x1024, 2x2 photo grid."""
import glob
from PIL import Image, ImageDraw, ImageFont

W = 1024
PAPER = (248, 244, 236)
INK = (26, 23, 19)
RED = (157, 44, 32)
MUTED = (107, 98, 87)
HAIR = (201, 192, 174)

def font(patterns, size):
    for pat in patterns:
        hits = sorted(glob.glob(pat))
        if hits:
            return ImageFont.truetype(hits[0], size)
    return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf", size)

F_KICKER = font(["/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"], 19)
F_TITLE  = font(["/usr/share/fonts/truetype/noto/NotoSerifDisplay-Bold.ttf",
                 "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"], 47)
F_DATE   = font(["/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"], 17)
F_TAG    = font(["/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"], 14)
F_HEAD   = font(["/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"], 23)
F_SUM    = font(["/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"], 15)
F_CAP    = font(["/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"], 12)
F_FOOT   = font(["/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"], 13)

def spaced(draw, xy, text, fnt, fill, tracking=3):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += draw.textlength(ch, font=fnt) + tracking
    return x

def wrap(draw, text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def cover(img, w, h):
    img = img.convert("RGB")
    s = max(w / img.width, h / img.height)
    img = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
    x = (img.width - w) // 2; y = (img.height - h) // 2
    return img.crop((x, y, x + w, y + h))

STORIES = [
    dict(tag="SPAIN", photo="photos/madrid-congreso.jpg",
         caption="Congress of Deputies, Madrid",
         head="Spain votes in snap election that may end Socialist rule",
         summ="Spaniards voted in a snap general election called by Socialist prime "
              "minister Pedro Sánchez after a term of parliamentary paralysis. Polls "
              "pointed to a right-wing coalition, with the Canary Islands migration "
              "emergency hanging over the campaign."),
    dict(tag="SAUDI ARABIA", photo="photos/pakistan-parade.jpg",
         caption="Pakistan Day parade, Islamabad (file photo)",
         head="Pakistan sends troops to Saudi Arabia under defence pact",
         summ="Pakistan's army said it sent troops to the kingdom a day after a Mecca "
              "Alliance for Defence meeting in Islamabad, under a joint defence pact "
              "signed in August as Houthi attacks on Saudi Arabia mounted."),
    dict(tag="PHILIPPINES", photo="photos/philippines-coastguard.jpg",
         caption="Philippine Coast Guard in training (file photo)",
         head="Philippines challenges Chinese survey vessel",
         summ="Manila accused Beijing of illegal marine research inside its exclusive "
              "economic zone, after a coast guard aircraft challenged the survey "
              "vessel Tan Suo Er Hao off Ilocos Norte. The ship ignored repeated "
              "radio calls."),
    dict(tag="NORTH KOREA", photo="photos/friendship-bridge.jpg",
         caption="The Sino-Korean Friendship Bridge, Dandong",
         head="Kim may visit China for a summit with Xi",
         summ="South Korea's president said a North Korea–China summit was hard to "
              "predict but desirable, after reports Kim Jong Un may travel to China "
              "in early December. A hotel by the Friendship Bridge has stopped "
              "taking bookings — a familiar signal."),
]

img = Image.new("RGB", (W, W), PAPER)
d = ImageDraw.Draw(img)
M = 40; CW = W - 2 * M

spaced(d, (M, 34), "THE WORLD IN ONE IMAGE", F_KICKER, RED, 4)
d.text((M, 62), "Sunday's news, in a single frame", font=F_TITLE, fill=INK)
date = "SUNDAY · 29 NOVEMBER 2026"
d.text((W - M - d.textlength(date, font=F_DATE), 122), date, font=F_DATE, fill=MUTED)
d.line([(M, 148), (W - M, 148)], fill=INK, width=3)
d.line([(M, 153), (W - M, 153)], fill=INK, width=1)

GX, GY = 28, 26
CELLW = (CW - GX) // 2
PH = 200
grid_y = 176
for i, s in enumerate(STORIES):
    cx = M + (i % 2) * (CELLW + GX)
    cy = grid_y + (i // 2) * (PH + 22 + 8 + 56 + 6 + 88 + GY)
    ph = cover(Image.open(s["photo"]), CELLW, PH)
    img.paste(ph, (cx, cy))
    y = cy + PH + 6
    d.text((cx, y), s["caption"], font=F_CAP, fill=MUTED); y += 22
    tw = d.textlength(s["tag"], font=F_TAG)
    d.text((cx, y + 2), s["tag"], font=F_TAG, fill=RED)
    hl = wrap(d, s["head"], F_HEAD, CELLW - tw - 12)
    for j, ln in enumerate(hl[:2]):
        d.text((cx + tw + 12, y + j * 27), ln, font=F_HEAD, fill=INK)
    y += 56
    for ln in wrap(d, s["summ"], F_SUM, CELLW)[:4]:
        d.text((cx, y), ln, font=F_SUM, fill=INK); y += 22

foot_y = W - 44
d.line([(M, foot_y - 10), (W - M, foot_y - 10)], fill=HAIR, width=1)
d.text((M, foot_y), "Sources: Reuters    Photos: Wikimedia Commons — credits in SOURCES.md",
       font=F_FOOT, fill=MUTED)

img.save("entry.png", optimize=True)
print("saved entry.png")
