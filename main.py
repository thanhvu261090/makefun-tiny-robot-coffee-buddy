"""Tiny Robot Coffee Buddy — draws one square PNG (1024x1024) of a cute
tiny robot holding a cup of coffee. Stdlib only: zlib + struct + math + os.
Writes to $MAKEFUN_OUTPUT_DIR/entry.png (default /output). Deterministic.
"""
import math
import os
import struct
import zlib

W = H = 1024


def chunk(typ, data):
    body = typ + data
    return struct.pack(">I", len(data)) + body + struct.pack(
        ">I", zlib.crc32(body) & 0xFFFFFFFF)


def save_png(path, px):
    raw = bytearray()
    for y in range(H):
        raw.append(0)
        raw += px[y * W * 3:(y + 1) * W * 3]
    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)


px = bytearray(W * H * 3)


def set_px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i], px[i + 1], px[i + 2] = c


def blend_px(x, y, c, a):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        for k in range(3):
            px[i + k] = int(px[i + k] * (1 - a) + c[k] * a)


def disc(cx, cy, r, c, alpha=None):
    for y in range(cy - r, cy + r + 1):
        dy = y - cy
        dx = int(math.sqrt(max(0, r * r - dy * dy)))
        for x in range(cx - dx, cx + dx + 1):
            if alpha is None:
                set_px(x, y, c)
            else:
                blend_px(x, y, c, alpha)


def ellipse(cx, cy, rx, ry, c, alpha=None):
    for y in range(cy - ry, cy + ry + 1):
        dy = (y - cy) / ry
        dx = int(rx * math.sqrt(max(0.0, 1.0 - dy * dy)))
        for x in range(cx - dx, cx + dx + 1):
            if alpha is None:
                set_px(x, y, c)
            else:
                blend_px(x, y, c, alpha)


def rrect(x0, y0, x1, y1, r, c):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            nx = min(max(x, x0 + r), x1 - r)
            ny = min(max(y, y0 + r), y1 - r)
            if (x - nx) ** 2 + (y - ny) ** 2 <= r * r:
                set_px(x, y, c)


def thick_line(x0, y0, x1, y1, w, c):
    n = int(math.hypot(x1 - x0, y1 - y0)) + 1
    for i in range(n + 1):
        t = i / n
        disc(int(x0 + (x1 - x0) * t), int(y0 + (y1 - y0) * t), w // 2, c)


def arc(cx, cy, r, a0, a1, w, c):
    steps = int(abs(a1 - a0) * r) + 1
    for i in range(steps + 1):
        a = a0 + (a1 - a0) * i / steps
        disc(int(cx + r * math.cos(a)), int(cy + r * math.sin(a)), w // 2, c)


# --- background: warm cream gradient, deeper at the bottom ---
for y in range(H):
    t = y / (H - 1)
    row = (int(255 - 18 * t), int(244 - 26 * t), int(226 - 52 * t))
    for x in range(W):
        set_px(x, y, row)

CREAM = (255, 250, 240)
TEAL = (94, 180, 168)
TEAL_DARK = (56, 118, 110)
TEAL_LIGHT = (216, 240, 234)
ORANGE = (255, 176, 66)
DARK = (43, 52, 61)
BROWN = (111, 78, 55)
PINK = (255, 150, 150)
RED = (235, 90, 90)
WHITE = (255, 255, 255)

# floor shadow
ellipse(512, 905, 270, 44, (60, 40, 20), alpha=0.14)

# feet
rrect(398, 830, 482, 884, 22, TEAL_DARK)
rrect(542, 830, 626, 884, 22, TEAL_DARK)
rrect(402, 826, 478, 878, 20, TEAL)
rrect(546, 826, 622, 878, 20, TEAL)

# body (outline then fill) + belly panel
rrect(322, 512, 702, 868, 62, TEAL_DARK)
rrect(330, 520, 694, 860, 56, TEAL)
rrect(402, 600, 622, 800, 42, TEAL_LIGHT)
# belly buttons
disc(480, 690, 17, ORANGE)
disc(544, 690, 17, RED)

# head (outline then fill)
rrect(342, 242, 682, 548, 72, TEAL_DARK)
rrect(350, 250, 674, 540, 66, TEAL)

# antenna
thick_line(512, 252, 512, 186, 12, TEAL_DARK)
disc(512, 168, 27, ORANGE)
disc(512, 168, 27, ORANGE)
disc(505, 160, 8, (255, 220, 150))

# ears / side bolts
disc(338, 400, 28, ORANGE)
disc(686, 400, 28, ORANGE)
disc(338, 400, 12, TEAL_DARK)
disc(686, 400, 12, TEAL_DARK)

# eyes: big and bright
for ex in (440, 584):
    disc(ex, 400, 54, WHITE)
    disc(ex, 404, 27, DARK)
    disc(ex - 10, 392, 10, WHITE)

# smile
arc(512, 452, 58, math.radians(25), math.radians(155), 12, DARK)

# blush cheeks
disc(392, 482, 34, PINK, alpha=0.55)
disc(632, 482, 34, PINK, alpha=0.55)

# arms reaching to the cup
thick_line(356, 690, 438, 758, 30, TEAL_DARK)
thick_line(668, 690, 586, 758, 30, TEAL_DARK)
thick_line(356, 690, 438, 758, 22, TEAL)
thick_line(668, 690, 586, 758, 22, TEAL)

# coffee cup, held in front of the belly
rrect(424, 716, 600, 856, 20, TEAL_DARK)
rrect(430, 722, 594, 850, 16, CREAM)
ellipse(512, 728, 72, 20, BROWN)
ellipse(512, 728, 72, 20, BROWN)
# handle
disc(606, 786, 36, CREAM)
disc(606, 786, 20, TEAL)
# steam curls
for sx, ph in ((478, 0.0), (546, 1.4)):
    for yy in range(700, 618, -1):
        xx = sx + int(10 * math.sin((700 - yy) / 16.0 + ph))
        disc(xx, yy, 6, WHITE, alpha=0.55)

# little heart above the cup
for hx, hy, hr in ((512, 628, 16),):
    disc(hx - hr // 2, hy, hr // 2, RED)
    disc(hx + hr // 2, hy, hr // 2, RED)
    for dy in range(0, hr + 1):
        wdt = hr - dy
        for dx in range(-wdt, wdt + 1):
            set_px(hx + dx, hy + dy, RED)

# coffee beans resting on the floor
ellipse(252, 922, 26, 18, BROWN)
ellipse(778, 930, 26, 18, BROWN)
thick_line(252, 908, 252, 936, 5, (60, 40, 22))
thick_line(778, 916, 778, 944, 5, (60, 40, 22))

# tiny sparkles around the robot for a cozy glow
def sparkle(cx, cy, s, c):
    thick_line(cx - s, cy, cx + s, cy, 5, c)
    thick_line(cx, cy - s, cx, cy + s, 5, c)


sparkle(220, 300, 22, ORANGE)
sparkle(812, 330, 18, ORANGE)
sparkle(830, 640, 20, (255, 200, 120))
sparkle(196, 660, 16, (255, 200, 120))

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
save_png(os.path.join(out_dir, "entry.png"), px)
print("wrote", os.path.join(out_dir, "entry.png"))
