#!/usr/bin/env python3
"""Generate the 3 December 2026 world-news image (1024x1024, PIL only).

A newspaper front page: masthead + date, one lead story with a small
skyline illustration, then seven more stories in a grid. Every story was
first reported on 3 December 2026 (Reuters / AFP / AP, checked that day).
Deterministic: same bytes every run (no timestamps, no randomness).
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 232)
INK = (26, 26, 26)
DIM = (90, 84, 70)
RED = (179, 38, 30)
GOLD = (232, 160, 32)
SKY = (43, 43, 43)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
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

def draw_lines(draw, lines, fnt, x, y, fill, spacing=4, align="left", width=None):
    for line in lines:
        if align == "center":
            lx = x + (width - draw.textlength(line, font=fnt)) / 2 if width else x
        else:
            lx = x
        draw.text((lx, y), line, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# --- frame: double border ---
d.rectangle([14, 14, W - 15, H - 15], outline=INK, width=3)
d.rectangle([22, 22, W - 23, H - 23], outline=INK, width=1)

# --- masthead ---
y = 34
draw_lines(d, ["THE WORLD TODAY"], font(SERIF, 62), 0, y, INK, align="center", width=W)
y = 108
d.line([60, y, W - 60, y], fill=INK, width=2)
y += 10
draw_lines(d, ["T H U R S D A Y ,   3   D E C E M B E R   2 0 2 6"], font(SANS_B, 25), 0, y, RED, align="center", width=W)
y += 40
d.line([60, y, W - 60, y], fill=INK, width=2)
d.line([60, y + 4, W - 60, y + 4], fill=INK, width=1)

# --- lead story: Ukraine ---
y = 172
d.rectangle([60, y, 60 + 132, y + 30], fill=RED)
d.text((60 + 66, y + 4), "UKRAINE", font=font(SANS_B, 18), fill=(255, 255, 255), anchor="mt")
lead_head = "Russian strikes kill at least 24; German embassy in Kyiv damaged"
lines = wrap(d, lead_head, font(SERIF, 40), 904)
y = draw_lines(d, lines, font(SERIF, 40), 60, y + 42, INK, spacing=2)
y += 4
lead_deck = "Moscow's barrage hits the capital; Berlin condemns the damage."
lines = wrap(d, lead_deck, font(SANS, 21), 904)
y = draw_lines(d, lines, font(SANS, 21), 60, y, DIM, spacing=2)

# small skyline illustration under the lead (dark silhouettes + one burst)
sky_y = 330
d.rectangle([60, sky_y, W - 60, sky_y + 64], fill=(232, 228, 214))
buildings = [(60, 44), (120, 58), (180, 36), (235, 52), (300, 30), (355, 56),
             (420, 40), (480, 60), (545, 34), (610, 54), (675, 38), (740, 58),
             (800, 42), (860, 56), (920, 36)]
for bx, bh in buildings:
    d.rectangle([bx, sky_y + 64 - bh, bx + 52, sky_y + 64], fill=SKY)
# burst over the skyline
cx, cy = 700, sky_y + 26
for ang in range(0, 360, 30):
    import math
    r1, r2 = 10, 26
    x1 = cx + r1 * math.cos(math.radians(ang))
    y1 = cy + r1 * math.sin(math.radians(ang))
    x2 = cx + r2 * math.cos(math.radians(ang))
    y2 = cy + r2 * math.sin(math.radians(ang))
    d.line([x1, y1, x2, y2], fill=GOLD, width=4)
d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=(255, 200, 60))
d.line([60, sky_y + 64, W - 60, sky_y + 64], fill=INK, width=2)

# --- grid: six stories, 2 cols x 3 rows ---
stories = [
    ("NATO", (31, 78, 140), "NATO allies split over shooting down Russian missiles",
     "Poland pushes a tougher line; others fear escalation."),
    ("CHINA", (0, 110, 110), "Kim Jong Un feted in Beijing",
     "A warm welcome as Russia\u2013US tensions rise."),
    ("GERMANY", (40, 60, 120), "Berlin plans \u20ac6.7bn space-defence package",
     "Satellites and shields top the new military wish list."),
    ("TECH", (110, 50, 140), "Nvidia chief grilled in Congress over AI chips reaching China",
     "Jensen Huang faces questions on Capitol Hill."),
    ("WEST BANK", (170, 90, 20), "Israel demolishes six settler outposts in rare crackdown",
     "A rare move against unauthorised settlements."),
    ("SYRIA", (30, 120, 60), "Trump approves US military aid for Syria",
     "Washington opens a new channel to Damascus."),
]
col_w = 442
row_h = 148
gx, gy = 60, 414
for i, (tag, color, head, deck) in enumerate(stories):
    cx0 = gx + (i % 2) * (col_w + 20)
    cy0 = gy + (i // 2) * row_h
    d.rectangle([cx0, cy0, cx0 + 108, cy0 + 26], fill=color)
    d.text((cx0 + 54, cy0 + 3), tag, font=font(SANS_B, 15), fill=(255, 255, 255), anchor="mt")
    hl = wrap(d, head, font(SANS_B, 24), col_w)
    yy = draw_lines(d, hl[:2], font(SANS_B, 24), cx0, cy0 + 34, INK, spacing=1)
    dl = wrap(d, deck, font(SANS, 18), col_w)
    draw_lines(d, dl[:2], font(SANS, 18), cx0, yy + 2, DIM, spacing=1)
    if i % 2 == 0:
        d.line([cx0 + col_w + 10, cy0 + 4, cx0 + col_w + 10, cy0 + row_h - 12], fill=(200, 192, 172), width=1)
    if i < 4:
        d.line([cx0, cy0 + row_h - 8, cx0 + col_w, cy0 + row_h - 8], fill=(200, 192, 172), width=1)

# --- bottom strip: US courts ---
by = gy + 3 * row_h + 6
d.line([60, by, W - 60, by], fill=INK, width=2)
by += 12
d.rectangle([60, by, 60 + 148, by + 26], fill=(120, 70, 40))
d.text((60 + 74, by + 3), "US COURTS", font=font(SANS_B, 15), fill=(255, 255, 255), anchor="mt")
d.text((228, by - 2), "Judge approves $35m Epstein estate settlement",
       font=font(SANS_B, 24), fill=INK)
d.text((228, by + 28), "Victims' fund cleared by a US court.",
       font=font(SANS, 18), fill=DIM)

# --- footer ---
fy = 962
d.line([60, fy, W - 60, fy], fill=INK, width=1)
d.text((W / 2, fy + 10),
       "All stories first reported on 3 December 2026  \u00b7  Sources: Reuters, AFP, AP",
       font=font(SANS, 16), fill=DIM, anchor="mt")

img.save("entry.png", "PNG")
print("wrote entry.png", img.size)
