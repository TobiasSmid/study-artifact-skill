#!/usr/bin/env python3
"""Prepare lecture material for a study page.

Usage:
  python3 render_slides.py SOURCE.pdf|SOURCE.pptx OUTDIR [--skip 1,6,7] [--dpi 150]

Produces in OUTDIR:
  text.txt            layout-preserving text of every page (pdftotext -layout)
  pages/pNN.png       page renders for YOU to look at (diagrams, symbols lost in text)
  slides/pNN.webp     web images for the page's slide drawers (skipped pages left out)
  sheet-K.png         contact sheets, 14 pages each, to review every slide quickly

Text extraction silently drops symbols such as the blank square, arrows and
subscripts, and never contains diagrams. Always look at the page renders
before trusting the text.
"""
import argparse, glob, os, shutil, subprocess, sys

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src"); ap.add_argument("out")
    ap.add_argument("--skip", default="", help="comma-separated PDF page numbers to leave out of slides/ (title photo, photos of people)")
    ap.add_argument("--dpi", type=int, default=150)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    src = a.src
    if src.lower().endswith((".pptx", ".ppt", ".odp", ".key")):
        if not shutil.which("soffice"):
            sys.exit("Need LibreOffice (soffice) to convert slides to PDF")
        subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", a.out, src], check=True)
        src = os.path.join(a.out, os.path.splitext(os.path.basename(src))[0] + ".pdf")
    subprocess.run(["pdftotext", "-layout", src, os.path.join(a.out, "text.txt")], check=True)
    pages = os.path.join(a.out, "pages"); os.makedirs(pages, exist_ok=True)
    subprocess.run(["pdftoppm", "-r", str(a.dpi), "-png", src, os.path.join(pages, "p")], check=True)
    from PIL import Image
    skip = {int(x) for x in a.skip.split(",") if x.strip()}
    slides = os.path.join(a.out, "slides"); os.makedirs(slides, exist_ok=True)
    files = sorted(glob.glob(os.path.join(pages, "p-*.png")))
    total = 0
    for f in files:
        n = int(os.path.basename(f).split("-")[-1].split(".")[0])
        os.rename(f, os.path.join(pages, f"p{n:02d}.png"))
        if n in skip: continue
        out = os.path.join(slides, f"p{n:02d}.webp")
        Image.open(os.path.join(pages, f"p{n:02d}.png")).convert("RGB").save(out, "WEBP", quality=80, method=6)
        total += os.path.getsize(out)
    pngs = sorted(glob.glob(os.path.join(pages, "p*.png")))
    W, H = 315, 177
    for k in range(0, len(pngs), 14):
        part = pngs[k:k + 14]; sheet = Image.new("RGB", (W * 4, H * 4), "white")
        for i, f in enumerate(part):
            sheet.paste(Image.open(f).convert("RGB").resize((W, H)), ((i % 4) * W, (i // 4) * H))
        sheet.save(os.path.join(a.out, f"sheet-{k // 14}.png"))
    print(f"{len(pngs)} pages; {len(pngs) - len(skip & set(range(1, len(pngs) + 1)))} web slides, {total // 1024} KB; text in text.txt")

if __name__ == "__main__":
    main()
