#!/usr/bin/env python3
"""Draw the front page for Thursday, December 3, 2026.

One 1024x1024 PNG, newspaper style, Pillow only, DejaVu fonts only.
Run:  python3 draw_frontpage.py   -> writes entry.png next to this file.
"""

import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (26, 26, 26)
FAINT = (90, 84, 72)
RED = (163, 18, 18)
NAVY = (28, 77, 143)
RULE = (60, 56, 48)
BOX = (255, 252, 244)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


SERIF = "DejaVuSerif-Bold.ttf"
SERIF_R = "DejaVuSerif.ttf"
SANS = "DejaVuSans.ttf"
SANS_B = "DejaVuSans-Bold.ttf"


def wrap(draw, text, fnt, width):
    """Greedy wrap on words, using pixel width."""
    out = []
    for para in text.split("\n"):
        line = ""
        for word in para.split(" "):
            trial = (line + " " + word).strip()
            if draw.textlength(trial, font=fnt) <= width:
                line = trial
            else:
                if line:
                    out.append(line)
                line = word
        if line:
            out.append(line)
    return out


def para(draw, x, y, text, fnt, width, leading, color=INK):
    lines = wrap(draw, text, fnt, width)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=color)
        y += leading
    return y


def rule(draw, x0, y, x1, weight=2, color=RULE):
    draw.line([(x0, y), (x1, y)], fill=color, width=weight)


def headline(draw, x, y, text, fnt, width, leading):
    lines = wrap(draw, text, fnt, width)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=INK)
        y += leading
    return y


def draw_train_panel(draw, x, y, w, h):
    """Simple flat illustration: dusk sky, hills, a red express train."""
    draw.rectangle([x, y, x + w, y + h], fill=(214, 228, 238))
    draw.rectangle([x, y, x + w, y + int(h * 0.62)], fill=(238, 226, 196))
    # sun
    cx, cy, r = x + w - 52, y + 42, 26
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(224, 122, 60))
    # hills
    draw.polygon([(x, y + h), (x, y + h - 46), (x + w * 0.42, y + h - 96),
                  (x + w * 0.78, y + h - 40), (x + w, y + h - 70),
                  (x + w, y + h)], fill=(146, 168, 128))
    # track bed
    ty = y + h - 34
    draw.rectangle([x, ty, x + w, ty + 8], fill=(96, 88, 76))
    # train body
    bx, by = x + 18, ty - 62
    bw, bh = w - 36, 62
    draw.rectangle([bx, by, bx + bw, by + bh], fill=RED)
    draw.rectangle([bx, by, bx + bw, by + 14], fill=(122, 10, 10))
    # windows
    for i in range(5):
        wx = bx + 14 + i * ((bw - 28) // 5)
        draw.rectangle([wx, by + 22, wx + 34, by + 44], fill=(255, 244, 200))
    # nose + wheels
    draw.polygon([(bx + bw, by + 8), (bx + bw + 14, by + 26),
                  (bx + bw, by + bh)], fill=(122, 10, 10))
    for i in range(4):
        wx = bx + 26 + i * ((bw - 52) // 3)
        draw.ellipse([wx, by + bh - 4, wx + 16, by + bh + 12], fill=(40, 38, 34))
    draw.rectangle([x, y + h - 22, x + w, y + h], fill=(52, 48, 40))
    draw.text((x + 10, y + h - 19), "BEIJING  --  TIANJIN  --  PYONGYANG",
              font=font(SANS_B, 13), fill=(255, 255, 255))


def story_cell(draw, x, y, w, kicker, head, body, accent=RED):
    draw.rectangle([x, y, x + 4, y + 8], fill=accent)
    draw.text((x + 12, y), kicker, font=font(SANS_B, 13), fill=accent)
    y = headline(draw, x, y + 22, head, font(SERIF, 21), w, 26)
    y = para(draw, x, y + 4, body, font(SANS, 15), w, 20, color=(52, 48, 40))
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 30  # margin
    rx = W - mx

    # ---- masthead ----
    d.text((W // 2, 26), "THE WORLD TODAY", font=font(SERIF, 66),
           fill=INK, anchor="mt")
    rule(d, mx, 108, rx, 3)
    d.text((W // 2, 116), "Thursday, December 3, 2026  ·  World News in One Page",
           font=font(SANS_B, 18), fill=RED, anchor="mt")
    rule(d, mx, 146, rx, 2)

    # ---- lead story ----
    ly = 162
    d.text((mx, ly), "LEAD STORY  ·  BEIJING", font=font(SANS_B, 14), fill=NAVY)
    head_y = headline(d, mx, ly + 24,
                      "Kim ends China visit,\nheads home by train",
                      font(SERIF, 38), 560, 44)
    lead_body = ("Kim Jong Un ended a three-day state visit to China, "
                 "leaving by special train in the early hours of Thursday. "
                 "In Beijing he met Xi Jinping, and the two leaders agreed "
                 "to jointly defend sovereignty and security.")
    para(d, mx, head_y + 8, lead_body, font(SANS, 18), 560, 24)
    draw_train_panel(d, 620, ly + 24, 374, 190)
    d.text((620, ly + 224), "First state visit to China by a North Korean leader since 1982.",
           font=font(SERIF_R, 12), fill=FAINT)
    rule(d, mx, 406, rx, 2)

    # ---- six stories, 2 columns x 3 rows ----
    col_w = (W - 2 * mx - 24) // 2
    rows = [
        (414, [
            ("UNITED STATES", "Senate passes Epstein files bill",
             "The Senate unanimously passed the Epstein Files Transparency "
             "Act II late on Wednesday, sending it to President Trump to sign. "
             "Victims and state attorneys general could sue the Justice "
             "Department for unredacted files."),
            ("INDIA", "Parliament votes on delimitation bill",
             "The upper house votes today on a bill to raise the Lok Sabha "
             "ceiling to 850 seats and reserve a third of them for women. "
             "The lower house passed it 363-166 on Monday."),
        ]),
        (562, [
            ("UNITED STATES", "California storm toll mounts",
             "Days of rain, floods and mudslides hit Southern California. "
             "Thousand Oaks recorded 10.11 inches in a day; a 72-year-old "
             "man is missing, presumed dead, dozens were rescued, and "
             "mudslide danger remains today."),
            ("PERU", "Candidate shot; vests for rivals",
             "Presidential hopeful Rafael Belaunde was lightly wounded in a "
             "shooting at Cerro Azul on Wednesday. Election authorities said "
             "today they will issue bulletproof vests to candidates."),
        ]),
        (710, [
            ("PAPUA NEW GUINEA", "Parliament rejects Bougainville bid",
             "Parliament voted down a proposal for the independence of "
             "Bougainville, the autonomous region that voted overwhelmingly "
             "for independence in a 2019 referendum."),
            ("CHESS", "World title match: Game 8 today",
             "Gukesh plays White against Javokhir Sindarov in Geneva at "
             "14:00 UTC. Game 7 was drawn on Wednesday; Sindarov leads "
             "the match 4.5-2.5."),
        ]),
    ]
    for y0, cells in rows:
        story_cell(d, mx, y0, col_w, *cells[0])
        story_cell(d, mx + col_w + 24, y0, col_w, *cells[1])
        rule(d, mx, y0 + 138, rx, 1, color=(180, 172, 156))

    # ---- briefs bar ----
    by = 858
    d.rectangle([mx, by, rx, 990], fill=BOX, outline=RULE, width=1)
    d.text((mx + 14, by + 10), "IN BRIEF", font=font(SANS_B, 16), fill=RED)
    rule(d, mx + 14, by + 34, rx - 14, 1)
    briefs_left = [
        "Haiti opens a new public hospital.",
        "Trump authorises military aid to Syria.",
        "UN: Israel may have committed war crimes in Lebanon; Hezbollah too.",
        "Estonia closes all land crossings with Russia.",
    ]
    briefs_right = [
        "Brent crude climbs above $96 a barrel.",
        "Schumer re-elected Senate Democratic leader.",
        "Eisenkot close to forming a new government in Israel.",
    ]
    yy = by + 44
    for b in briefs_left:
        yy = para(d, mx + 14, yy, "•  " + b, font(SANS, 13), 460, 17)
    yy = by + 44
    for b in briefs_right:
        yy = para(d, mx + 498, yy, "•  " + b, font(SANS, 13), 460, 17)

    # ---- footer ----
    d.text((W // 2, 998), "THE WORLD TODAY  ·  Thursday, December 3, 2026",
           font=font(SANS, 12), fill=FAINT, anchor="mt")

    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
