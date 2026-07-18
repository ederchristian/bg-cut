#!/usr/bin/env python3
"""Remove image backgrounds with rembg.

Takes a single image or a folder. Writes <name>.cutout.png beside each
original at the same resolution. Already-processed files are skipped.
"""

import argparse
import sys
import time
from pathlib import Path

IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tif", ".tiff"}
CUTOUT_SUFFIX = ".cutout.png"


def collect_images(target: Path) -> list[Path]:
    if target.is_file():
        return [target]
    return sorted(
        entry
        for entry in target.iterdir()
        if entry.is_file()
        and entry.suffix.lower() in IMAGE_EXTENSIONS
        and not entry.name.endswith(CUTOUT_SUFFIX)
    )


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Remove image backgrounds. Outputs <name>.cutout.png beside each original."
    )
    parser.add_argument("path", help="Path to an image file, or a folder for batch mode")
    args = parser.parse_args()

    target = Path(args.path).expanduser().resolve()
    if not target.exists():
        print(f"Error: {target} does not exist")
        return 1

    images = collect_images(target)
    if not images:
        print(f"No images found in {target}")
        return 1

    try:
        from PIL import Image
        from rembg import new_session, remove
    except ImportError as exc:
        print(f"Missing dependency: {exc.name}")
        print("Install with: pip install -r requirements.txt")
        return 1

    session = new_session("u2net")

    processed: list[Path] = []
    skipped: list[Path] = []
    failed: list[Path] = []

    for image_path in images:
        output_path = image_path.parent / f"{image_path.stem}{CUTOUT_SUFFIX}"
        if output_path.exists():
            skipped.append(image_path)
            print(f"skip  {image_path.name} ({output_path.name} already exists)")
            continue

        start = time.perf_counter()
        try:
            with Image.open(image_path) as original:
                cutout = remove(original, session=session)
            cutout.save(output_path)
        except Exception as exc:
            failed.append(image_path)
            print(f"fail  {image_path.name}: {exc}")
            continue

        elapsed = time.perf_counter() - start
        processed.append(output_path)
        print(f"done  {image_path.name} -> {output_path.name} ({elapsed:.1f}s)")

    print()
    print(f"Processed {len(processed)}, skipped {len(skipped)}, failed {len(failed)}")
    for output_path in processed:
        print(f"  {output_path}")

    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
