#!/usr/bin/env python3
"""
build_sow.py — render an SOW HTML file into the branded PDF.

Two modes:
  pageless (default)  One single continuous page, sized exactly to the content.
                      No page breaks ever occur, so nothing can break across
                      pages. This is the delivery format: clients scroll it
                      like a web page in any PDF viewer (desktop, mobile,
                      Upwork preview).
  a4 / letter         Printable pages (A4, or US Letter for US clients), with print
                      margins. For clients who print: a pageless PDF prints as
                      nothing usable (Dec 2026, a US client could not print one).
                      Relies on .keep classes in the template to avoid ugly breaks.

Usage:
  python3 build_sow.py path/to/sow.html --out /mnt/user-data/outputs/SOW_Client_2026-07-03.pdf
  python3 build_sow.py path/to/sow.html --mode letter --out ...

Fonts are injected automatically from <skill>/assets/fonts — the HTML file
never needs @font-face rules and can live anywhere on disk.
"""
import argparse
import sys
from pathlib import Path

from weasyprint import CSS, HTML

SKILL_ROOT = Path(__file__).resolve().parent.parent
FONT_DIR = SKILL_ROOT / "assets" / "fonts"
PAGE_W_MM = 210.0
PX_TO_MM = 25.4 / 96.0
PROBE_H_MM = 12000.0  # tall probe page used to measure content height


def font_css() -> CSS:
    def u(name: str) -> str:
        p = FONT_DIR / name
        if not p.exists():
            sys.exit(f"Missing font file: {p}")
        return p.as_uri()

    return CSS(string=f"""
      @font-face {{ font-family:'Inter'; src:url('{u("inter-latin-400-normal.woff2")}'); font-weight:400; font-style:normal; }}
      @font-face {{ font-family:'Inter'; src:url('{u("inter-latin-400-italic.woff2")}'); font-weight:400; font-style:italic; }}
      @font-face {{ font-family:'Inter'; src:url('{u("inter-latin-600-normal.woff2")}'); font-weight:600; font-style:normal; }}
      @font-face {{ font-family:'Inter'; src:url('{u("inter-latin-700-normal.woff2")}'); font-weight:700; font-style:normal; }}
      @font-face {{ font-family:'Space Grotesk'; src:url('{u("space-grotesk-latin-500-normal.woff2")}'); font-weight:500; font-style:normal; }}
      @font-face {{ font-family:'Space Grotesk'; src:url('{u("space-grotesk-latin-700-normal.woff2")}'); font-weight:700; font-style:normal; }}
    """)


def measure_content_height_px(html_path: Path, base_url: str, fonts: CSS) -> float:
    """First pass: lay the document out on an absurdly tall page and find the
    lowest rendered box. That is the true content height."""
    probe = CSS(string=f"@page {{ size:{PAGE_W_MM}mm {PROBE_H_MM}mm; margin:0; }}")
    doc = HTML(filename=str(html_path), base_url=base_url).render(stylesheets=[fonts, probe])
    page = doc.pages[0]
    max_bottom = 0.0
    for box in page._page_box.descendants():
        # html/body (and page margin boxes) stretch to the probe page height —
        # only real content boxes count.
        if getattr(box, "element_tag", None) in (None, "html", "body"):
            continue
        # Absolutely-positioned decoration (e.g. the footer ring) is clipped by
        # its parent's overflow:hidden and must not stretch the page.
        try:
            if box.style["position"] in ("absolute", "fixed"):
                continue
        except Exception:
            pass
        try:
            bottom = box.position_y + box.margin_height()
        except Exception:
            continue
        if bottom > max_bottom:
            max_bottom = bottom
    if max_bottom <= 0:
        sys.exit("Could not measure content height — is the HTML empty?")
    return max_bottom


def build(html_path: Path, out_path: Path, mode: str) -> None:
    base_url = str(html_path.resolve().parent)
    fonts = font_css()

    if mode in ("a4", "letter"):
        # Printable: top/bottom margins on every page after the cover so text never
        # runs into the printer's unprintable edge; the cover still bleeds to the top.
        size = "A4" if mode == "a4" else "Letter"
        # .pb on a section = "start a new printed page here" (ignored in pageless mode).
        page_css = CSS(string=f"@page {{ size: {size}; margin: 14mm 0 14mm 0; }}"
                              "@page :first { margin-top: 0; }"
                              ".pb { break-before: page; margin-top: 0 !important; }")
        doc = HTML(filename=str(html_path), base_url=base_url).render(
            stylesheets=[fonts, page_css])
        doc.write_pdf(str(out_path))
        print(f"OK -> {out_path}  ({len(doc.pages)} {size} pages)")
        return

    # pageless: measure, then render onto one exact-height page
    h_px = measure_content_height_px(html_path, base_url, fonts)
    h_mm = h_px * PX_TO_MM + 1.5  # small safety pad
    for _ in range(5):
        page_css = CSS(string=f"@page {{ size:{PAGE_W_MM}mm {h_mm:.2f}mm; margin:0; }}")
        doc = HTML(filename=str(html_path), base_url=base_url).render(
            stylesheets=[fonts, page_css])
        if len(doc.pages) == 1:
            doc.write_pdf(str(out_path))
            print(f"OK -> {out_path}  (1 continuous page, {PAGE_W_MM:.0f}mm x {h_mm:.0f}mm)")
            return
        h_mm += 8  # content reflowed slightly taller; grow and retry
    sys.exit("Could not fit content on a single page after retries.")


def main() -> None:
    ap = argparse.ArgumentParser(description="Build a branded SOW PDF")
    ap.add_argument("html", type=Path, help="Path to the filled-in SOW html file")
    ap.add_argument("--out", type=Path, required=True, help="Output PDF path")
    ap.add_argument("--mode", choices=["pageless", "a4", "letter"], default="pageless")
    args = ap.parse_args()
    if not args.html.exists():
        sys.exit(f"No such file: {args.html}")
    args.out.parent.mkdir(parents=True, exist_ok=True)
    build(args.html, args.out, args.mode)


if __name__ == "__main__":
    main()
