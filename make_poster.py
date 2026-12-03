#!/usr/bin/env python3
"""Draw the entry poster for make.fun's news-image-20261203 bounty.

"The World Today" — a broadsheet front page summing up the world news of
Thursday 3 December 2026 in one 1024x1024 image. Rendered with Pillow at
build time; the shipped entry.png is what main.py copies to /output.

Stories (all reported on 3 December 2026; sources in PREP-LOG.md):
  1. NATO ministers in Brussels split over downing Russian missiles;
     Rubio warns the Ukraine war could spread; strikes hit Kyiv.
  2. Xi Jinping vows "steadfast support" as Kim Jong Un ends the first
     state visit by a North Korean leader to China since 1982.
  3. ESA's Gaia releases its definitive Milky Way map (DR4).
  4. UAE withdraws from the Sudan peace Quad.
  5. Record El Nino storm floods Southern California; emergency declared.

Layout v2: every headline line is fitted to its column width, blurbs are
kept short, and the whole page is budgeted to end above y=1000.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W = H = 1024
PAPER = (248, 244, 234)
INK = (20, 18, 14)
SOFT = (74, 68, 56)
RED = (178, 32, 44)
NAVY = (16, 28, 54)
SLATE = (52, 74, 94)

F = "/usr/share/fonts/truetype/noto/"
SERIF_BLACK = F + "NotoSerifDisplay-Black.ttf"
SERIF_XBOLD = F + "NotoSerifDisplay-ExtraBold.ttf"
SERIF_REG = F + "NotoSerif-Regular.ttf"
SERIF_IT = F + "NotoSerif-Italic.ttf"
SANS_XBOLD = F + "NotoSansDisplay-ExtraBold.ttf"
SANS_BOLD = F + "NotoSansDisplay-Bold.ttf"
SANS_SEMI = F + "NotoSans-SemiBold.ttf"
COND_XBOLD = F + "NotoSansDisplay-CondensedExtraBold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def fit(draw, text, path, max_w, start, min_size=10):
    """Largest size <= start at which text fits max_w."""
    size = start
    while size > min_size:
        f = font(path, size)
        if draw.textlength(text, font=f) <= max_w:
            return f
        size -= 2
    return font(path, min_size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap by measured width."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def star(draw, cx, cy, r, fill):
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rad = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    draw.polygon(pts, fill=fill)


def icon_flags(draw, x, y):
    """China + North Korea flags side by side (simplified)."""
    w, h = 62, 44
    draw.rectangle([x, y, x + w, y + h], fill=(222, 41, 16))
    star(draw, x + 13, y + 12, 8, (255, 222, 0))
    for dx, dy in [(24, 6), (27, 13), (27, 21), (24, 28)]:
        star(draw, x + dx, y + dy, 3, (255, 222, 0))
    x2 = x + w + 8
    draw.rectangle([x2, y, x2 + w, y + h], fill=(255, 255, 255), outline=(180, 180, 180))
    draw.rectangle([x2, y, x2 + w, y + 7], fill=(2, 66, 150))
    draw.rectangle([x2, y + h - 7, x2 + w, y + h], fill=(2, 66, 150))
    draw.rectangle([x2, y + 11, x2 + w, y + h - 11], fill=(215, 30, 45))
    draw.ellipse([x2 + 8, y + 10, x2 + 32, y + 34], fill=(255, 255, 255))
    star(draw, x2 + 20, y + 22, 9, (215, 30, 45))


def icon_galaxy(draw, x, y):
    """Spiral galaxy of dots on a navy chip."""
    w, h = 132, 64
    draw.rounded_rectangle([x, y, x + w, y + h], 8, fill=NAVY)
    cx, cy = x + w / 2, y + h / 2
    for arm in range(2):
        base = arm * math.pi
        for i in range(26):
            t = i / 25.0
            ang = base + t * 3.6
            r = 4 + t * 26
            px, py = cx + r * math.cos(ang) * 1.55, cy + r * math.sin(ang) * 0.72
            s = 2.6 - t * 1.5
            col = (255, 236, 190) if i % 3 else (170, 200, 255)
            draw.ellipse([px - s, py - s, px + s, py + s], fill=col)
    draw.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=(255, 250, 230))
    for sx, sy in [(14, 10), (116, 8), (122, 50), (10, 52)]:
        draw.ellipse([x + sx - 1.4, y + sy - 1.4, x + sx + 1.4, y + sy + 1.4], fill=(255, 255, 255))


def icon_quad(draw, x, y):
    """Four squares; one has walked away — a member leaves the group."""
    s, g = 26, 6
    draw.rectangle([x, y, x + s, y + s], fill=INK)
    draw.rectangle([x + s + g, y, x + 2 * s + g, y + s], fill=INK)
    draw.rectangle([x, y + s + g, x + s, y + 2 * s + g], fill=INK)
    ox, oy = x + s + g + 12, y + s + g + 10
    draw.rectangle([ox, oy, ox + s, oy + s], outline=RED, width=4)


def icon_storm(draw, x, y):
    """Cloud, rain and a wave on a slate chip."""
    w, h = 132, 64
    draw.rounded_rectangle([x, y, x + w, y + h], 8, fill=SLATE)
    cx, cy = x + w / 2, y + 20
    cloud = (238, 242, 246)
    draw.ellipse([cx - 34, cy - 12, cx - 2, cy + 14], fill=cloud)
    draw.ellipse([cx - 14, cy - 20, cx + 24, cy + 14], fill=cloud)
    draw.ellipse([cx + 8, cy - 10, cx + 36, cy + 14], fill=cloud)
    draw.rectangle([cx - 34, cy + 4, cx + 36, cy + 14], fill=cloud)
    for i, dx in enumerate([-24, -8, 8, 24]):
        yy = y + 40 + (i % 2) * 3
        draw.line([cx + dx, yy, cx + dx - 5, yy + 10], fill=(140, 200, 245), width=4)
    pts = []
    for i in range(41):
        px = x + 10 + i * (w - 20) / 40
        py = y + h - 7 + 3.2 * math.sin(i / 40 * math.pi * 3)
        pts.append((px, py))
    draw.line(pts, fill=(140, 200, 245), width=3)


def headlines(draw, x, y, w, lines, max_size):
    """Condensed-bold headlines, each line fitted to the column."""
    cy = y
    for line in lines:
        f = fit(draw, line, COND_XBOLD, w, max_size, min_size=20)
        draw.text((x, cy), line, font=f, fill=INK)
        cy += int(f.size * 1.05)
    return cy


def blurb(draw, x, y, w, text, size):
    f = font(SERIF_REG, size)
    cy = y
    for line in wrap(draw, text, f, w):
        draw.text((x, cy), line, font=f, fill=SOFT)
        cy += int(size * 1.32)
    return cy


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 46
    CW = W - 2 * M
    colw = (CW - 36) // 2
    x2 = M + colw + 36

    # Outer frame: double rule, like a newspaper plate.
    d.rectangle([14, 14, W - 14, H - 14], outline=INK, width=3)
    d.rectangle([22, 22, W - 22, H - 22], outline=INK, width=1)

    # Masthead
    mf = fit(d, "THE WORLD TODAY", SERIF_BLACK, CW, 96)
    tw = d.textlength("THE WORLD TODAY", font=mf)
    d.text(((W - tw) / 2, 24), "THE WORLD TODAY", font=mf, fill=INK)

    # Dateline bar
    y = 130
    d.line([M, y, W - M, y], fill=INK, width=5)
    date = "THURSDAY · 3 DECEMBER 2026"
    df = fit(d, date, SANS_XBOLD, CW, 42)
    tw = d.textlength(date, font=df)
    d.text(((W - tw) / 2, y + 10), date, font=df, fill=RED)
    y += 64
    d.line([M, y, W - M, y], fill=INK, width=2)

    # Lead story — NATO
    y += 16
    kf = font(SANS_BOLD, 26)
    chip_w = d.textlength("EUROPE · BRUSSELS", font=kf) + 28
    d.rectangle([M, y, M + chip_w, y + 40], fill=RED)
    d.text((M + 14, y + 6), "EUROPE · BRUSSELS", font=kf, fill=(255, 255, 255))
    tag = "THE LEAD STORY"
    tf = font(SANS_SEMI, 24)
    d.text((W - M - d.textlength(tag, font=tf), y + 8), tag, font=tf, fill=SOFT)
    y += 40
    hf = fit(d, "NATO SPLIT OVER DOWNING", SERIF_BLACK, CW, 56)
    for line in ["NATO SPLIT OVER DOWNING", "RUSSIAN MISSILES"]:
        d.text((M, y), line, font=hf, fill=INK)
        y += int(hf.size * 1.06)
    y += 2
    y = blurb(d, M, y, CW,
              "The Brussels meeting ends with no consensus on Poland's call to shoot down "
              "Russian missiles over Ukraine. US Secretary of State Marco Rubio warns the "
              "war could spread — as strikes on Kyiv damage the German embassy.", 23)
    y += 8
    d.line([M, y, W - M, y], fill=INK, width=4)
    d.line([M, y + 7, W - M, y + 7], fill=INK, width=1)
    y += 14

    # Row 2 — Xi/Kim | Gaia (icon + kicker, 2-line headlines, 3-line blurbs)
    row2_y = y
    for x, kick, icon in [(M, "ASIA · BEIJING", icon_flags), (x2, "SCIENCE · SPACE", icon_galaxy)]:
        icon(d, x, row2_y)
        d.text((x + 148, row2_y + 8), kick, font=font(SANS_BOLD, 25), fill=RED)
    y = row2_y + 66
    end_a = headlines(d, M, y, colw, ["XI VOWS 'STEADFAST SUPPORT'", "AS KIM ENDS HISTORIC VISIT"], 36)
    end_b = headlines(d, x2, y, colw, ["GAIA UNVEILS THE DEFINITIVE", "MAP OF THE MILKY WAY"], 36)
    y = max(end_a, end_b) + 2
    end_a = blurb(d, M, y, colw,
                  "Kim Jong Un closes the first state visit by a North Korean leader to "
                  "China since 1982, pledging deeper cooperation with Xi Jinping.", 21)
    end_b = blurb(d, x2, y, colw,
                  "Europe's retired star-mapper releases its full harvest: 2.8 billion "
                  "objects in 3D, thousands of candidate worlds, 23 new black holes.", 21)
    y = max(end_a, end_b) + 6
    d.line([M, y, W - M, y], fill=INK, width=2)
    y += 10

    # Row 3 — Sudan | California (icon + kicker, 2-line headlines, short blurbs)
    row3_y = y
    for x, kick, icon in [(M, "AFRICA · DIPLOMACY", icon_quad), (x2, "AMERICAS · WEATHER", icon_storm)]:
        icon(d, x, row3_y)
        d.text((x + 148, row3_y + 8), kick, font=font(SANS_BOLD, 25), fill=RED)
    y = row3_y + 66
    end_c = headlines(d, M, y, colw, ["UAE QUITS SUDAN PEACE QUAD"], 36)
    end_e = headlines(d, x2, y, colw, ["RECORD STORM FLOODS", "SOUTHERN CALIFORNIA"], 36)
    y = max(end_c, end_e) + 2
    end_c = blurb(d, M, y, colw,
                  "Abu Dhabi quits the US-led group seeking an end to Sudan's war, citing "
                  "no consensus on a ceasefire.", 21)
    end_e = blurb(d, x2, y, colw,
                  "A record El Niño storm floods Ventura County: 250 mm of rain in a day, "
                  "cars submerged, mudslides.", 21)
    y = max(end_c, end_e) + 10

    # Footer
    d.line([M, y, W - M, y], fill=INK, width=2)
    foot = "FIVE STORIES · FIVE REGIONS · ONE DAY — THURSDAY 3 DECEMBER 2026"
    ff = fit(d, foot, SANS_BOLD, CW, 21)
    tw = d.textlength(foot, font=ff)
    d.text(((W - tw) / 2, y + 6), foot, font=ff, fill=INK)
    print("final cursor y =", y + 40)

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
