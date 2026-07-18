---
name: bg-cut
description: Remove the background from images locally. Use when the user wants to remove or delete a background, cut out a subject or person from a photo, make a transparent PNG, or batch-process a single image or a whole folder of images into cutouts.
---

# bg-cut

Remove image backgrounds with rembg, fully local. Outputs a transparent PNG beside each original.

## Steps

1. Get the target path from the user: a single image, or a folder for batch mode. If they haven't provided one, ask for it.
2. Run the script:

   ```bash
   python3 ~/.claude/skills/bg-cut/scripts/cut.py <path>
   ```

3. Report the output paths from the script's summary back to the user.

## Notes

- Output lands beside each original as `<name>.cutout.png` at the original resolution.
- Folders are processed in batch. Files that already have a cutout are skipped, so re-running is safe.
- The first run downloads the u2net model (~170 MB) to `~/.u2net` — warn the user if the first image seems slow.
- If dependencies are missing, install them first:

  ```bash
  pip install -r ~/.claude/skills/bg-cut/requirements.txt
  ```
