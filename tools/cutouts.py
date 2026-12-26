"""Clean, trim and compress the transparent product images from the Stitch design.

Run from the project root:  python tools/cutouts.py
"""
from PIL import Image, ImageChops, ImageDraw

# Outlines that cut away the ragged white floor left around two of the products.
WASHER = [(240, 175), (780, 175), (768, 796), (750, 803), (747, 815), (724, 815), (720, 805), (385, 830),
          (378, 843), (352, 842), (275, 793), (255, 782)]
SOLAR = [(310, 0), (660, 0), (645, 30), (500, 312), (512, 325), (508, 356), (760, 354), (800, 375), (795, 640),
         (708, 645), (706, 675), (646, 672), (644, 641), (577, 638), (577, 670), (541, 670), (541, 628),
         (478, 612), (478, 590), (492, 365), (476, 365), (365, 600), (342, 668), (30, 630), (8, 612)]

ITEMS = {"washer": (2, WASHER), "tv": (3, None), "aircon": (4, None),
         "oven": (5, None), "solar": (6, SOLAR), "fridge": (7, None)}

for name, (n, outline) in ITEMS.items():
    im = Image.open(f"images/source/stitch/image_{n}.png").convert("RGBA")
    alpha = im.getchannel("A")
    if outline:
        mask = Image.new("L", (im.width * 4, im.height * 4))
        ImageDraw.Draw(mask).polygon([(x * 4, y * 4) for x, y in outline], fill=255)
        alpha = ImageChops.multiply(alpha, mask.resize(im.size, Image.LANCZOS))
        im.putalpha(alpha)
    im = im.crop(alpha.point(lambda a: 255 if a > 128 else 0).getbbox())
    im.thumbnail((900, 900), Image.LANCZOS)
    im.save(f"images/cutout-{name}.webp", quality=86, method=6)
    print(name, im.size)
