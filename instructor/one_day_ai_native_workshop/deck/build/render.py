"""Screenshot every slide, check overflow, build a contact sheet and a vector PDF.

Usage: python build/render.py [--pdf]
"""
from __future__ import annotations

import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
SLIDES = sorted((ROOT / "slides").glob("*.html"))
SHOTS = ROOT / "build" / "shots"

# Flag any content element whose box leaves the canvas or runs into the 換你了 bar.
CHECK_JS = """
() => {
  const bad = [];
  const turn = document.querySelector('.turn');
  const limit = turn ? turn.getBoundingClientRect().top - 16 : 1080 - 48;
  document.querySelectorAll('main *').forEach(el => {
    const r = el.getBoundingClientRect();
    if (!r.width || !r.height) return;
    if (r.right > 1920 - 48 || r.bottom > limit) {
      bad.push(`${el.tagName.toLowerCase()}.${el.className} bottom=${Math.round(r.bottom)} right=${Math.round(r.right)} limit=${Math.round(limit)}`);
    }
  });
  return bad.slice(0, 3);
}
"""


def main() -> None:
    want_pdf = "--pdf" in sys.argv
    SHOTS.mkdir(parents=True, exist_ok=True)
    pdf_parts = []
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome")
        page = browser.new_page(viewport={"width": 1920, "height": 1080})
        for f in SLIDES:
            page.goto(f.as_uri())
            page.wait_for_load_state("networkidle")
            page.evaluate("document.fonts.ready")
            problems = page.evaluate(CHECK_JS)
            if problems:
                print(f"[OVERFLOW] {f.name}: {problems}")
            page.screenshot(path=str(SHOTS / f"{f.stem}.png"))
            if want_pdf:
                out = SHOTS / f"{f.stem}.pdf"
                page.pdf(path=str(out), width="1920px", height="1080px", print_background=True,
                         margin={"top": "0", "right": "0", "bottom": "0", "left": "0"})
                pdf_parts.append(out)
        browser.close()

    from PIL import Image
    thumbs = [Image.open(SHOTS / f"{f.stem}.png").resize((480, 270)) for f in SLIDES]
    cols = 6
    rows = (len(thumbs) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * 490 + 10, rows * 280 + 10), "#BBBBBB")
    for i, t in enumerate(thumbs):
        sheet.paste(t, (10 + (i % cols) * 490, 10 + (i // cols) * 280))
    sheet.save(ROOT / "build" / "contact-sheet.png")

    if want_pdf:
        from pypdf import PdfWriter
        w = PdfWriter()
        for part in pdf_parts:
            w.append(str(part))
        out = ROOT / "AI_Builder_一日工作坊.pdf"
        with open(out, "wb") as fh:
            w.write(fh)
        for part in pdf_parts:
            part.unlink()
        print(f"PDF -> {out}")
    print(f"{len(SLIDES)} slides rendered")


if __name__ == "__main__":
    main()
