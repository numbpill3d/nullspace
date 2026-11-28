#!/usr/bin/env python3
"""NULLSPACE // 1-BIT wallpaper: a night scene, ordered-dithered to two inks.
python3 wallpaper.py [out.png]   (renders 960x640, upscales 2x nearest)"""
import sys, os
import numpy as np
import cairo

W, H = 960, 640
rng = np.random.default_rng(2133)
y, x = np.mgrid[0:H, 0:W].astype(np.float32)
img = np.zeros((H, W), np.float32)

# sky: a faint vertical falloff toward the horizon
hz = 452
img += np.clip((y - 60) / (hz - 60), 0, 1) ** 2.2 * 0.16

# moon + halo (upper right)
mx, my, mr = 700, 168, 54
d = np.hypot(x - mx, y - my)
img += np.clip(1 - (d - mr) / 260, 0, 1) ** 2.6 * 0.34          # halo
disk = d < mr
shade = 0.55 + 0.4 * np.clip(1 - np.hypot(x - mx + 18, y - my + 14) / (mr * 1.3), 0, 1)
craters = np.zeros_like(img)
for cx, cy, cr in [(686, 150, 9), (716, 186, 13), (690, 196, 6), (722, 146, 5), (700, 172, 4)]:
    craters += (np.hypot(x - cx, y - cy) < cr) * 0.22
img = np.where(disk, np.clip(shade - craters, 0, 1), img)
# a thin cloud band crossing the moon
band = np.exp(-((y - 190 - 10 * np.sin(x / 70)) / 7) ** 2) * np.clip(1 - np.abs(x - 690) / 340, 0, 1)
img = img * (1 - band * 0.85)

# stars, sparse
s = rng.random((H, W)) > 0.9993
img = np.where(s & (y < hz - 40) & ~disk, 0.55 + rng.random((H, W)) * 0.3, img)

# ground: black, with a sliver of rim light on the horizon
ground = y > hz + 4 * np.sin(x / 140) + 3 * np.sin(x / 37)
img = np.where(ground, 0.0, img)
rim = np.abs(y - (hz + 4 * np.sin(x / 140) + 3 * np.sin(x / 37))) < 1.2
img = np.where(rim, 0.22 + 0.25 * np.clip(1 - np.abs(x - mx) / 500, 0, 1), img)

# tower block on the left: black slab, a handful of lit windows
bx0, bx1, by0 = 120, 292, 196
slab = (x > bx0) & (x < bx1) & (y > by0) & ~ground
img = np.where(slab, 0.0, img)
lit = rng.random((40, 20)) > 0.93
for r in range(22):
    for c in range(9):
        if lit[r, c]:
            wx, wy = bx0 + 12 + c * 18, by0 + 14 + r * 11
            img[wy:wy + 5, wx:wx + 8] = 0.42 + 0.3 * rng.random()
# one window brighter, with a figure standing in it
fx, fy = bx0 + 12 + 4 * 18, by0 + 14 + 7 * 11
img[fy - 2:fy + 7, fx - 1:fx + 10] = 0.9
img[fy:fy + 7, fx + 3:fx + 6] = 0.0
img[fy - 1:fy + 1, fx + 4:fx + 5] = 0.0

# telephone pole + sagging wires running toward the moon
px = 470
img[hz - 190:hz + 10, px:px + 4] = 0.0
img[hz - 182:hz - 178, px - 22:px + 26] = 0.0
img[hz - 160:hz - 157, px - 16:px + 20] = 0.0
for k, (yy0, yy1) in enumerate([(hz - 180, hz - 96), (hz - 158, hz - 70), (hz - 180, hz - 130)]):
    xs = np.arange(0, W)
    t = xs / W
    yl = (yy0 + (yy1 - yy0) * t + 46 * np.sin(np.pi * ((xs - px) % 520) / 520) * 0.5).astype(int)
    for xi, yi in zip(xs, yl):
        if 0 <= yi < H and not ground[yi, xi]:
            img[yi, xi] = 0.0 if img[yi, xi] > 0.08 else 0.18

# a lone figure on the horizon under the moon
gx, gy = 655, hz - 1
img[gy - 30:gy, gx - 3:gx + 4] = 0.0      # body
img[gy - 38:gy - 30, gx - 2:gx + 3] = 0.0  # head
img[gy - 26:gy - 10, gx - 6:gx - 3] = 0.0  # arm
img[gy - 26:gy - 10, gx + 4:gx + 7] = 0.0
# its long shadow / reflection streak on the ground toward the viewer
streak = (y > hz) & (np.abs(x - mx + (y - hz) * 0.12) < 2 + (y - hz) * 0.05)
img = np.where(streak, 0.10 + 0.08 * np.clip(1 - (y - hz) / 190, 0, 1), img)

# bottom-left caption block, Moralez-style lettering bar
img[580:600, 40:44] = 0.6

# vignette + subtle grain, then 8x8 bayer ordered dither
vig = 1 - 0.55 * (np.hypot((x - W / 2) / (W / 2), (y - H / 2) / (H / 2)) / 1.3) ** 2
img = np.clip(img * vig + (rng.random((H, W)) - 0.5) * 0.03, 0, 1)
b2 = np.array([[0, 2], [3, 1]])
b = b2
for _ in range(2):
    b = np.block([[4 * b + 0, 4 * b + 2], [4 * b + 3, 4 * b + 1]])
bay = (b + 0.5) / 64.0
mask = img > np.tile(bay, (H // 8, W // 8))

ink = np.array([0x9a, 0x9a, 0x9a], np.uint8)
rgb = np.zeros((H, W, 3), np.uint8)
rgb[mask] = ink
rgb = rgb.repeat(2, 0).repeat(2, 1)

out = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser("~/.config/nullspace/wallpaper.png")
argb = np.zeros((H * 2, W * 2, 4), np.uint8)
argb[..., 0], argb[..., 1], argb[..., 2], argb[..., 3] = rgb[..., 2], rgb[..., 1], rgb[..., 0], 255
surf = cairo.ImageSurface.create_for_data(argb, cairo.FORMAT_ARGB32, W * 2, H * 2)
# small text tag, pixel font if present
cr = cairo.Context(surf)
cr.set_antialias(cairo.ANTIALIAS_NONE)
cr.set_source_rgb(0x5a / 255, 0x5a / 255, 0x5a / 255)
cr.select_font_face("monospace")
cr.set_font_size(18)
cr.move_to(100, 1196); cr.show_text("N U L L S P A C E   //   1 - B I T")
cr.move_to(100, 1222); cr.set_font_size(13); cr.show_text("nothing here is lit until it matters.")
surf.write_to_png(out)
print(out)
