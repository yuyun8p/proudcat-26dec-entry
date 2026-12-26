#!/usr/bin/env python3
"""A proud cat beside an overturned flowerpot. No words anywhere.

Stdlib-only flat illustration, 1024x1024, written as PNG to
/output/entry.png (fallback ./entry.png).
"""
import math, os, struct, zlib

SIZE = 1024
pixels = bytearray(SIZE * SIZE * 3)

def row(x, y, w, c):
    lo, hi = max(0, x), min(SIZE, x + w)
    if 0 <= y < SIZE and hi > lo:
        i = (y * SIZE + lo) * 3
        pixels[i:i + (hi - lo) * 3] = bytes(c) * (hi - lo)

def rect(x, y, w, h, c):
    for yy in range(max(0, y), min(SIZE, y + h)):
        row(x, yy, w, c)

def ellipse(cx, cy, rx, ry, c):
    for yy in range(int(cy - ry), int(cy + ry) + 1):
        t = (yy - cy) / ry
        if abs(t) <= 1:
            d = int(rx * math.sqrt(1 - t * t))
            row(int(cx - d), yy, 2 * d + 1, c)

def polygon(pts, c):
    for yy in range(int(min(p[1] for p in pts)), int(max(p[1] for p in pts)) + 1):
        xs = []
        for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
            if (y1 <= yy < y2) or (y2 <= yy < y1):
                xs.append(x1 + (yy - y1) * (x2 - x1) / (y2 - y1))
        xs.sort()
        for a, b in zip(xs[::2], xs[1::2]):
            row(int(a), yy, int(b - a) + 1, c)

def stroke(x1, y1, x2, y2, w, c):
    n = max(2, int(math.hypot(x2 - x1, y2 - y1) / 3))
    for i in range(n + 1):
        ellipse(x1 + (x2 - x1) * i / n, y1 + (y2 - y1) * i / n, w / 2, w / 2, c)

def arc(cx, cy, r, a0, a1, w, c):
    prev = None
    for i in range(41):
        a = a0 + (a1 - a0) * i / 40
        p = (cx + r * math.cos(a), cy + r * math.sin(a))
        if prev:
            stroke(prev[0], prev[1], p[0], p[1], w, c)
        prev = p

INK = (52, 40, 36); WALL = (238, 230, 212); WALL2 = (228, 214, 188)
FLOOR = (196, 158, 116); FLOOR2 = (178, 140, 98)
ORANGE = (238, 152, 64); ORANGE2 = (214, 120, 42); CREAM = (254, 242, 222)
WHITE = (255, 253, 248); PINK = (244, 150, 158)
POT = (196, 96, 62); POT2 = (168, 76, 48); SOIL = (92, 64, 44)
LEAF = (74, 154, 84); LEAF2 = (52, 124, 66); TEAL = (66, 140, 148)

# calm, empty room: nothing competes with cat and mess
for y in range(730):
    t = y / 730
    rect(0, y, SIZE, 1, tuple(int(WALL[i] + (WALL2[i] - WALL[i]) * t) for i in range(3)))
rect(0, 730, SIZE, 294, FLOOR)
for i in range(6):
    rect(0, 738 + i * 48, SIZE, 5, FLOOR2)
rect(0, 716, SIZE, 16, (210, 192, 162))            # skirting board
ellipse(512, 912, 478, 100, TEAL)                  # round rug
ellipse(512, 912, 428, 82, (84, 160, 166))
ellipse(512, 912, 330, 58, (104, 178, 182))
# one small window, high and quiet, daylight only
rect(96, 104, 210, 260, WHITE)
rect(112, 120, 178, 228, (196, 224, 236))
rect(196, 120, 10, 228, WHITE); rect(112, 226, 178, 10, WHITE)
ellipse(160, 176, 30, 30, (252, 216, 120))
ellipse(250, 300, 52, 20, WHITE); ellipse(150, 322, 42, 16, WHITE)

# ---- the crime scene, right: pot on its side, soil everywhere ----
# soil spill fanning out of the pot mouth
ellipse(806, 880, 196, 52, SOIL)
ellipse(760, 856, 140, 40, (108, 78, 54))
for x, y, r in [(660, 902, 20), (716, 922, 16), (900, 916, 22),
                (956, 880, 15), (620, 866, 13), (850, 934, 14)]:
    ellipse(x, y, r, r * 2 // 3, SOIL)
# the overturned terracotta pot, lying on its side, mouth toward viewer-left
polygon([(700, 742), (902, 700), (936, 858), (736, 900)], POT)
polygon([(700, 742), (902, 700), (912, 748), (712, 790)], POT2)
ellipse(716, 822, 36, 88, (216, 120, 80))          # pot mouth rim
ellipse(712, 822, 24, 70, (70, 44, 30))            # dark inside, soil spilling
ellipse(700, 846, 26, 40, SOIL)
# crack down the pot
stroke(812, 730, 838, 792, 7, POT2)
stroke(838, 792, 820, 848, 7, POT2)
# broken shard beside it
polygon([(596, 902), (676, 878), (664, 934)], POT)
polygon([(612, 900), (660, 888), (652, 920)], POT2)
# the plant, sprawled in defeat, leaves everywhere
for x2, y2 in [(612, 742), (664, 700), (724, 684), (560, 800), (636, 812)]:
    stroke(706, 806, x2, y2, 13, LEAF2)
for x, y, rx, ry, c in [(600, 730, 56, 26, LEAF), (664, 686, 50, 24, LEAF2),
                         (736, 672, 54, 25, LEAF), (548, 796, 48, 23, LEAF2),
                         (628, 806, 46, 22, LEAF), (690, 736, 42, 20, LEAF)]:
    polygon([(x - rx, y), (x - rx // 3, y - ry), (x + rx // 2, y - ry),
             (x + rx, y), (x + rx // 2, y + ry), (x - rx // 3, y + ry)], c)
    stroke(x - rx + 10, y, x + rx - 10, y, 5, LEAF2)
# one flower, face-down in the soil
for dx, dy in [(-22, 0), (22, 0), (0, -20), (0, 20), (-16, -14), (16, 14)]:
    ellipse(884 + dx, 900 + dy, 18, 14, PINK)
ellipse(884, 900, 15, 13, (252, 206, 92))
# soil paw prints leading away from the scene, toward the suspect
for x, y, s in [(588, 946, 1.0), (506, 972, 0.92), (428, 946, 0.85)]:
    ellipse(x, y, int(19 * s), int(14 * s), SOIL)
    for dx in (-19, 0, 19):
        ellipse(x + dx * s, y - 21 * s, int(8 * s), int(10 * s), SOIL)

# ---- the cat: enormous, upright, chest out, chin high, innocent ----
# tail curled neatly around its feet, tip flicking with pride
stroke(478, 820, 540, 896, 44, ORANGE2)
stroke(540, 896, 492, 946, 44, ORANGE)
ellipse(484, 950, 32, 24, CREAM)
# body, sitting tall
ellipse(330, 742, 186, 216, INK)
ellipse(330, 734, 176, 206, ORANGE)
ellipse(330, 776, 108, 150, CREAM)                 # proud white chest
# tabby stripes on the flanks
for y in (640, 700, 760):
    arc(196, y, 44, -0.45 * math.pi, 0.45 * math.pi, 14, ORANGE2)
    arc(464, y, 44, 0.55 * math.pi, 1.45 * math.pi, 14, ORANGE2)
# haunches and front legs placed with great formality
ellipse(206, 886, 92, 66, ORANGE2); ellipse(454, 886, 92, 66, ORANGE2)
rect(272, 780, 50, 168, ORANGE); rect(338, 780, 50, 168, ORANGE)
ellipse(297, 952, 54, 28, CREAM); ellipse(363, 952, 54, 28, CREAM)
for x in (276, 297, 318, 342, 363, 384):
    stroke(x, 940, x, 962, 5, ORANGE2)
# one front paw has soil on it. The cat has not noticed. Or has it.
ellipse(382, 946, 22, 13, SOIL)
# ears, tall and unbothered
polygon([(196, 392), (216, 216), (320, 330)], INK)
polygon([(464, 392), (444, 216), (340, 330)], INK)
polygon([(210, 378), (226, 244), (306, 334)], ORANGE2)
polygon([(450, 378), (434, 244), (354, 334)], ORANGE2)
polygon([(228, 356), (238, 278), (284, 334)], PINK)
polygon([(432, 356), (422, 278), (376, 334)], PINK)
# head held high
ellipse(330, 446, 172, 154, INK)
ellipse(330, 438, 162, 144, ORANGE)
ellipse(330, 514, 118, 82, CREAM)                  # muzzle and cheeks
# forehead tabby marks
for x in (286, 330, 374):
    stroke(x, 318, x, 366, 13, ORANGE2)
# a single leaf has landed on its head. It is wearing it like a crown.
ellipse(404, 306, 52, 26, LEAF)
stroke(360, 314, 448, 298, 6, LEAF2)
# smug half-closed eyes, looking down at the viewer
for cx in (262, 398):
    ellipse(cx, 440, 40, 34, WHITE)
    ellipse(cx, 448, 17, 22, (64, 120, 72))        # green iris
    ellipse(cx, 448, 7, 17, INK)                   # slit pupil
    ellipse(cx + 6, 438, 6, 6, WHITE)
    polygon([(cx - 44, 402), (cx + 44, 402), (cx + 40, 438), (cx - 40, 438)], ORANGE)
    stroke(cx - 42, 440, cx + 42, 436, 9, INK)     # heavy eyelid line
# nose, and the smallest possible smirk
polygon([(312, 498), (348, 498), (330, 520)], PINK)
arc(330, 520, 34, 0.15 * math.pi, 0.62 * math.pi, 7, INK)
arc(330, 520, 34, 0.38 * math.pi, 0.85 * math.pi, 7, INK)
# whiskers, immaculate
for dy, tilt in [(-14, -16), (0, 0), (14, 16)]:
    stroke(252, 512 + dy, 128, 512 + dy + tilt, 5, (168, 148, 128))
    stroke(408, 512 + dy, 532, 512 + dy + tilt, 5, (168, 148, 128))
# red collar with a bell: a cat of standing
arc(330, 576, 116, 0.24 * math.pi, 0.76 * math.pi, 24, (206, 56, 60))
ellipse(330, 680, 22, 22, (244, 192, 76))
stroke(316, 686, 344, 686, 5, (180, 130, 40))

def write(path):
    raw = b"".join(b"\x00" + bytes(pixels[y * SIZE * 3:(y + 1) * SIZE * 3])
                   for y in range(SIZE))
    def chunk(tag, data):
        return (struct.pack(">I", len(data)) + tag + data
                + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))
    blob = (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", SIZE, SIZE, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw, 9))
            + chunk(b"IEND", b""))
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "wb") as fh:
        fh.write(blob)

if __name__ == "__main__":
    try:
        write("/output/entry.png")
    except OSError:
        write("entry.png")
