# /// script
# dependencies = ["pillow"]
# ///
"""Rebuild the Verdigris images in assets/img from the Verdigris repo:
uv run tools/build_verdigris_assets.py [path-to-moss-and-ember]"""
import sys
from pathlib import Path
from PIL import Image

VG = Path(sys.argv[1] if len(sys.argv) > 1 else Path.home() / "git/moss-and-ember")
OUT = Path(__file__).resolve().parents[1] / "assets/img"
OUT.mkdir(parents=True, exist_ok=True)
BOOK = VG / "tabletop/book/assets"
HEROES = VG / "art/premades-concepts"


def jpg(src, name, w, q=80):
    im = Image.open(src).convert("RGB")
    if im.width > w:
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(OUT / name, quality=q, optimize=True, progressive=True)


for src, name in {
    "opener-02-the-world": "thale",
    "banner-kettle": "kettle",
    "opener-the-lazaret": "latten",
    "opener-09-the-hollow-watch": "hollow-watch",
    "opener-11-acts-two-and-three": "scald",
}.items():
    jpg(BOOK / f"{src}.jpg", f"vg-place-{name}.jpg", 1200, q=78)

# Newest portrait of each premade hero (Lomet: the picked redesign, option A).
for h in ("thea", "dorcas", "hester", "piran", "yngvar", "loveday", "barty"):
    src = sorted((HEROES / h).glob("portrait-v*.png"))[-1]
    jpg(src, f"vg-hero-{h}.jpg", 400, q=82)
jpg(HEROES / "lomet/redesign-portrait-a.png", "vg-hero-lomet.jpg", 400, q=82)

for f in sorted(OUT.glob("vg-*")):
    print(f"{f.stat().st_size // 1024:5d} KB  {f.name}")
