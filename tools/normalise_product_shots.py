#!/usr/bin/env python3
"""Put every product photograph on one canvas at one scale.

Every HomeMaster module is a DIN-rail unit of the same height, so the honest
normalisation is a constant *content height*: the housing occupies the same
number of pixels in every picture, and the width then shows how wide the module
really is. A 9-module MiniPLC looks wide next to a 1-module MicroPLC because it
is wide.

Run from the root of the homemaster-dev checkout, branch `site`:

    python3 tools/normalise_product_shots.py

Writes _shared/products/<module>.webp, eleven files.

Why the sources differ: eight modules already have a clean 2000x1000
transparent export. Three do not — MiniPLC and the OpenTherm gateway sit on an
opaque white canvas of another size, and the MicroPLC picture in use is an
86x204 thumbnail, which is why it is the blurred one on the page. For those
three the script starts from the high-resolution originals that are already in
the repository.

Do not substitute MiniPLC/Images/miniplc_site.png for Photo1.png. Its housing
measures 1.57 wide-to-high against 1.80 for ALM-173-R1 and STR-3221-R1, which
are the same physical size — it is a different framing and would put the module
at the wrong scale.
"""
import os
from collections import deque

from PIL import Image
import numpy as np

CANVAS = (1600, 800)
CONTENT_H = 584          # 73% of the canvas height, which is what the good eight use
QUALITY = 90

SOURCES = {
    "AIO-422-R1":        "AIO-422-R1/Images/photo1_512kb.png",
    "ALM-173-R1":        "ALM-173-R1/Images/photo1_512kb.png",
    "DIM-420-R1":        "DIM-420-R1/Images/photo1_512kb.png",
    "DIO-430-R1":        "DIO-430-R1/Images/photo1_512kb.png",
    "ENM-223-R1":        "ENM-223-R1/Images/photo1_512kb.png",
    "RGB-621-R1":        "RGB-621-R1/Images/photo1_512kb.png",
    "STR-3221-R1":       "STR-3221-R1/Images/photo1_512kb.png",
    "WLD-521-R1":        "WLD-521-R1/Images/photo1_512kb.png",
    # the three that do not match the set
    "MiniPLC":           "MiniPLC/Images/Photo1.png",
    "MicroPLC":          "MicroPLC/Images/microplc_1600x1600.png",
    "OpenthermGateway":  "OpenthermGateway/Images/opentherm_render.png",
}

# the housing's width-to-height, measured on the sources; a result that drifts
# from these by more than 0.03 means the wrong source file was picked up
EXPECTED = {
    "AIO-422-R1": 0.78, "ALM-173-R1": 1.80, "DIM-420-R1": 0.79, "DIO-430-R1": 0.77,
    "ENM-223-R1": 0.77, "RGB-621-R1": 0.59, "STR-3221-R1": 1.80, "WLD-521-R1": 0.78,
    "MiniPLC": 1.81, "MicroPLC": 0.46, "OpenthermGateway": 0.43,
}


def cutout(im, threshold=238):
    """Make a near-white background transparent, but only where it is connected
    to the border, so white printing on the front panel survives."""
    im = im.convert("RGBA")
    a = np.array(im)
    if a[..., 3].min() < 255:
        return im                      # already has an alpha channel
    near_white = a[..., :3].mean(axis=2) >= threshold
    h, w = near_white.shape
    seen = np.zeros_like(near_white, dtype=bool)
    q = deque()
    for x in range(w):
        for y in (0, h - 1):
            if near_white[y, x] and not seen[y, x]:
                seen[y, x] = True
                q.append((y, x))
    for y in range(h):
        for x in (0, w - 1):
            if near_white[y, x] and not seen[y, x]:
                seen[y, x] = True
                q.append((y, x))
    while q:
        y, x = q.popleft()
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            ny, nx = y + dy, x + dx
            if 0 <= ny < h and 0 <= nx < w and near_white[ny, nx] and not seen[ny, nx]:
                seen[ny, nx] = True
                q.append((ny, nx))
    a[..., 3] = np.where(seen, 0, 255)
    return Image.fromarray(a, "RGBA")


def main():
    os.makedirs("_shared/products", exist_ok=True)
    failures = []
    print(f"{'module':20} {'content':>12} {'ratio':>6} {'expected':>9} {'kB':>5}")
    for name, src in sorted(SOURCES.items()):
        if not os.path.exists(src):
            failures.append(f"{name}: source missing, {src}")
            continue
        im = cutout(Image.open(src))
        bbox = im.split()[-1].getbbox()
        content = im.crop(bbox)
        scale = CONTENT_H / content.height
        content = content.resize(
            (max(1, round(content.width * scale)), CONTENT_H), Image.LANCZOS)
        canvas = Image.new("RGBA", CANVAS, (255, 255, 255, 0))
        canvas.paste(content,
                     ((CANVAS[0] - content.width) // 2,
                      (CANVAS[1] - CONTENT_H) // 2),
                     content)
        out = f"_shared/products/{name}.webp"
        canvas.save(out, quality=QUALITY, method=6)
        ratio = content.width / content.height
        want = EXPECTED[name]
        flag = "" if abs(ratio - want) <= 0.03 else "   <-- WRONG SOURCE?"
        if flag:
            failures.append(f"{name}: housing ratio {ratio:.2f}, expected {want:.2f}")
        print(f"{name:20} {f'{content.width}x{content.height}':>12} "
              f"{ratio:>6.2f} {want:>9.2f} {os.path.getsize(out)//1024:>5}{flag}")

    if failures:
        print("\nFAILED:")
        for f in failures:
            print("  " + f)
        raise SystemExit(1)
    print("\nAll eleven at content height "
          f"{CONTENT_H} on a {CANVAS[0]}x{CANVAS[1]} canvas.")


if __name__ == "__main__":
    main()
