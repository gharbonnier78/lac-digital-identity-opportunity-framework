#!/usr/bin/env python3
"""Re-export SVG figure sources to PDF and PNG.

The committed exports are authoritative for v0.1.0. This utility is provided for
editors who modify the SVG sources and want consistent derived formats.
"""
from pathlib import Path
import cairosvg

ROOT = Path(__file__).resolve().parents[1]
SVG_DIR = ROOT / "figures" / "svg"
PDF_DIR = ROOT / "figures" / "pdf"
PNG_DIR = ROOT / "figures" / "png"
PDF_DIR.mkdir(parents=True, exist_ok=True)
PNG_DIR.mkdir(parents=True, exist_ok=True)

for svg in sorted(SVG_DIR.glob("*.svg")):
    pdf = PDF_DIR / f"{svg.stem}.pdf"
    png = PNG_DIR / f"{svg.stem}.png"
    cairosvg.svg2pdf(url=str(svg), write_to=str(pdf))
    cairosvg.svg2png(url=str(svg), write_to=str(png), output_width=1800)
    print(f"exported {svg.name}")
