"""Reduz fotos maiores que 1400px ou 700 KB, mantendo nome e formato."""
import pathlib, sys
from PIL import Image, ImageOps

MAX_LADO = 1400
MAX_BYTES = 700 * 1024

pasta = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "img/carros")
for p in sorted(pasta.iterdir()):
    ext = p.suffix.lower()
    if ext not in {".jpg", ".jpeg", ".png", ".webp"}:
        continue
    with Image.open(p) as im:
        grande = max(im.size) > MAX_LADO
        if not grande and p.stat().st_size <= MAX_BYTES:
            continue
        im = ImageOps.exif_transpose(im)
        im.thumbnail((MAX_LADO, MAX_LADO), Image.LANCZOS)
        if ext in {".jpg", ".jpeg"}:
            im.convert("RGB").save(p, "JPEG", quality=82, optimize=True, progressive=True)
        elif ext == ".webp":
            im.save(p, "WEBP", quality=82)
        else:
            im.save(p, "PNG", optimize=True)
    print(f"otimizada: {p.name} -> {p.stat().st_size // 1024} KB")
