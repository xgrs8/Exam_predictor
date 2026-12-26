"""Makes the lectures and the old exams easy to read: the text of every page, and pictures with a few pages on each sheet.

Formulas often get broken in the text of a PDF, and scanned pages have no text at all. So the pictures are what counts, and the text only helps.
"""
import glob
import json
import os
import re
import shutil
import subprocess

from PIL import Image, ImageDraw, ImageFont, ImageOps

try:
    from pillow_heif import register_heif_opener                         # photos of an iPhone; without it they are reported as not readable
    register_heif_opener()
except ImportError:
    pass

LONG = 1568                                    # the longest side of a picture that can be read without loss
PHOTOS = (".jpg", ".jpeg", ".png", ".webp", ".gif", ".bmp", ".tif", ".tiff", ".heic")
OFFICE = (".pptx", ".ppt", ".docx", ".doc", ".odp", ".odt")


def clean_name(path):
    """The name of the file without the ID that an upload gets in front of it."""
    name = os.path.splitext(os.path.basename(path))[0]
    name = re.sub(r"^[0-9a-f]{8}-", "", name)
    return re.sub(r"_+", " ", name).strip(" -") or "file"


def _font(size):
    for f in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"):
        if os.path.exists(f):
            return ImageFont.truetype(f, size)
    return ImageFont.load_default()


def sheets_of(images, name, folder):
    """Puts pages together: 6 slides or 2 tall pages on one picture. Every page keeps its number."""
    out, font = [], _font(20)
    wide = sum(im.width > im.height for _, im in images) * 2 >= len(images)
    columns, rows = (2, 3) if wide else (2, 1)
    for k in range(0, len(images), columns * rows):
        part = images[k:k + columns * rows]
        w = (LONG - 12) // columns
        small = [(no, im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)) for no, im in part]
        h = max(im.height for _, im in small) + 28
        sheet = Image.new("RGB", (LONG, h * ((len(part) + columns - 1) // columns)), "white")
        draw = ImageDraw.Draw(sheet)
        for i, (no, im) in enumerate(small):
            x, y = (i % columns) * (w + 12), (i // columns) * h
            draw.text((x + 6, y + 2), f"{name}, page {no}", fill="#b00020", font=font)
            sheet.paste(im, (x, y + 28))
            draw.rectangle((x, y + 28, x + w - 1, y + 27 + im.height), outline="#888888")
        if max(sheet.size) > LONG:
            sheet.thumbnail((LONG, LONG), Image.LANCZOS)
        path = os.path.join(folder, f"{name} {part[0][0]:03d}-{part[-1][0]:03d}.jpg")
        sheet.save(path, quality=88)
        out.append(path)
    return out


def read(course_folder, files):
    """Goes through all files. Returns one line of facts for each."""
    folder = os.path.join(course_folder, "pages")
    os.makedirs(folder, exist_ok=True)
    facts = []
    for path in files:
        name, kind = clean_name(path), os.path.splitext(path)[1].lower()
        base, k = name, 2
        while any(f["name"] == name for f in facts):
            name, k = f"{base} {k}", k + 1
        if kind in PHOTOS:
            try:
                im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
            except OSError:                                              # a broken file, or a kind of photo that Pillow can't open
                facts.append(dict(name=name, kind="unread", pages=0, look=[], problem="this photo can't be opened, ask for it as JPG or PNG"))
                continue
            size = im.size
            im.thumbnail((LONG, LONG), Image.LANCZOS)
            target = os.path.join(folder, f"{name}.jpg")
            im.save(target, quality=92)
            facts.append(dict(name=name, kind="photo", pages=1, look=[target], size=size))
            continue
        tmp = os.path.join(folder, ".tmp")
        shutil.rmtree(tmp, ignore_errors=True)
        os.makedirs(tmp)
        pdf = path
        if kind in OFFICE:
            subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", tmp, path], capture_output=True, timeout=300)
            pdf = next(iter(glob.glob(os.path.join(tmp, "*.pdf"))), None)
            if pdf is None:
                facts.append(dict(name=name, kind="unread", pages=0, look=[], problem="could not be opened"))
                continue
        elif kind != ".pdf":
            facts.append(dict(name=name, kind="text", pages=1, look=[path]))
            continue
        text = subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True, errors="replace").stdout
        with open(os.path.join(folder, f"{name}.txt"), "w", encoding="utf-8") as f:
            f.write(text)
        subprocess.run(["pdftoppm", "-r", "110", "-jpeg", pdf, os.path.join(tmp, "p")], capture_output=True)
        pictures = sorted(glob.glob(os.path.join(tmp, "p*.jpg")))
        images = [(k, Image.open(p).convert("RGB")) for k, p in enumerate(pictures, 1)]
        pages = text.split("\f")
        empty = [k for k in range(1, len(images) + 1) if len(re.sub(r"\s", "", pages[k - 1] if k <= len(pages) else "")) < 60]
        facts.append(dict(name=name, kind="pdf", pages=len(images), look=sheets_of(images, name, folder), little_text=empty))
        shutil.rmtree(tmp, ignore_errors=True)
    with open(os.path.join(folder, "list.json"), "w", encoding="utf-8") as f:
        json.dump(facts, f, ensure_ascii=False, indent=1)
    return facts


def report(facts):
    lines = []
    for f in facts:
        if f["kind"] == "pdf":
            little = f["little_text"]
            lines.append(f"{f['name']}: {f['pages']} pages" + (f", {len(little)} of them are pictures or have very little text: {little}" if little else ""))
        elif f["kind"] == "photo":
            lines.append(f"{f['name']}: photo")
        else:
            lines.append(f"{f['name']}: {f.get('problem', f['kind'])}")
        lines += [f"    look at  {p}" for p in f["look"]]
    return "\n".join(lines)
