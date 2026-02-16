#!/usr/bin/env python3
"""
Crops galaxy/space-body images to a tight bounding box around the main object,
keeping a configurable proportional margin.

Usage:
    python imagecut.py INPUT_FOLDER OUTPUT_FOLDER [--margin 0.2] [--threshold 15]
"""

import argparse
import os
import sys

import numpy as np
from PIL import Image
from scipy import ndimage


def find_main_body_bbox(img_array: np.ndarray, threshold: int) -> tuple[int, int, int, int]:
    """Return (y_min, y_max, x_min, x_max) of the largest bright connected component."""
    if img_array.ndim == 3:
        gray = np.mean(img_array, axis=2)
    else:
        gray = img_array.astype(float)

    mask = gray > threshold
    labeled, n_features = ndimage.label(mask)

    if n_features == 0:
        h, w = gray.shape
        return 0, h, 0, w

    # Pick the largest connected component
    component_sizes = ndimage.sum(mask, labeled, range(1, n_features + 1))
    largest = np.argmax(component_sizes) + 1
    component_mask = labeled == largest

    ys, xs = np.where(component_mask)
    return int(ys.min()), int(ys.max()), int(xs.min()), int(xs.max())


def crop_with_margin(img: Image.Image, margin: float, threshold: int) -> Image.Image:
    """Crop image around the main body with a proportional margin."""
    arr = np.array(img)
    y_min, y_max, x_min, x_max = find_main_body_bbox(arr, threshold)

    body_h = y_max - y_min
    body_w = x_max - x_min

    pad_y = int(body_h * margin)
    pad_x = int(body_w * margin)

    h, w = arr.shape[:2]
    crop_y_min = max(0, y_min - pad_y)
    crop_y_max = min(h, y_max + pad_y)
    crop_x_min = max(0, x_min - pad_x)
    crop_x_max = min(w, x_max + pad_x)

    return img.crop((crop_x_min, crop_y_min, crop_x_max, crop_y_max))


def process_folder(input_folder: str, output_folder: str, margin: float, threshold: int):
    os.makedirs(output_folder, exist_ok=True)

    extensions = {".png", ".jpg", ".jpeg", ".tif", ".tiff", ".bmp"}

    for root, _, files in os.walk(input_folder):
        rel = os.path.relpath(root, input_folder)
        out_dir = os.path.join(output_folder, rel)
        os.makedirs(out_dir, exist_ok=True)

        for fname in sorted(files):
            if os.path.splitext(fname)[1].lower() not in extensions:
                continue
            src = os.path.join(root, fname)
            dst = os.path.join(out_dir, fname)

            try:
                img = Image.open(src).convert("RGB")
                cropped = crop_with_margin(img, margin, threshold)
                cropped.save(dst)
                print(f"  {os.path.relpath(src, input_folder)} "
                      f"({img.size[0]}x{img.size[1]} -> {cropped.size[0]}x{cropped.size[1]})")
            except Exception as e:
                print(f"  SKIP {fname}: {e}", file=sys.stderr)


def main():
    parser = argparse.ArgumentParser(
        description="Crop galaxy images to a tight box around the main body.")
    parser.add_argument("input_folder", help="Folder with source images (searched recursively)")
    parser.add_argument("output_folder", help="Destination folder for cropped images")
    parser.add_argument("--margin", type=float, default=0.2,
                        help="Proportional margin around the body (0.2 = 20%% of body size, default: 0.2)")
    parser.add_argument("--threshold", type=int, default=15,
                        help="Brightness threshold (0-255) to separate body from background (default: 15)")
    args = parser.parse_args()

    print(f"margin={args.margin}, threshold={args.threshold}")
    process_folder(args.input_folder, args.output_folder, args.margin, args.threshold)
    print("Done.")


if __name__ == "__main__":
    main()
