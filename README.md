# bg-cut

A Claude Code skill that **removes image backgrounds locally — no uploads, no paywalls, no resolution loss**.

<!-- TODO: capture the hero image.
     1. Pick a photo of yourself with a busy background (a thumbnail source works well).
     2. Run: python3 scripts/cut.py path/to/photo.jpg
     3. Put the original and the cutout side by side (cutout over a checkerboard
        or a solid color so the transparency is visible) and save it as
        assets/before-after.png at ~1200px wide. -->
![Before and after](assets/before-after.png)

Point it at any image and it will:

1. Load the original at full resolution.
2. Run the u2net segmentation model on your machine to detect the subject.
3. Save `<name>.cutout.png` — same resolution, transparent background — right beside the original.
4. Skip anything it already processed and print a summary of every output path.

## Why this exists

Every online background remover I tried is either an upload-your-photo-to-a-stranger service or free until you want the full-resolution result. I remove backgrounds constantly for my own channel's thumbnails, so I wanted something that runs on my machine, keeps the original resolution, and costs nothing per image. This is that tool, wired into Claude Code so I never leave the terminal.

## How it works

The script uses [rembg](https://github.com/danielgatis/rembg) with the u2net model — a salient-object segmentation network that predicts an alpha mask for the subject, which is then applied to the original image. Everything runs locally on CPU via onnxruntime; no image ever leaves your machine. The first run downloads the model (~170 MB) to `~/.u2net`. After that, expect roughly 2–5 seconds per image on an Apple Silicon Mac, plus a few seconds of model load at the start of each run.

## Requirements

Python 3.10–3.12 (onnxruntime doesn't ship wheels for the newest Python versions yet — if `pip install` fails on onnxruntime, that's why).

Install the dependencies into a venv inside the skill — system pythons are usually PEP 668-managed these days, so bare `pip install` fails anyway:

```bash
cd ~/.claude/skills/bg-cut
python3.10 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

The skill runs the script with `.venv/bin/python` when the venv exists.

Tested on macOS (Apple Silicon). Should work on Linux and Windows too — it's all CPU-based Python, no GPU required.

## Install

```bash
git clone https://github.com/ederchristian/bg-cut.git ~/.claude/skills/bg-cut
```

Restart Claude Code.

The skill triggers by natural language — "remove the background from this image", "cut out the person in ~/Desktop/me.png" — or explicitly via `/bg-cut`.

## Usage

```
> remove the background from ~/Desktop/thumbnails/me.jpg

Claude runs scripts/cut.py on the file:

  done  me.jpg -> me.cutout.png (3.2s)

  Processed 1, skipped 0, failed 0
    /Users/eder/Desktop/thumbnails/me.cutout.png
```

Point it at a folder instead and it processes every image in it, skipping any that already have a `.cutout.png`. Re-running on the same folder only processes new files.

## Repo structure

```
bg-cut/
├── SKILL.md          # skill definition Claude Code reads (triggers + steps)
├── scripts/
│   └── cut.py        # the actual background removal — single file, batch-aware
├── requirements.txt  # pinned dependencies
├── LICENSE           # MIT
└── README.md         # you are here
```

## License

MIT.

Built by [Eder Christian](https://ederchristian.com) — [X](https://x.com/ederchristian).
