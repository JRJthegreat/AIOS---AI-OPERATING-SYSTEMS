#!/usr/bin/env python3
"""
qa_preview.py — rasterize a built SOW PDF and slice it into readable preview
images for visual QA before delivery. Always run this and LOOK at every slice
before sending the PDF.

Rasterizes with pdftoppm (poppler) if it is installed, otherwise PyMuPDF
(pip install pymupdf).

Usage:
  python3 qa_preview.py /path/to/sow.pdf [/output/dir]
"""
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image

DPI = 96


def rasterize(pdf: Path, outdir: Path) -> None:
    """Write one PNG per PDF page as outdir/full-<n>.png."""
    if shutil.which("pdftoppm"):
        subprocess.run(
            ["pdftoppm", "-png", "-r", str(DPI), str(pdf), str(outdir / "full")],
            check=True,
        )
        return
    try:
        import fitz  # PyMuPDF
    except ImportError:
        sys.exit("No rasterizer found: install poppler (pdftoppm) or `pip install pymupdf`.")
    doc = fitz.open(str(pdf))
    for i, page in enumerate(doc, start=1):
        page.get_pixmap(dpi=DPI).save(str(outdir / f"full-{i}.png"))


def main() -> None:
    if len(sys.argv) < 2:
        sys.exit("usage: qa_preview.py <pdf> [outdir]")
    pdf = Path(sys.argv[1])
    outdir = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("/home/claude/qa")
    outdir.mkdir(parents=True, exist_ok=True)
    for old in outdir.glob("*.png"):
        old.unlink()

    rasterize(pdf, outdir)

    n = 0
    for page_png in sorted(outdir.glob("full*.png")):
        im = Image.open(page_png)
        w, h = im.size
        slice_h = int(w * 1.30)  # readable aspect per slice
        y = 0
        while y < h:
            n += 1
            im.crop((0, y, w, min(y + slice_h, h))).save(
                outdir / f"slice_{n:02d}.png")
            y += slice_h
        page_png.unlink()
    print(f"{n} slice(s) written to {outdir}")


if __name__ == "__main__":
    main()
