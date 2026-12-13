#!/usr/bin/env python3
"""Render translucent color-coded bounding boxes and numbered edit comments onto an image.

Pure Python + Pillow (no numpy required). Produces an annotated spatial guide image
intended to be sent alongside the clean base image for surgical image-edit API calls.

Spec JSON format (array of objects):
[
  {
    "id": 1,
    "box": [x1, y1, x2, y2],
    "label": "Short edit comment",
    "color": "RED"
  }
]
Coordinates may be pixels (int/float > 1) or normalized [0..1] fractions if --normalized is set.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw, ImageFont

PALETTE: list[tuple[str, tuple[int, int, int]]] = [
    ("RED", (235, 59, 90)),
    ("CYAN", (15, 185, 177)),
    ("GREEN", (32, 191, 107)),
    ("AMBER", (247, 183, 49)),
    ("MAGENTA", (165, 94, 234)),
    ("BLUE", (56, 103, 214)),
]
COLOR_BY_NAME = {name: rgb for name, rgb in PALETTE}


def load_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = [
        "/System/Library/Fonts/Helvetica.ttc",
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        "/System/Library/Fonts/SFNS.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ]
    for candidate in candidates:
        if Path(candidate).exists():
            try:
                return ImageFont.truetype(candidate, size=size)
            except OSError:
                continue
    return ImageFont.load_default()


def resolve_box(raw_box: list[float], width: int, height: int, normalized: bool) -> tuple[int, int, int, int]:
    x1, y1, x2, y2 = raw_box
    if normalized or (max(raw_box) <= 1.0 and min(raw_box) >= 0.0):
        x1, x2 = x1 * width, x2 * width
        y1, y2 = y1 * height, y2 * height
    ix1 = max(0, min(width - 1, int(round(min(x1, x2)))))
    iy1 = max(0, min(height - 1, int(round(min(y1, y2)))))
    ix2 = max(ix1 + 1, min(width - 1, int(round(max(x1, x2)))))
    iy2 = max(iy1 + 1, min(height - 1, int(round(max(y1, y2)))))
    return ix1, iy1, ix2, iy2


def render_guide(
    base_path: Path,
    edits: list[dict[str, Any]],
    out_path: Path,
    normalized: bool = False,
    fill_alpha: int = 32,
    line_width: int = 4,
) -> list[dict[str, Any]]:
    base = Image.open(base_path).convert("RGBA")
    width, height = base.size
    overlay = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)

    font_size = max(14, min(26, int(round(min(width, height) * 0.022))))
    font = load_font(font_size)
    legend: list[dict[str, Any]] = []

    for idx, item in enumerate(edits):
        edit_id = item.get("id", idx + 1)
        color_name = str(item.get("color", "")).upper()
        if color_name in COLOR_BY_NAME:
            rgb = COLOR_BY_NAME[color_name]
        else:
            color_name, rgb = PALETTE[idx % len(PALETTE)]

        x1, y1, x2, y2 = resolve_box(item["box"], width, height, normalized)
        label = str(item.get("label", "")).strip()
        badge_text = f"#{edit_id}: {label}" if label else f"#{edit_id}"

        # Subtle translucent tint + crisp border so underlying pixels stay visible.
        draw.rectangle([x1, y1, x2, y2], fill=(*rgb, fill_alpha), outline=(*rgb, 235), width=line_width)

        # Position callout badge just above the box, falling back below or inside top-left.
        pad_x, pad_y = 8, 4
        bbox = draw.textbbox((0, 0), badge_text, font=font)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        bw, bh = tw + 2 * pad_x, th + 2 * pad_y

        bx = min(max(4, x1), max(4, width - bw - 4))
        if y1 - bh - 4 >= 4:
            by = y1 - bh - 4
        elif y2 + bh + 4 <= height - 4:
            by = y2 + 4
        else:
            by = min(max(4, y1 + 4), max(4, height - bh - 4))

        draw.rounded_rectangle(
            [bx, by, bx + bw, by + bh],
            radius=6,
            fill=(*rgb, 220),
            outline=(255, 255, 255, 230),
            width=2,
        )
        draw.text((bx + pad_x - bbox[0], by + pad_y - bbox[1]), badge_text, fill=(255, 255, 255, 255), font=font)

        legend.append(
            {
                "id": edit_id,
                "color": color_name,
                "box": [x1, y1, x2, y2],
                "label": label,
            }
        )

    out_path.parent.mkdir(parents=True, exist_ok=True)
    composite = Image.alpha_composite(base, overlay).convert("RGB")
    composite.save(out_path)
    return legend


def main() -> None:
    parser = argparse.ArgumentParser(description="Overlay numbered translucent edit boxes and comments onto an image.")
    parser.add_argument("--base", required=True, type=Path, help="Path to clean base image.")
    parser.add_argument("--spec", required=True, type=Path, help="Path to JSON file listing edit boxes and comments.")
    parser.add_argument("--out", required=True, type=Path, help="Output path for annotated guide PNG.")
    parser.add_argument("--normalized", action="store_true", help="Treat box coordinates as normalized [0..1] values.")
    parser.add_argument("--fill-alpha", type=int, default=32, help="Translucent fill alpha (0-255, default 32).")
    parser.add_argument("--line-width", type=int, default=4, help="Bounding box border width in px (default 4).")
    args = parser.parse_args()

    edits = json.loads(args.spec.read_text(encoding="utf-8"))
    if not isinstance(edits, list) or not edits:
        raise SystemExit("Spec JSON must be a non-empty list of edit objects.")

    legend = render_guide(
        base_path=args.base,
        edits=edits,
        out_path=args.out,
        normalized=args.normalized,
        fill_alpha=args.fill_alpha,
        line_width=args.line_width,
    )
    print(json.dumps({"guide": str(args.out), "edits": legend}, indent=2))


if __name__ == "__main__":
    main()
