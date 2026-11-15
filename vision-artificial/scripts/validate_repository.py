#!/usr/bin/env python3
"""Read-only checks for notebooks, local Markdown links and tracked images."""
import json
import re
import subprocess
from pathlib import Path
from urllib.parse import unquote, urlsplit

import nbformat

ROOT = Path(__file__).resolve().parents[1]
tracked = subprocess.check_output(
    ["git", "ls-files", "-z"], cwd=ROOT
).decode("utf-8").split("\0")
files = [ROOT / name for name in tracked if name]
errors = []
notebook_count = 0
image_count = 0
link_count = 0

for path in files:
    if path.suffix.lower() != ".ipynb":
        continue
    notebook_count += 1
    relative = path.relative_to(ROOT)
    try:
        # Validate raw JSON; do not normalize or rewrite notebook metadata.
        notebook = json.loads(path.read_text(encoding="utf-8"))
        nbformat.validate(notebook)
        cells = notebook.get("cells", [])
        if not cells:
            errors.append(f"{relative}: notebook sin celdas")
        for index, cell in enumerate(cells, 1):
            for output in cell.get("outputs", []):
                if output.get("output_type") == "error":
                    errors.append(
                        f"{relative}, celda {index}: error guardado "
                        f"{output.get('ename', '')}: {output.get('evalue', '')}"
                    )
        if any(cell.get("cell_type") == "code" and
               cell.get("source") and cell.get("execution_count") is None
               for cell in cells):
            print(f"AVISO: {relative} tiene celdas sin ejecutar; no bloquea el workflow.")
        print(f"Notebook revisado: {relative}")
    except Exception as exc:
        errors.append(f"{relative}: {exc}")

# Check image signatures only: this is not a full integrity or decoding test.
image_signatures = {
    ".png": (b"\x89PNG\r\n\x1a\n",),
    ".jpg": (b"\xff\xd8\xff",),
    ".jpeg": (b"\xff\xd8\xff",),
    ".tif": (b"II*\x00", b"MM\x00*"),
    ".tiff": (b"II*\x00", b"MM\x00*"),
}
for path in files:
    suffix = path.suffix.lower()
    if suffix not in image_signatures:
        continue
    image_count += 1
    try:
        with path.open("rb") as image:
            header = image.read(8)
        if not any(header.startswith(signature) for signature in image_signatures[suffix]):
            raise ValueError("cabecera incompatible con la extensión")
        print(f"Cabecera de imagen revisada: {path.relative_to(ROOT)}")
    except Exception as exc:
        errors.append(f"{path.relative_to(ROOT)}: imagen no válida: {exc}")

# Check inline links and reference definitions, not links inside code blocks.
inline = re.compile(r'!?\[[^\]\n]*\]\(\s*(?:<([^>]+)>|([^\s)]+))(?:\s+[\"\'][^\n]*?[\"\'])?\s*\)')
reference = re.compile(r'^\s*\[[^\]]+\]:\s*(?:<([^>]+)>|(\S+))', re.MULTILINE)
for path in files:
    if path.suffix.lower() != ".md":
        continue
    text = path.read_text(encoding="utf-8")
    text = re.sub(r'(?ms)^\s*(`{3,}|~{3,}).*?^\s*\1\s*$', '', text)
    for match in list(inline.finditer(text)) + list(reference.finditer(text)):
        destination = match.group(1) or match.group(2)
        try:
            parsed = urlsplit(destination)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            decoded = unquote(parsed.path)
            target = ROOT / decoded.lstrip('/') if decoded.startswith('/') else path.parent / decoded
            resolved = target.resolve()
            resolved.relative_to(ROOT)
            link_count += 1
            if not resolved.exists():
                errors.append(f"{path.relative_to(ROOT)}: enlace local roto: {destination}")
        except Exception as exc:
            errors.append(f"{path.relative_to(ROOT)}: enlace inválido {destination}: {exc}")

if not notebook_count:
    print("AVISO: no hay notebooks versionados.")
print(f"Revisados {notebook_count} notebooks, {image_count} imágenes y {link_count} enlaces locales.")
if errors:
    for error in errors:
        print(f"ERROR: {error}")
    raise SystemExit(1)
print("Validación completada sin errores. No se han ejecutado ni modificado notebooks ni imágenes.")
