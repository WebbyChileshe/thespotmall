"""Cut clean, text-free website images out of the Facebook originals.

Run from the project root:  python tools/crop_images.py
Boxes are (left, top, right, bottom) in pixels of the original.
"""
from collections import deque
from PIL import Image

CROPS = {
    "storefront": ("storefront", (0, 460, 1080, 1270)),
}

for name, (src, box) in CROPS.items():
    im = Image.open(f"images/source/{src}.jpg").convert("RGB").crop(box)
    im.save(f"images/{name}.jpg", quality=86, optimize=True, progressive=True)

# Logo: lift it off the pale flyer background by flood-filling in from the edges.
logo = Image.open("images/source/slushy.jpg").convert("RGBA").crop((62, 8, 298, 250))
w, h = logo.size
px = logo.load()
pale = lambda p: min(p[:3]) > 175
queue = deque([(x, y) for x in range(w) for y in (0, h - 1)] + [(x, y) for y in range(h) for x in (0, w - 1)])
seen = set(queue)
while queue:
    x, y = queue.popleft()
    if not pale(px[x, y]):
        continue
    px[x, y] = (255, 255, 255, 0)
    for n in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
        if 0 <= n[0] < w and 0 <= n[1] < h and n not in seen:
            seen.add(n)
            queue.append(n)
logo.paste((0, 0, 0, 0), (0, 0, 24, 34))  # stray flyer corner
logo.crop(logo.getbbox()).save("images/logo.png", optimize=True)
