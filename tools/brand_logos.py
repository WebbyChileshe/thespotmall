"""Extract the Defy and Marzotti logos from the shop's flyers.

The other logos in images/brands/ are SVG files from Wikimedia Commons.
"""
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent / "images"


def extract(name, source, box, erase=None):
    """Turn the coloured ink of a flat logo into a transparent image."""
    rgb = np.asarray(Image.open(ROOT / "source" / source).convert("RGB").crop(box)).astype(float)
    strength = rgb.max(axis=2) - rgb.min(axis=2)
    alpha = np.clip((strength - 60) / 90, 0, 1)
    if erase:  # part of the flyer's artwork inside the box
        left, top, right, bottom = erase
        alpha[top:bottom, left:right] = 0
    out = np.zeros((*alpha.shape, 4), np.uint8)
    green = rgb[:, :, 1] > rgb[:, :, 0]
    solid = alpha > 0.95
    for ink in (green, ~green):
        if (ink & solid).any():
            out[ink, :3] = np.median(rgb[ink & solid], axis=0)
    out[:, :, 3] = alpha * 255
    image = Image.fromarray(out)
    image = image.crop(image.getchannel("A").point(lambda a: 255 * (a > 40)).getbbox())
    image.save(ROOT / "brands" / f"{name}.webp", lossless=True)
    print(name, image.size)


if __name__ == "__main__":
    extract("defy", "cooker.jpg", (568, 311, 836, 408))
    extract("marzotti", "small-appliances.jpg", (902, 18, 1222, 116), erase=(0, 40, 54, 98))
