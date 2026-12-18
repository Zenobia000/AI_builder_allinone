"""Render deck_v2 with a persistent Chromium browser (Windows and cross-platform).

Run through build/render.py on Windows; can also be invoked directly.
Requires playwright, pypdf and Pillow; use installed Chrome or Playwright Chromium.
"""
from __future__ import annotations

import argparse
import asyncio
import json
import os
from pathlib import Path
import shutil

from playwright.async_api import async_playwright
from pypdf import PdfReader, PdfWriter
from PIL import Image, ImageDraw, ImageFont

from render import ROOT, BUILD, SHOTS, PDFS, INDEX, OUT_PDF, OUT_APX, REPORT, SHEET, W, H, manifest

CHECK = """() => {
  const issues = [];
  const images = Array.from(document.images).filter(i => !i.complete || !i.naturalWidth).map(i => i.src);
  const main = document.querySelector('main');
  const foot = document.querySelector('footer');
  const limit = foot ? foot.getBoundingClientRect().top : 1080;
  for (const el of document.body.querySelectorAll('*')) {
    const r = el.getBoundingClientRect(), s = getComputedStyle(el);
    if (!r.width || !r.height || s.visibility === 'hidden' || s.display === 'none') continue;
    if (r.right > 1922 || r.left < -2 || r.bottom > 1082 || r.top < -2)
      issues.push({type: 'viewport', el: el.tagName, text: (el.innerText || '').slice(0,65), box: [r.x,r.y,r.width,r.height].map(Math.round)});
    if (main && main.contains(el) && el !== main && r.bottom > limit + 2)
      issues.push({type: 'footer overlap', el: el.tagName, text: (el.innerText || '').slice(0,65), bottom: Math.round(r.bottom), limit: Math.round(limit)});
    if (s.overflow !== 'visible' && el !== document.body && (el.scrollHeight > el.clientHeight + 4 || el.scrollWidth > el.clientWidth + 4) && !el.classList.contains('bar-track'))
      issues.push({type: 'clipped', el: el.tagName, text: (el.innerText || '').slice(0,65)});
  }
  return {issues, images, title: document.title, fonts: {notoSans: document.fonts.check('700 40px "Noto Sans TC"', '字')}};
}"""


def browser_path() -> str | None:
    names = [shutil.which('google-chrome'), shutil.which('chromium'), shutil.which('chrome')]
    if os.name == 'nt':
        for env in ('PROGRAMFILES', 'PROGRAMFILES(X86)', 'LOCALAPPDATA'):
            folder = os.environ.get(env)
            if folder:
                names += [str(Path(folder) / 'Google/Chrome/Application/chrome.exe'), str(Path(folder) / 'Microsoft/Edge/Application/msedge.exe')]
    return next((x for x in names if x and Path(x).exists()), None)


def sheet_for(files, target):
    cols, tile_w, gap, label_h = 6, 320, 14, 28
    tile_h = tile_w * H // W
    nrows = (len(files) + cols - 1) // cols
    contact = Image.new('RGB', (gap + cols * (tile_w + gap), gap + nrows * (tile_h + label_h + gap)), '#11171b')
    draw = ImageDraw.Draw(contact)
    try:
        font = ImageFont.truetype('C:/Windows/Fonts/msjh.ttc', 18)
    except OSError:
        font = ImageFont.load_default()
    for i, path in enumerate(files):
        x = gap + i % cols * (tile_w + gap)
        y = gap + i // cols * (tile_h + label_h + gap)
        if path.exists():
            with Image.open(path) as im:
                contact.paste(im.convert('RGB').resize((tile_w, tile_h), Image.Resampling.LANCZOS), (x, y + label_h))
            draw.text((x, y), f'{i + 1:02d} {path.stem[:25]}', fill='#d2e6e3', font=font)
    contact.save(target)


async def render(args):
    entries = manifest()
    selected = [p for p, _ in entries if not args.only or any(p.name.startswith(s) for s in args.only)]
    if not selected:
        raise ValueError('No slides matched')
    for folder in (BUILD, SHOTS, PDFS):
        folder.mkdir(parents=True, exist_ok=True)
    want_pdf = not args.no_pdf and (not args.only or args.update_pdf)
    sem = asyncio.Semaphore(args.j)
    async with async_playwright() as pw:
        path = browser_path()
        options = {'executable_path': path} if path else {}
        browser = await pw.chromium.launch(headless=True, args=['--allow-file-access-from-files'], **options)
        context = await browser.new_context(viewport={'width': W, 'height': H}, device_scale_factor=1)
        async def one(src):
            async with sem:
                page = await context.new_page()
                try:
                    await page.goto(src.as_uri(), wait_until='load')
                    await page.evaluate('document.fonts.ready')
                    await page.emulate_media(media='print')
                    result = await page.evaluate(CHECK)
                    await page.screenshot(path=str(SHOTS / (src.stem + '.png')), animations='disabled')
                    if want_pdf:
                        await page.pdf(path=str(PDFS / (src.stem + '.pdf')), width=f'{W}px', height=f'{H}px', print_background=True, prefer_css_page_size=True, margin={'top':'0','bottom':'0','left':'0','right':'0'})
                    print(src.name, 'OK' if not (result['issues'] or result['images']) else json.dumps(result,ensure_ascii=False), flush=True)
                    return src.stem, result
                finally:
                    await page.close()
        output = dict(await asyncio.gather(*(one(src) for src in selected)))
        await browser.close()
    report = json.loads(REPORT.read_text(encoding='utf-8')) if args.only and REPORT.exists() else {}
    report.update(output)
    REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
    sheet_for([SHOTS / (p.stem + '.png') for p, _ in entries], SHEET)
    if want_pdf:
        for appendix, out in [(False, OUT_PDF), (True, OUT_APX)]:
            writer = PdfWriter()
            for src, is_appendix in entries:
                if is_appendix != appendix:
                    continue
                reader = PdfReader(PDFS / (src.stem + '.pdf'))
                if len(reader.pages) != 1:
                    raise RuntimeError(f'{src.name} produced {len(reader.pages)} PDF pages')
                writer.append(reader)
            with out.open('wb') as f:
                writer.write(f)
            print(f'{out.name}: {len(writer.pages)} pages')
    print('Slides with layout/image issues:',sum(bool(v['issues'] or v['images']) for v in output.values()))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--only', nargs='*')
    parser.add_argument('--no-pdf', action='store_true')
    parser.add_argument('--update-pdf', action='store_true', help='Replace PDF pages for selected slides and reassemble both decks')
    parser.add_argument('--offline-fonts', action='store_true')
    parser.add_argument('-j', type=int, default=4)
    args = parser.parse_args()
    asyncio.run(render(args))


if __name__ == '__main__':
    main()
