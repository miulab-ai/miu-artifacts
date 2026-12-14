#!/usr/bin/env python3
"""Normalize an N-frame horizontal sprite strip into an evenly-spaced,
globally-scaled, bottom-center aligned sprite sheet + checkerboard preview.

Features:
- Splits an N-slot horizontal transparent strip into N frames (or accepts
  --cols / --rows for a grid sheet).
- Alpha-crops each frame using a configurable alpha threshold.
- Optional --lock-frame1 <seed.png> replaces frame 0 with an approved seed
  sprite so animations stay anchored to the hero idle frame.
- Computes ONE shared global scale factor across all frames so character
  proportions never breathe or jitter between frames.
- Places every frame bottom-center aligned inside uniform target cells
  (--cell WxH, default 256x256) with bottom padding (--pad-bottom).
- Writes the normalized transparent PNG/WebP strip plus a checkerboard
  preview contact sheet (*_preview.png) with cell guides and frame indices.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from typing import List, Optional, Tuple

from PIL import Image, ImageDraw


def parse_size(spec: str) -> Tuple[int, int]:
    parts = spec.lower().split("x")
    if len(parts) == 1:
        n = int(parts[0])
        return n, n
    if len(parts) == 2:
        return int(parts[0]), int(parts[1])
    raise argparse.ArgumentTypeError(f"Invalid size {spec!r}; expected WxH or N")


def alpha_bbox(im: Image.Image, threshold: int) -> Optional[Tuple[int, int, int, int]]:
    rgba = im.convert("RGBA")
    alpha = rgba.getchannel("A")
    mask = alpha.point(lambda a: 255 if a > threshold else 0)
    return mask.getbbox()


def split_slots(im: Image.Image, cols: int, rows: int) -> List[Image.Image]:
    w, h = im.size
    frames: List[Image.Image] = []
    for r in range(rows):
        y0 = round(r * h / rows)
        y1 = round((r + 1) * h / rows)
        for c in range(cols):
            x0 = round(c * w / cols)
            x1 = round((c + 1) * w / cols)
            frames.append(im.crop((x0, y0, x1, y1)))
    return frames


def make_checkerboard(width: int, height: int, tile: int = 16) -> Image.Image:
    bg = Image.new("RGBA", (width, height), (236, 239, 244, 255))
    draw = ImageDraw.Draw(bg)
    dark = (212, 217, 224, 255)
    for y in range(0, height, tile):
        for x in range(0, width, tile):
            if ((x // tile) + (y // tile)) % 2 == 1:
                draw.rectangle((x, y, x + tile - 1, y + tile - 1), fill=dark)
    return bg


def normalize_strip(
    src_path: str,
    out_path: str,
    *,
    frames_count: int,
    rows: int = 1,
    cell_size: Tuple[int, int] = (256, 256),
    pad_x: int = 16,
    pad_top: int = 16,
    pad_bottom: int = 12,
    alpha_threshold: int = 12,
    lock_frame1: Optional[str] = None,
    preview_path: Optional[str] = None,
    webp_quality: int = 86,
) -> dict:
    src = Image.open(src_path).convert("RGBA")
    cols = frames_count
    raw_frames = split_slots(src, cols, rows)

    if lock_frame1:
        seed = Image.open(lock_frame1).convert("RGBA")
        raw_frames[0] = seed

    cropped: List[Optional[Image.Image]] = []
    max_w = 1
    max_h = 1
    for fr in raw_frames:
        box = alpha_bbox(fr, alpha_threshold)
        if box is None:
            cropped.append(None)
            continue
        sub = fr.crop(box)
        cropped.append(sub)
        max_w = max(max_w, sub.width)
        max_h = max(max_h, sub.height)

    cell_w, cell_h = cell_size
    avail_w = max(1, cell_w - pad_x * 2)
    avail_h = max(1, cell_h - pad_top - pad_bottom)

    # ONE shared global scale across every frame so proportions stay locked.
    global_scale = min(avail_w / max_w, avail_h / max_h)

    total = len(cropped)
    out_strip = Image.new("RGBA", (cell_w * total, cell_h), (0, 0, 0, 0))
    placements = []

    for idx, sub in enumerate(cropped):
        if sub is None:
            placements.append({"frame": idx, "empty": True})
            continue
        new_w = max(1, round(sub.width * global_scale))
        new_h = max(1, round(sub.height * global_scale))
        resized = sub.resize((new_w, new_h), Image.Resampling.LANCZOS)
        # Bottom-center alignment inside the cell.
        dx = idx * cell_w + (cell_w - new_w) // 2
        dy = cell_h - pad_bottom - new_h
        out_strip.alpha_composite(resized, (dx, dy))
        placements.append({
            "frame": idx,
            "srcSize": [sub.width, sub.height],
            "scaledSize": [new_w, new_h],
            "offset": [dx - idx * cell_w, dy],
        })

    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    ext = os.path.splitext(out_path)[1].lower()
    if ext == ".webp":
        out_strip.save(out_path, "WEBP", quality=webp_quality, method=6)
    else:
        out_strip.save(out_path, "PNG", optimize=True)

    # Checkerboard contact-sheet preview with cell boundaries, baseline & frame indices.
    if preview_path is None:
        stem, _ = os.path.splitext(out_path)
        preview_path = f"{stem}_preview.png"
    preview = make_checkerboard(out_strip.width, out_strip.height, tile=16)
    preview.alpha_composite(out_strip, (0, 0))
    draw = ImageDraw.Draw(preview)
    baseline_y = cell_h - pad_bottom
    draw.line([(0, baseline_y), (out_strip.width, baseline_y)], fill=(20, 34, 71, 180), width=1)
    for idx in range(total):
        x0 = idx * cell_w
        if idx > 0:
            draw.line([(x0, 0), (x0, cell_h)], fill=(185, 28, 28, 160), width=1)
        cx = x0 + cell_w // 2
        draw.line([(cx, baseline_y - 6), (cx, baseline_y + 6)], fill=(20, 34, 71, 200), width=1)
        draw.rectangle((x0 + 4, 4, x0 + 34, 22), fill=(20, 34, 71, 210))
        draw.text((x0 + 9, 7), f"#{idx + 1}", fill=(234, 254, 103, 255))
    preview.convert("RGB").save(preview_path, "PNG", optimize=True)

    return {
        "input": os.path.abspath(src_path),
        "output": os.path.abspath(out_path),
        "preview": os.path.abspath(preview_path),
        "frames": total,
        "cell": [cell_w, cell_h],
        "globalScale": round(global_scale, 4),
        "lockedFrame1": os.path.abspath(lock_frame1) if lock_frame1 else None,
        "placements": placements,
    }


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(description="Normalize a sprite strip with shared global scale and bottom-center alignment.")
    ap.add_argument("input", help="Source transparent sprite strip/grid image (PNG/WebP)")
    ap.add_argument("output", help="Destination normalized horizontal strip (.png or .webp)")
    ap.add_argument("--frames", "-n", type=int, required=True, help="Number of columns (slots) per row")
    ap.add_argument("--rows", type=int, default=1, help="Number of rows in source grid (default: 1)")
    ap.add_argument("--cell", type=parse_size, default=(256, 256), help="Output cell size WxH or N (default: 256x256)")
    ap.add_argument("--pad-x", type=int, default=16, help="Horizontal margin inside each cell (default: 16)")
    ap.add_argument("--pad-top", type=int, default=16, help="Top margin inside each cell (default: 16)")
    ap.add_argument("--pad-bottom", type=int, default=12, help="Bottom baseline padding inside each cell (default: 12)")
    ap.add_argument("--alpha-threshold", type=int, default=12, help="Alpha threshold for tight crop (default: 12)")
    ap.add_argument("--lock-frame1", default=None, help="Optional seed PNG/WebP to lock as frame 1")
    ap.add_argument("--preview", default=None, help="Optional checkerboard preview output PNG path")
    ap.add_argument("--quality", type=int, default=86, help="WebP quality when output ends with .webp (default: 86)")
    args = ap.parse_args(argv)

    info = normalize_strip(
        args.input,
        args.output,
        frames_count=args.frames,
        rows=args.rows,
        cell_size=args.cell,
        pad_x=args.pad_x,
        pad_top=args.pad_top,
        pad_bottom=args.pad_bottom,
        alpha_threshold=args.alpha_threshold,
        lock_frame1=args.lock_frame1,
        preview_path=args.preview,
        webp_quality=args.quality,
    )
    print(json.dumps(info, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
