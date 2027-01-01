#!/usr/bin/env python3
"""BRX asset generator: key art -> splash poster, menu hero, app icon (+mipmaps), adaptive foreground.
Usage: python3 tools/make_assets.py path/to/keyart.jpg
Requires Pillow + numpy. Key art is NOT included in this repo (original artwork by Sabril)."""
import sys, os
from PIL import Image, ImageFilter, ImageDraw
import numpy as np
SRC = sys.argv[1] if len(sys.argv) > 1 else 'keyart.jpg'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(ROOT, 'android/app/src/main/res')
ka = Image.open(SRC).convert('RGB')

# 1) SPLASH POSTER 1080x1920: key art intact on top, fade into night for the TAP hint
W, H = 1080, 1920; bgc = (5, 3, 15)
poster = Image.new('RGB', (W, H), bgc)
art = ka.resize((W, W), Image.LANCZOS)
arr = np.asarray(art).astype(np.float32)
g = np.ones(W, dtype=np.float32); g[W-170:] = np.linspace(1, 0, 170)
arr = arr * g[:, None, None] + np.array(bgc, np.float32) * (1 - g[:, None, None])
poster.paste(Image.fromarray(arr.astype('uint8')), (0, 70))
poster.save(os.path.join(ROOT, 'android/app/src/main/res/drawable/splash.jpg'), quality=82, optimize=True)

# 2) APP ICON 1024: dark neon background + logo block (BRX + by Sabril)
S = 1024
yy, xx = np.mgrid[0:S, 0:S].astype(np.float32) / S
bg = np.zeros((S, S, 3), np.float32)
bg[..., 0] = 8 + 14 * (1 - yy) + 20 * np.exp(-(((xx - 0.15) ** 2 + (yy - 0.12) ** 2) / 0.06))
bg[..., 1] = 7 + 6 * (1 - yy) + 6 * np.exp(-(((xx - 0.2) ** 2 + (yy - 0.15) ** 2) / 0.05))
bg[..., 2] = 28 + 26 * (1 - yy) + 40 * np.exp(-(((xx - 0.85) ** 2 + (yy - 0.9) ** 2) / 0.08))
b = np.asarray(ka.resize((S, S)).filter(ImageFilter.GaussianBlur(26))).astype(np.float32)
icon = Image.fromarray(np.clip(bg * 0.82 + b * 0.22, 0, 255).astype('uint8'))
cr = ka.crop((210, 92, 1128, 388))
lw = 930; lh = int(cr.size[1] * lw / cr.size[0]); cr = cr.resize((lw, lh), Image.LANCZOS)
mask = Image.new('L', (lw, lh), 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, lw - 1, lh - 1], radius=22, fill=255)
mask = mask.filter(ImageFilter.GaussianBlur(7))
icon.paste(cr, ((S - lw) // 2, int(S * 0.5 - lh / 2) + 10), mask)
for d, sz in [('mdpi', 48), ('hdpi', 72), ('xhdpi', 96), ('xxhdpi', 144), ('xxxhdpi', 192)]:
    out = os.path.join(RES, 'mipmap-' + d); os.makedirs(out, exist_ok=True)
    ic = icon.resize((sz, sz), Image.LANCZOS); ic.save(os.path.join(out, 'ic_launcher.png'))
    r = ic.copy(); mk = Image.new('L', (sz, sz), 0); ImageDraw.Draw(mk).ellipse([0, 0, sz - 1, sz - 1], fill=255); r.putalpha(mk)
    r.save(os.path.join(out, 'ic_launcher_round.png'))
# adaptive foreground (432, content inside 66% safe zone)
FG = 432; fg = Image.new('RGBA', (FG, FG), (0, 0, 0, 0))
lw2 = 268; lh2 = int(cr.size[1] * lw2 / cr.size[0]); sm = cr.resize((lw2, lh2), Image.LANCZOS)
m2 = Image.new('L', (lw2, lh2), 0); ImageDraw.Draw(m2).rounded_rectangle([0, 0, lw2 - 1, lh2 - 1], radius=8, fill=255)
fg.paste(sm, ((FG - lw2) // 2, int(FG * 0.5 - lh2 / 2)), m2.filter(ImageFilter.GaussianBlur(2)))
fg.save(os.path.join(RES, 'mipmap-xxxhdpi/ic_launcher_foreground.png'))
print('assets written to', RES)
