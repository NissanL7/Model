#!/usr/bin/env python3
"""Build a per-category cover.png by montaging the actual model reference renders.
Genuine imagery: every tile is an offline render of a bundled GLB.
"""
import os, json, math
from PIL import Image, ImageDraw, ImageFont

REPO = "/home/user/Model"
OUT = os.path.join(REPO, "assets")
TILE = 220
PAD = 14
BG = (245, 246, 248, 255)

def font(sz):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, sz)
    return ImageFont.load_default()

def cover_for(cat, refs):
    n = min(6, len(refs))
    cols = 3
    rows = math.ceil(n / cols)
    W = cols * TILE + (cols + 1) * PAD
    H = rows * TILE + (rows + 1) * PAD + 56
    canvas = Image.new("RGBA", (W, H), BG)
    d = ImageDraw.Draw(canvas)
    d.text((PAD, 14), cat, font=font(24), fill=(30, 34, 40, 255))
    for i in range(n):
        r, c = divmod(i, cols)
        x = PAD + c * (TILE + PAD)
        y = 56 + PAD + r * (TILE + PAD)
        try:
            im = Image.open(refs[i]).convert("RGBA")
            im.thumbnail((TILE, TILE))
            tile = Image.new("RGBA", (TILE, TILE), (255, 255, 255, 255))
            tile.paste(im, ((TILE - im.width)//2, (TILE - im.height)//2), im)
            canvas.alpha_composite(tile, (x, y))
            d.rectangle([x, y, x+TILE-1, y+TILE-1], outline=(210, 212, 216, 255))
        except Exception as e:
            print("  cover tile fail", refs[i], e)
    canvas.convert("RGB").save(os.path.join(OUT, cat, "cover.png"))
    print("  cover", cat)

def main():
    man = json.load(open(os.path.join(REPO, "tools", "manifest.json")))
    for cat, meta in man.items():
        refs = [os.path.join(OUT, cat, it["ref"]) for it in meta["items"]]
        refs = [r for r in refs if os.path.exists(r)]
        if refs:
            cover_for(cat, refs)

if __name__ == "__main__":
    main()
