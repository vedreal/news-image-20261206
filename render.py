#!/usr/bin/env python3
"""Render the Sunday 6 December 2026 world-news front page (1024x1024).

Fresh build for news-image-20261206. Draws a broadsheet front page with
PIL: masthead, three rows of story panels with small drawn scenes, an
"also today" ticker and a sources footer. Every fact comes from
news-notes.md, verified against Dec 5-6 2026 reporting.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
NAVY = (20, 33, 61)
NAVY2 = (30, 48, 88)
RED = (185, 28, 28)
GOLD = (201, 162, 39)
INK = (24, 24, 24)
GREY = (90, 90, 90)
WHITE = (255, 255, 255)
SKY = (141, 178, 211)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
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


def star(draw, cx, cy, r, color):
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=color)


def panel(draw, x, y, w, h, kicker, kcolor, headline, facts, scene):
    draw.rectangle([x, y, x + w, y + h], fill=WHITE, outline=NAVY, width=2)
    draw.rectangle([x, y, x + w, y + 30], fill=kcolor)
    draw.text((x + 10, y + 6), kicker, font=font(SANSB, 16), fill=WHITE)
    sy = y + 30
    scene(draw, x + 2, sy, w - 4, 54)
    ty = sy + 58
    f_head = font(SANSB, 22)
    for i, line in enumerate(wrap(draw, headline, f_head, w - 20)):
        draw.text((x + 10, ty + i * 25), line, font=f_head, fill=INK)
        if i >= 1:
            break
    fy = ty + 50
    f_fact = font(SANS, 15)
    n = 0
    for fact in facts:
        for line in wrap(draw, fact, f_fact, w - 20):
            draw.text((x + 10, fy + n * 18), line, font=f_fact, fill=(52, 52, 52))
            n += 1
            if n >= 3:
                break
        if n >= 3:
            break


def scene_forthood(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=NAVY)
    for i in range(7):
        rx = x + 18 + i * (w - 36) // 6
        draw.line([rx, y + 12, rx, y + h - 8], fill=GOLD, width=3)
        draw.line([rx - 5, y + 16, rx + 5, y + 16], fill=GOLD, width=3)
    star(draw, x + w // 2, y + h // 2, 13, GOLD)


def scene_tunnel(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(40, 40, 44))
    draw.pieslice([x + w // 2 - 46, y + 6, x + w // 2 + 46, y + h + 30],
                  180, 360, fill=(70, 70, 76))
    draw.polygon([(x + w // 2 - 16, y + h), (x + w // 2, y + 10),
                  (x + w // 2 + 16, y + h)], fill=(255, 120, 20))
    draw.polygon([(x + w // 2 - 8, y + h), (x + w // 2, y + 26),
                  (x + w // 2 + 8, y + h)], fill=(255, 200, 40))
    for cx, cy, r in [(x + 26, y + 16, 9), (x + 44, y + 10, 7),
                      (x + w - 26, y + 14, 9), (x + w - 46, y + 8, 6)]:
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(150, 150, 150))


def scene_mine(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(232, 214, 180))
    draw.polygon([(x, y + h), (x + w * 0.35, y + 8), (x + w * 0.7, y + h)],
                 fill=(150, 110, 70))
    draw.polygon([(x + w * 0.55, y + h), (x + w * 0.85, y + 18),
                  (x + w, y + h)], fill=(120, 86, 52))
    for bx in (x + 14, x + w - 30):
        draw.line([bx, y + 14, bx, y + h - 6], fill=(60, 40, 20), width=4)
        draw.line([bx, y + 14, bx + 16, y + 30], fill=(60, 40, 20), width=3)
    draw.ellipse([x + w // 2 - 8, y + 6, x + w // 2 + 8, y + 22], fill=RED)
    draw.text((x + w // 2 - 4, y + 7), "8", font=font(SANSB, 13), fill=WHITE)


def scene_jet(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    draw.polygon([(x + w * 0.62, y + 18), (x + w * 0.86, y + 30),
                  (x + w * 0.62, y + 38), (x + w * 0.70, y + 28)],
                 fill=(40, 40, 44))
    draw.polygon([(x + w * 0.62, y + 18), (x + w * 0.66, y + 8),
                  (x + w * 0.70, y + 24)], fill=(40, 40, 44))
    draw.rectangle([x, y + h - 14, x + w, y + h], fill=(30, 90, 140))
    for i in range(3):
        wx = x + 12 + i * 16
        draw.arc([wx, y + h - 12, wx + 22, y + h + 2], 180, 360,
                 fill=WHITE, width=2)
    draw.rectangle([x + 22, y + h - 22, x + 44, y + h - 14], fill=WHITE)
    draw.line([x + 30, y + h - 30, x + 30, y + h - 22], fill=WHITE, width=2)


def scene_chart(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(18, 24, 36))
    pts = [(x + 10, y + 12), (x + w * 0.3, y + 18), (x + w * 0.5, y + 26),
           (x + w * 0.68, y + 34), (x + w * 0.82, y + 52),
           (x + w - 10, y + h - 10)]
    draw.line(pts, fill=(255, 70, 70), width=4, joint="curve")
    draw.ellipse([pts[-1][0] - 4, pts[-1][1] - 4, pts[-1][0] + 4,
                  pts[-1][1] + 4], fill=(255, 70, 70))
    draw.text((x + 10, y + h - 22), "$41,700", font=font(SANSB, 15),
              fill=(255, 120, 120))


def scene_chip(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(16, 60, 32))
    cx, cy = x + w // 2, y + h // 2
    draw.rectangle([cx - 26, cy - 20, cx + 26, cy + 20], fill=(30, 110, 60),
                   outline=GOLD, width=2)
    for dx in (-18, 0, 18):
        draw.line([cx + dx, cy - 20, cx + dx, cy - 28], fill=GOLD, width=3)
        draw.line([cx + dx, cy + 20, cx + dx, cy + 28], fill=GOLD, width=3)
    draw.text((cx - 22, cy - 10), "NVDA", font=font(SANSB, 13), fill=WHITE)
    draw.text((x + w - 52, y + 6), "-8%", font=font(SANSB, 18), fill=GOLD)


def scene_kyiv(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(12, 18, 34))
    for bx, bh in [(x + 8, 34), (x + 34, 46), (x + 66, 28), (x + 92, 40)]:
        draw.rectangle([bx, y + h - bh, bx + 22, y + h], fill=(50, 58, 74))
    for sx, sy, ex, ey in [(x + 20, y + 8, x + 44, y + 34),
                           (x + 70, y + 4, x + 96, y + 30),
                           (x + 120, y + 10, x + 140, y + 30)]:
        draw.line([sx, sy, ex, ey], fill=(255, 200, 60), width=2)
        draw.ellipse([ex - 3, ey - 3, ex + 3, ey + 3], fill=(255, 200, 60))
    draw.ellipse([x + w - 30, y + 6, x + w - 18, y + 18], fill=(220, 220, 220))


def scene_chess(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(240, 230, 210))
    s = 8
    ox, oy = x + 10, y + 6
    for r in range(8):
        for c in range(8):
            if (r + c) % 2 == 0:
                draw.rectangle([ox + c * s, oy + r * s,
                                ox + c * s + s, oy + r * s + s],
                               fill=(120, 84, 52))
    draw.ellipse([ox + 2 * s, oy + 1 * s, ox + 3 * s, oy + 2 * s],
                 fill=WHITE, outline=NAVY, width=2)
    draw.ellipse([ox + 5 * s, oy + 5 * s, ox + 6 * s, oy + 6 * s],
                 fill=NAVY, outline=WHITE, width=1)
    draw.text((ox + 78, oy + 8), "5.5", font=font(SANSB, 17), fill=NAVY)
    draw.text((ox + 78, oy + 34), "3.5", font=font(SANSB, 17), fill=GREY)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # Masthead
    d.rectangle([0, 0, W, 110], fill=NAVY)
    d.text((24, 8), "THE WORLD TODAY", font=font(SERIF, 62), fill=WHITE)
    d.text((24, 76), "SUNDAY 6 DECEMBER 2026",
           font=font(SANSB, 24), fill=GOLD)
    d.text((W - 330, 78), "12 STORIES  ·  WORLDWIDE",
           font=font(SANSB, 20), fill=WHITE)
    d.rectangle([0, 110, W, 116], fill=RED)

    # Lead row
    panel(d, 16, 124, 600, 194, "USA  ·  JUSTICE", NAVY2,
          "Fort Hood: first US military firing squad since WWII",
          ["Nidal Hasan, 56, executed Sat 5 Dec, dead 1:17 p.m.",
           "Killed 13 in the 2009 Fort Hood shooting."],
          scene_forthood)
    panel(d, 624, 124, 384, 194, "CHINA  ·  DISASTER", RED,
          "Tunnel fire kills 26 in Fujian",
          ["Truck tyre fire trapped a bus in the Jikeng Tunnel.",
           "22 dead at the scene, 4 more in hospital."],
          scene_tunnel)

    # Row 2
    panel(d, 16, 326, 328, 194, "PAKISTAN  ·  SIEGE", (120, 60, 20),
          "Mine siege ends: 8 hostages executed",
          ["BLF gunmen seized ~30 at Reko Diq mine.",
           "All 7 attackers killed; 1,251 evacuated."],
          scene_mine)
    panel(d, 348, 326, 328, 194, "GULF  ·  WAR", (30, 90, 140),
          "F-16 down off Hormuz, pilot rescued",
          ["Drone boat pulled the pilot from the sea off Oman.",
           "US probes possible friendly fire."],
          scene_jet)
    panel(d, 680, 326, 328, 194, "MARKETS  ·  CRYPTO", (18, 24, 36),
          "Bitcoin crashes below $42,000",
          ["Down ~16% in a day; Nasdaq -2.4%, chips -6.4%.",
           "Fear & Greed at 8: extreme fear."],
          scene_chart)

    # Row 3
    panel(d, 16, 528, 328, 194, "TECH  ·  NVIDIA", (16, 60, 32),
          "Nvidia misses its 10-Q deadline",
          ["'Material weaknesses' in controls, SEC told.",
           "'Tone at the top' failed."],
          scene_chip)
    panel(d, 348, 528, 328, 194, "UKRAINE  ·  WAR", NAVY2,
          "Kyiv hit again: missiles, 123 drones",
          ["2 killed, 17 hurt in the capital, 4th day running.",
           "Kaniv dam damaged and closed."],
          scene_kyiv)
    panel(d, 680, 528, 328, 194, "SPORT  ·  CHESS", (90, 60, 120),
          "Sindarov leads Gukesh 5.5–3.5",
          ["Game 9 drawn in 41 moves in Geneva.",
           "Game 10 today, Gukesh White."],
          scene_chess)

    # Also-today ticker
    d.rectangle([16, 730, 1008, 896], fill=WHITE, outline=NAVY, width=2)
    d.rectangle([16, 730, 1008, 762], fill=NAVY)
    d.text((28, 736), "ALSO ON SUNDAY 6 DECEMBER",
           font=font(SANSB, 18), fill=WHITE)
    items = [
        "Trump names Mike Waltz press secretary, from 1 Jan 2027.",
        "UK spy chief: over 600,000 Russian troops killed in Ukraine.",
        "Houthis threaten Riyadh; GCC condemns Farasan Port attack.",
        "Henna joins UNESCO's Intangible Cultural Heritage list.",
        "Indonesia unveils a $194bn investment pipeline in Bali.",
    ]
    f_it = font(SANS, 19)
    for i, it in enumerate(items):
        d.text((28, 770 + i * 24), "•  " + it, font=f_it, fill=INK)

    # Footer
    d.line([16, 912, 1008, 912], fill=NAVY, width=2)
    f_ft = font(SANS, 15)
    d.text((16, 922), "Sources: AP, Reuters, WSJ, CNN, Xinhua, CCTV, CENTCOM, FIDE —",
           font=f_ft, fill=GREY)
    d.text((16, 942), "all facts verified from 5–6 December 2026 reporting. Sums up",
           font=f_ft, fill=GREY)
    d.text((16, 962), "Sunday 6 December 2026 in one image.",
           font=font(SANSB, 15), fill=NAVY)
    d.rectangle([0, 1008, W, 1024], fill=RED)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
