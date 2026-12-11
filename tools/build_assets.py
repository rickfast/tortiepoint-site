# /// script
# dependencies = ["pillow"]
# ///
"""Rebuild assets/img from the Root Access repo:  uv run tools/build_assets.py [path-to-root-access]"""
import sys
from pathlib import Path
from PIL import Image

RA = Path(sys.argv[1] if len(sys.argv) > 1 else Path.home() / "git/scratch/root-access")
OUT = Path(__file__).resolve().parents[1] / "assets/img"
OUT.mkdir(parents=True, exist_ok=True)
BOOK = RA / "tabletop/book/assets"
SPLASH = RA / "unity/Assets/RootAccess/Resources/UI/Splash"


def fit(im, w=None, h=None):
    if w and im.width > w:
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    if h and im.height > h:
        im = im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
    return im


def jpg(src, name, w, q=82, crop=None):
    im = Image.open(src).convert("RGB")
    if crop:
        im = im.crop(crop(im))
    fit(im, w).save(OUT / name, quality=q, optimize=True, progressive=True)


def cat(src, name, size):
    """The cat's head alone: everything above the wordmark, trimmed."""
    im = Image.open(src).convert("RGBA")
    a = im.getchannel("A")
    rows = [y for y in range(im.height) if a.crop((0, y, im.width, y + 1)).getbbox()]
    # the head ends at the first empty band of rows below it
    end = next((y for i, y in enumerate(rows[:-1]) if rows[i + 1] - y > 4), rows[-1])
    head = im.crop((0, rows[0], im.width, end + 1))
    head = head.crop(head.getchannel("A").getbbox())
    side = max(head.size)
    sq = Image.new("RGBA", (side, side))
    sq.paste(head, ((side - head.width) // 2, (side - head.height) // 2))
    sq.resize((size, size), Image.LANCZOS).save(OUT / name)


cat(SPLASH / "tortiepoint-open.png", "cat.png", 256)
cat(SPLASH / "tortiepoint-wink.png", "cat-wink.png", 256)
cat(SPLASH / "tortiepoint-open.png", "favicon.png", 64)

jpg(BOOK / "cover.jpg", "crew.jpg", 1400)
jpg(BOOK / "cover.jpg", "book-cover.jpg", 800)
jpg(RA / "art/concepts/neon-noir/scene-burrow-market-v2.png", "burrow-market.jpg", 1536)
jpg(BOOK / "opener-02-core-rules.jpg", "table.jpg", 1100)
for w in ("warren-9", "harrow", "ankhara", "tarnish", "drywell"):
    jpg(BOOK / f"world-{w}.jpg", f"world-{w}.jpg", 1200, q=78)

# Cards as printed, bleed cut off (825x1125 with 37.5 px bleed a side).
for c in ("rollback", "backdoor", "headshot", "flashpoint", "wasp-drone", "back-player"):
    src = RA / "tabletop/build/cards/tgc" / f"{c}.png"
    jpg(src, f"card-{c}.jpg", 450, q=86, crop=lambda im: (38, 38, im.width - 38, im.height - 38))

for s in ("brix", "skein", "vesper", "deacon", "quill", "cinder"):
    im = Image.open(RA / "tabletop/standees" / f"{s}.webp").convert("RGBA")
    fit(im, h=640).save(OUT / f"standee-{s}.webp", quality=86)

for f in sorted(OUT.iterdir()):
    print(f"{f.stat().st_size // 1024:5d} KB  {f.name}")
