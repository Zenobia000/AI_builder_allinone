#!/usr/bin/env python3
"""deck_v2 輸出工具：逐頁截圖、拼 contact sheet、輸出單一 PDF、做版面自動檢查。

用法（在任何目錄執行皆可）：
    python3 build/render.py            # 全部：檢查＋截圖＋contact sheet＋PDF
    python3 build/render.py --only 03 17   # 只重出指定頁（截圖＋檢查），不重拼 PDF
    python3 build/render.py --no-pdf   # 不出 PDF
    python3 build/render.py --offline-fonts   # 不連 Google Fonts，改用本機 Noto CJK（Chrome 抓字型卡住時用）

頁序以 index.html 的 DECK_MANIFEST 為準：正文頁出 OUT_PDF，標 appendix: true 的頁出 OUT_APX。
不在 MANIFEST 裡的 slides/*.html 不輸出。

相依：google-chrome（headless）、Pillow、pdfunite（poppler-utils）。不需要 playwright／pypdf。

做法：
- 每頁複製一份到 build/tmp/，插入 <base href> 指回 slides/（相對路徑照常）、
  @page 1920×1080 無邊界、以及一段檢查腳本（等字型載入後回報溢出元素、字型、SVG）。
- chrome --dump-dom 取回檢查結果；chrome --screenshot 截圖；chrome --print-to-pdf 出向量 PDF；
  pdfunite 合併成一個檔。
"""
import argparse
import concurrent.futures as cf
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent      # deck_v2/
SLIDES = ROOT / "slides"
BUILD = ROOT / "build"
TMP = BUILD / "tmp"
SHOTS = BUILD / "shots"
PDFS = BUILD / "pdf"
OUT_PDF = ROOT / "AI時代下成為1%的超級強者.pdf"
OUT_APX = ROOT / "AI時代下成為1%的超級強者_附錄.pdf"
INDEX = ROOT / "index.html"
SHEET = BUILD / "contact-sheet.png"
REPORT = BUILD / "check.json"
W, H = 1920, 1080
# Chrome 132 的 new headless：--window-size 的高度含 87px 視窗外框，實際 viewport 只有 993。
# 這裡把視窗加高，讓 viewport 正好 1920×1080；截圖再裁成 1920×1080。
CHROME_UI_H = 87
CHROME = shutil.which("google-chrome") or shutil.which("chromium") or "google-chrome"

CHECK_JS = r"""
<script>
(function(){
  function run(){
    var W=1920,H=1080,out={overflow:[],clipped:[],fonts:{},svg:[],imgs:[]};
    var all=document.body.querySelectorAll('*');
    for (var i=0;i<all.length;i++){
      var el=all[i]; var cs=getComputedStyle(el);
      if (cs.display==='none'||cs.visibility==='hidden') continue;
      if (el.closest('svg') && el.tagName.toLowerCase()!=='svg') continue;
      var r=el.getBoundingClientRect(); if (r.width===0||r.height===0) continue;
      var name=el.tagName.toLowerCase()+(el.className&&typeof el.className==='string'?'.'+el.className.trim().split(/\s+/).join('.'):'');
      var txt=(el.innerText||'').trim().slice(0,40);
      if (r.right>W+2||r.bottom>H+2||r.left<-2||r.top<-2)
        out.overflow.push({el:name,txt:txt,box:[Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom)]});
      if ((cs.overflow==='hidden'||cs.overflowY==='hidden'||cs.overflowX==='hidden'||cs.textOverflow==='ellipsis') && el!==document.body &&
          (el.scrollHeight>el.clientHeight+3||el.scrollWidth>el.clientWidth+3))
        out.clipped.push({el:name,txt:txt,sh:el.scrollHeight,ch:el.clientHeight,sw:el.scrollWidth,cw:el.clientWidth});
    }
    // 與頁腳（.src-foot）或「換你了」色帶（.turn）重疊的文字元素
    out.overlap=[];
    var zones=[].slice.call(document.querySelectorAll('.src-foot,.turn'));
    function hasText(e){ for (var c=e.firstChild;c;c=c.nextSibling) if (c.nodeType===3&&c.textContent.trim()) return true; return false; }
    for (var j=0;j<all.length;j++){
      var e=all[j]; if (!hasText(e)) continue;
      if (zones.some(function(z){return z.contains(e);})) continue;
      var a=e.getBoundingClientRect(); if (!a.width) continue;
      zones.forEach(function(z){ var b=z.getBoundingClientRect();
        var ix=Math.min(a.right,b.right)-Math.max(a.left,b.left), iy=Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top);
        if (ix>2&&iy>2) out.overlap.push({el:e.tagName.toLowerCase(),zone:z.className,txt:(e.textContent||'').trim().slice(0,30),iy:Math.round(iy)}); });
    }
    ['Noto Sans TC','Noto Serif TC','JetBrains Mono'].forEach(function(f){
      out.fonts[f]=document.fonts.check('700 40px "'+f+'"','字');
    });
    document.querySelectorAll('svg').forEach(function(s){
      var r=s.getBoundingClientRect(); if (r.width<4||r.height<4) out.svg.push('empty svg '+(s.getAttribute('aria-label')||''));
    });
    document.querySelectorAll('img').forEach(function(im){ if(!im.complete||im.naturalWidth===0) out.imgs.push(im.getAttribute('src')); });
    var pre=document.createElement('pre'); pre.id='__report'; pre.style.display='none';
    pre.textContent=JSON.stringify(out); document.body.appendChild(pre);
  }
  (document.fonts?document.fonts.ready:Promise.resolve()).then(function(){ setTimeout(run,300); });
})();
</script>
"""


MANIFEST_RE = re.compile(r'\{\s*file:\s*"slides/([^"]+)"[^}]*?\}')


def manifest():
    """回傳 [(Path, is_appendix)]，依 index.html DECK_MANIFEST 的順序。"""
    out = []
    for m in MANIFEST_RE.finditer(INDEX.read_text(encoding="utf-8")):
        out.append((SLIDES / m.group(1), "appendix: true" in m.group(0)))
    missing = [str(p) for p, _ in out if not p.exists()]
    if missing:
        sys.exit(f"manifest lists missing slides: {missing}")
    return out


def slide_files():
    return [p for p, _ in manifest()]


OFFLINE_FONTS = False
FONT_LINK_RE = re.compile(r'<link[^>]+fonts\.(?:googleapis|gstatic)\.com[^>]*>\s*')


def prepare(src: pathlib.Path, with_check: bool) -> pathlib.Path:
    html = src.read_text(encoding="utf-8")
    inject = (f'<base href="{SLIDES.as_uri()}/">'
              f'<style>@page{{size:{W}px {H}px;margin:0}}html,body{{-webkit-print-color-adjust:exact;print-color-adjust:exact}}</style>')
    html = html.replace("<head>", "<head>" + inject, 1)
    if OFFLINE_FONTS:
        html = FONT_LINK_RE.sub("", html)
    if with_check:
        i = html.rfind("</body>")
        html = html[:i] + CHECK_JS + html[i:] if i >= 0 else html + CHECK_JS
    dst = TMP / (src.stem + (".check" if with_check else "") + ".html")
    dst.write_text(html, encoding="utf-8")
    return dst


def chrome(args, timeout=90):
    base = [CHROME, "--headless=new", "--disable-gpu", "--no-sandbox", "--hide-scrollbars",
            "--force-device-scale-factor=1", f"--window-size={W},{H + CHROME_UI_H}",
            "--run-all-compositor-stages-before-draw", "--virtual-time-budget=8000",
            "--allow-file-access-from-files", "--no-pdf-header-footer", "--log-level=3"]
    return subprocess.run(base + args, capture_output=True, text=True, timeout=timeout)


def do_slide(src: pathlib.Path, want_pdf: bool):
    stem = src.stem
    chk = prepare(src, True)
    r = chrome(["--dump-dom", chk.as_uri()])
    m = re.search(r'<pre id="__report"[^>]*>(.*?)</pre>', r.stdout, re.S)
    if m:
        import html as _h
        report = json.loads(_h.unescape(m.group(1)))
    else:
        report = {"error": "no report (script did not finish)"}
    plain = prepare(src, False)
    shot = SHOTS / f"{stem}.png"
    chrome([f"--screenshot={shot}", plain.as_uri()])
    from PIL import Image
    with Image.open(shot) as im:
        im.load()
        if im.size != (W, H):
            im.crop((0, 0, W, H)).save(shot)
    if want_pdf:
        chrome([f"--print-to-pdf={PDFS / (stem + '.pdf')}", plain.as_uri()])
    return stem, report


def contact_sheet(shots):
    from PIL import Image, ImageDraw, ImageFont
    cols, tw = 6, 480
    th = tw * H // W
    pad, lab = 16, 34
    rows = (len(shots) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * (tw + pad) + pad, rows * (th + lab + pad) + pad), (232, 228, 218))
    d = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 22)
    except OSError:
        font = ImageFont.load_default()
    for i, p in enumerate(shots):
        x = pad + (i % cols) * (tw + pad)
        y = pad + (i // cols) * (th + lab + pad)
        im = Image.open(p).convert("RGB").resize((tw, th), Image.LANCZOS)
        sheet.paste(im, (x, y + lab))
        d.text((x, y + 4), p.stem, fill=(20, 20, 20), font=font)
    sheet.save(SHEET)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", nargs="*", help="頁碼前綴，例如 03 17")
    ap.add_argument("--no-pdf", action="store_true")
    ap.add_argument("-j", type=int, default=6)
    ap.add_argument("--offline-fonts", action="store_true", help="移除 Google Fonts 連結，用本機字型")
    a = ap.parse_args()
    global OFFLINE_FONTS
    OFFLINE_FONTS = a.offline_fonts

    for d in (TMP, SHOTS, PDFS):
        d.mkdir(parents=True, exist_ok=True)
    files = slide_files()
    if a.only:
        files = [f for f in files if f.name[:2] in a.only]
    want_pdf = not a.no_pdf and not a.only

    old = json.loads(REPORT.read_text()) if REPORT.exists() and a.only else {}
    with cf.ThreadPoolExecutor(a.j) as ex:
        results = dict(ex.map(lambda f: do_slide(f, want_pdf), files))
    old.update(results)
    REPORT.write_text(json.dumps(old, ensure_ascii=False, indent=1), encoding="utf-8")

    bad = 0
    for stem, rep in sorted(results.items()):
        issues = []
        if "error" in rep:
            issues.append(rep["error"])
        else:
            if rep["overflow"]: issues.append(f"overflow×{len(rep['overflow'])}: " + "; ".join(f"{o['el']}「{o['txt']}」{o['box']}" for o in rep["overflow"][:3]))
            if rep.get("overlap"): issues.append(f"overlap×{len(rep['overlap'])}: " + "; ".join(f"{o['el']}「{o['txt']}」↔{o['zone']} {o['iy']}px" for o in rep["overlap"][:3]))
            if rep["clipped"]: issues.append(f"clipped×{len(rep['clipped'])}: " + "; ".join(f"{o['el']}「{o['txt']}」h{o['sh']}/{o['ch']} w{o['sw']}/{o['cw']}" for o in rep["clipped"][:3]))
            nf = [k for k, v in rep["fonts"].items() if not v and k == "Noto Sans TC"]
            if nf and not OFFLINE_FONTS: issues.append("font not loaded: " + ",".join(nf))
            if rep["svg"]: issues.append("svg: " + ",".join(rep["svg"]))
            if rep["imgs"]: issues.append("img broken: " + ",".join(map(str, rep["imgs"])))
        if issues:
            bad += 1
            print(f"[!] {stem}\n    " + "\n    ".join(issues))
    print(f"checked {len(results)} slides, {bad} with issues")

    shots = [SHOTS / f"{f.stem}.png" for f in slide_files() if (SHOTS / f"{f.stem}.png").exists()]
    contact_sheet(shots)
    print("contact sheet:", SHEET)

    if want_pdf:
        for apx, out in ((False, OUT_PDF), (True, OUT_APX)):
            parts = [str(PDFS / f"{p.stem}.pdf") for p, is_apx in manifest() if is_apx == apx]
            if not parts:
                continue
            missing = [q for q in parts if not pathlib.Path(q).exists()]
            if missing:
                sys.exit(f"missing pdf parts: {missing}")
            subprocess.run(["pdfunite", *parts, str(out)], check=True)
            print(f"pdf ({len(parts)} pages):", out)


if __name__ == "__main__":
    if os.name == "nt":
        from render_playwright import main as render_with_playwright
        render_with_playwright()
    else:
        main()
