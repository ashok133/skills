#!/usr/bin/env python3
"""Inspect image integrity and generate upscaled 400%-zoom audit crops into a scratch directory.

Pure Python + Pillow (no numpy required).

Optional --regions JSON format:
[
  {"name": "face_left", "box": [x1, y1, x2, y2]},
  {"name": "hand_fg", "box": [0.42, 0.55, 0.56, 0.72]}
]
Coordinates <= 1.0 are treated as normalized fractions; values > 1 are pixels.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from PIL import Image


def check_white_border(img: Image.Image, threshold: int = 248) -> dict[str, bool]:
    rgb = img.convert("RGB")
    w, h = rgb.size
    px = rgb.load()

    def strip_is_white(coords: list[tuple[int, int]]) -> bool:
        white = sum(1 for x, y in coords if px[x, y][0] >= threshold and px[x, y][1] >= threshold and px[x, y][2] >= threshold)
        return (white / max(1, len(coords))) >= 0.95

    step_x = max(1, w // 200)
    step_y = max(1, h // 200)
    return {
        "top": strip_is_white([(x, 1) for x in range(0, w, step_x)]),
        "bottom": strip_is_white([(x, h - 2) for x in range(0, w, step_x)]),
        "left": strip_is_white([(1, y) for y in range(0, h, step_y)]),
        "right": strip_is_white([(w - 2, y) for y in range(0, h, step_y)]),
    }


def resolve_box(raw_box: list[float], w: int, h: int) -> tuple[int, int, int, int]:
    x1, y1, x2, y2 = raw_box
    if max(raw_box) <= 1.0 and min(raw_box) >= 0.0:
        x1, x2 = x1 * w, x2 * w
        y1, y2 = y1 * h, y2 * h
    ix1 = max(0, min(w - 1, int(round(min(x1, x2)))))
    iy1 = max(0, min(h - 1, int(round(min(y1, y2)))))
    ix2 = max(ix1 + 1, min(w, int(round(max(x1, x2)))))
    iy2 = max(iy1 + 1, min(h, int(round(max(y1, y2)))))
    return ix1, iy1, ix2, iy2


def default_regions(w: int, h: int) -> list[dict[str, Any]]:
    regions = [
        {"name": "quad_top_left", "box": [0.0, 0.0, 0.5, 0.5]},
        {"name": "quad_top_right", "box": [0.5, 0.0, 1.0, 0.5]},
        {"name": "quad_bottom_left", "box": [0.0, 0.5, 0.5, 1.0]},
        {"name": "quad_bottom_right", "box": [0.5, 0.5, 1.0, 1.0]},
    ]
    if w / max(1, h) >= 1.6:
        regions.append({"name": "center_gutter", "box": [0.44, 0.0, 0.56, 1.0]})
    return regions


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate image metadata and save zoomed audit crops.")
    parser.add_argument("--image", required=True, type=Path, help="Path to candidate image.")
    parser.add_argument("--out-dir", required=True, type=Path, help="Scratch directory to write crop PNGs.")
    parser.add_argument("--regions", type=Path, help="Optional JSON list of {name, box} regions to crop.")
    parser.add_argument("--min-dim", type=int, default=480, help="Upscale small crops so shortest side >= min-dim (default 480).")
    parser.add_argument("--max-scale", type=int, default=4, help="Maximum upscale factor for tiny crops (default 4).")
    args = parser.parse_args()

    img = Image.open(args.image)
    w, h = img.size
    borders = check_white_border(img)

    if args.regions:
        regions = json.loads(args.regions.read_text(encoding="utf-8"))
    else:
        regions = default_regions(w, h)

    args.out_dir.mkdir(parents=True, exist_ok=True)
    saved: list[dict[str, Any]] = []

    for idx, region in enumerate(regions):
        name = str(region.get("name", f"crop_{idx + 1}")).replace("/", "_")
        box = resolve_box(region["box"], w, h)
        crop = img.crop(box)
        cw, ch = crop.size
        scale = 1.0
        shortest = min(cw, ch)
        if shortest < args.min_dim:
            scale = min(float(args.max_scale), args.min_dim / max(1, shortest))
            crop = crop.resize((int(round(cw * scale)), int(round(ch * scale))), Image.Resampling.LANCZOS)

        out_file = args.out_dir / f"{args.image.stem}__{name}.png"
        crop.save(out_file)
        saved.append(
            {
                "name": name,
                "box": list(box),
                "scale": round(scale, 2),
                "path": str(out_file),
            }
        )

    report = {
        "image": str(args.image),
        "width": w,
        "height": h,
        "aspect_ratio": round(w / max(1, h), 4),
        "mode": img.mode,
        "possible_white_borders": borders,
        "crops": saved,
    }
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
