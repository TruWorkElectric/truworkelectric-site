#!/usr/bin/env python3
"""Turn photos dropped in images/gallery/uploads/ into web-ready gallery images.

For each new photo (JPG, PNG, WebP, HEIC/HEIF from iPhones, TIFF):
  1. fixes the rotation stored in the camera's EXIF data,
  2. converts the colors to sRGB,
  3. saves two WebP files in images/gallery/photos/: <name>-1600.webp and <name>-600.webp
     (longest side 1600 px and 600 px),
  4. writes them with NO metadata at all, so GPS location, camera serial and
     date/time are stripped,
  5. adds an entry to images/gallery/gallery.json (newest first), using the file name
     as an editable caption,
  6. deletes the original upload so it is not served by the website.

Run by .github/workflows/gallery.yml. To run by hand from the site folder:
    pip install pillow pillow-heif
    python .github/scripts/process_gallery.py
"""
import io
import json
import pathlib
import re
import sys

from PIL import Image, ImageCms, ImageOps

try:
    from pillow_heif import register_heif_opener
    register_heif_opener()
    HEIF = True
except ImportError:  # HEIC files will be skipped with a message
    HEIF = False

ROOT = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parents[2]
GALLERY = ROOT / "images" / "gallery"
UPLOADS = GALLERY / "uploads"
PHOTOS = GALLERY / "photos"
MANIFEST = GALLERY / "gallery.json"
WEB_PREFIX = "images/gallery/photos/"

IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".webp", ".heic", ".heif", ".tif", ".tiff"}
SIZES = (1600, 600)
QUALITY = {1600: 80, 600: 76}
# Names a phone or camera makes up (IMG_1234, PXL_2026..., DSC01234, 20261129_101500)
CAMERA_NAME = re.compile(r"^(img|image|dsc|dscn|dcim|pxl|mvimg|photo|pic|screenshot)?[\s_\-]*[a-z]?[\d_\-\s]+$", re.I)


def slugify(stem):
    s = re.sub(r"[^a-z0-9]+", "-", stem.lower()).strip("-")
    return (s or "photo")[:60]


def caption_from(stem):
    if CAMERA_NAME.match(stem):
        return ""
    text = re.sub(r"[_\-]+", " ", stem)
    text = re.sub(r"\s+", " ", text).strip()
    return text[:1].upper() + text[1:]


def unique_slug(base, taken):
    slug, n = base, 2
    while slug in taken or (PHOTOS / f"{slug}-600.webp").exists():
        slug = f"{base}-{n}"
        n += 1
    return slug


def to_clean_rgb(im):
    """Upright, sRGB, RGB pixels only, with no metadata carried over."""
    im = ImageOps.exif_transpose(im)
    icc = im.info.get("icc_profile")
    if im.mode in ("RGBA", "LA") or (im.mode == "P" and "transparency" in im.info):
        im = im.convert("RGBA")
        bg = Image.new("RGBA", im.size, (255, 255, 255, 255))
        im = Image.alpha_composite(bg, im)
    im = im.convert("RGB")
    if icc:
        try:
            src = ImageCms.ImageCmsProfile(io.BytesIO(icc))
            dst = ImageCms.createProfile("sRGB")
            im = ImageCms.profileToProfile(im, src, dst, outputMode="RGB")
        except Exception:
            pass  # keep the pixels as they are
    clean = Image.new("RGB", im.size)
    clean.paste(im)
    return clean  # a fresh image: no EXIF, GPS, XMP or ICC data


def process(path, taken):
    with Image.open(path) as im:
        im.load()
        clean = to_clean_rgb(im)
    slug = unique_slug(slugify(path.stem), taken)
    taken.add(slug)
    out = {}
    for size in SIZES:
        img = clean.copy()
        img.thumbnail((size, size), Image.LANCZOS)  # longest side = size (never upscales)
        dest = PHOTOS / f"{slug}-{size}.webp"
        img.save(dest, "WEBP", quality=QUALITY[size], method=6)
        out[size] = (dest, img.size)
    caption = caption_from(path.stem)
    big, small = out[1600], out[600]
    return {
        "id": slug,
        "src": WEB_PREFIX + big[0].name,
        "width": big[1][0],
        "height": big[1][1],
        "thumb": WEB_PREFIX + small[0].name,
        "thumb_width": small[1][0],
        "thumb_height": small[1][1],
        "caption": caption,
        "alt": caption or "Electrical project photo by TruWork Electric",
    }


def main():
    PHOTOS.mkdir(parents=True, exist_ok=True)
    UPLOADS.mkdir(parents=True, exist_ok=True)
    data = {"photos": []}
    if MANIFEST.exists():
        try:
            data = json.loads(MANIFEST.read_text(encoding="utf-8")) or {"photos": []}
        except json.JSONDecodeError:
            print("gallery.json could not be read; check it for a typo. Stopping without changes.")
            return 1
    photos = data.setdefault("photos", [])
    taken = {p.get("id", "") for p in photos}

    files = sorted(p for p in UPLOADS.rglob("*") if p.is_file() and p.suffix.lower() in IMAGE_EXTS)
    if not files:
        print("No new photos in images/gallery/uploads/.")
        return 0

    added, failed = [], []
    for f in files:
        if f.suffix.lower() in (".heic", ".heif") and not HEIF:
            failed.append((f, "HEIC support (pillow-heif) is not installed"))
            continue
        try:
            entry = process(f, taken)
        except Exception as err:  # unreadable or unsupported file: leave it for a person to look at
            failed.append((f, str(err)))
            continue
        added.append(entry)
        f.unlink()
        print(f"Added {f.name} -> {entry['src']} ({entry['width']}x{entry['height']})")

    if added:
        data["photos"] = list(reversed(added)) + photos  # newest first
        MANIFEST.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for f, why in failed:
        print(f"Skipped {f.name}: {why}")
    print(f"Done: {len(added)} added, {len(failed)} skipped.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
