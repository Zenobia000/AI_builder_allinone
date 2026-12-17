"""Generate the six layout skeletons for 02-website/_archive/library-v1/starter/library/skeletons.

Each output file is self-contained: shared base CSS + layout CSS + demo content.
Look (colors, fonts, radius...) comes only from tokens.css variables.
"""
from pathlib import Path
import sys

OUT = Path(sys.argv[1])

HEAD = """<!doctype html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link id="tokens" rel="stylesheet" href="../styles/00-gray/tokens.css">
<script>
  /* Library preview only: open this file with ?style=03-organic to try another style.
     When copying into your project: delete this script and point the link above to tokens.css. */
  (function () {{
    var s = new URLSearchParams(location.search).get("style");
    if (s && /^[\\w-]+$/.test(s)) document.getElementById("tokens").href = "../styles/" + s + "/tokens.css";
  }})();
</script>
<style>
/* ---------- base: shared by every skeleton, uses only tokens.css variables ---------- */
*, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}
html {{ scroll-behavior: smooth; }}
body {{ background: var(--bg); color: var(--text); font-family: var(--font-body); font-size: var(--body-size); line-height: 1.75; -webkit-font-smoothing: antialiased; overflow-x: hidden; }}
img {{ display: block; max-width: 100%; height: auto; filter: var(--img-filter); }}
h1, h2, h3 {{ font-family: var(--font-head); font-weight: var(--head-weight); letter-spacing: var(--head-tracking); line-height: 1.15; }}
h1 {{ font-size: var(--h1); }}
h2 {{ font-size: var(--h2); margin-bottom: 1rem; }}
h3 {{ font-size: 1.25rem; }}
p + p {{ margin-top: .8em; }}
a {{ color: inherit; }}
ul, ol {{ list-style: none; }}
.wrap {{ width: min(var(--maxw), 100% - 40px); margin-inline: auto; }}
section, footer {{ padding-block: calc(var(--section-gap) / 2); }}
.eyebrow {{ display: block; font-size: .85rem; color: var(--muted); margin-bottom: .75rem; }}
.muted {{ color: var(--muted); }}
.btn {{ display: inline-block; background: var(--accent); color: var(--on-accent); padding: .9em 1.8em; border-radius: var(--radius); border: var(--border) solid transparent; text-decoration: none; font-weight: 700; line-height: 1.2; }}
.card {{ background: var(--surface); border-radius: var(--radius); border: var(--border) solid var(--line); box-shadow: var(--shadow); padding: 1.5rem; }}
.media {{ background: var(--surface); border-radius: var(--radius); overflow: hidden; }}
.media img {{ width: 100%; height: 100%; object-fit: cover; }}
.price {{ font-weight: 700; white-space: nowrap; }}
.site-head {{ padding-block: 18px; border-bottom: var(--border) solid var(--line); }}
.site-head .wrap {{ display: flex; justify-content: space-between; align-items: center; gap: 16px; }}
.logo {{ font-family: var(--font-head); font-weight: var(--head-weight); font-size: 1.2rem; text-decoration: none; }}
.site-head nav {{ display: flex; gap: 20px; font-size: .95rem; }}
.site-head nav a {{ text-decoration: none; color: var(--muted); }}
.steps li {{ counter-increment: step; }}
.steps li::before {{ content: counter(step); display: inline-grid; place-items: center; width: 2.2em; height: 2.2em; margin-bottom: .6rem; border-radius: 50%; background: var(--accent); color: var(--on-accent); font-weight: 700; }}
details {{ border-bottom: var(--border) solid var(--line); padding-block: .9rem; }}
details:first-of-type {{ border-top: var(--border) solid var(--line); }}
summary {{ cursor: pointer; font-weight: 700; }}
details p {{ margin-top: .5rem; color: var(--muted); }}
#footer {{ border-top: var(--border) solid var(--line); font-size: .9rem; color: var(--muted); }}
@media (max-width: 720px) {{ .site-head nav {{ display: none; }} }}
/* ---------- layout: {title} ---------- */
{layout_css}
</style>
</head>
<body>
"""

# ---------- demo content (from the instructor's example brief, fictional shop) ----------
BEANS = [
    ("巷口日常｜綜合豆", "堅果、黑巧克力、焦糖・中深焙", "適合加牛奶做拿鐵，或每天早上喝不膩的那一杯", "NT$380"),
    ("衣索比亞 耶加雪菲", "茉莉花、檸檬、紅茶・淺焙", "適合喜歡清爽、帶點果酸的人", "NT$480"),
    ("哥倫比亞 薇拉", "蘋果、蔗糖、牛奶巧克力・中焙", "第一次買單品豆，不知道從哪裡開始的人", "NT$420"),
    ("印尼 曼特寧", "雪松、黑糖、香料・深焙", "喜歡厚實、低酸口感的人", "NT$400"),
    ("本週限定｜肯亞 AA", "黑醋栗、葡萄柚、莓果・淺中焙", "想試試明亮果酸的人，數量有限", "NT$520"),
]
STEPS = [
    ("加 LINE", "點按鈕加我們的 LINE 好友"),
    ("選豆子", "告訴我們要哪一款、幾包、要不要磨粉"),
    ("取貨", "週四起到店自取，或選擇宅配"),
]
FAQ = [
    ("我不懂咖啡，要怎麼選？", "第一次買推薦「巷口日常」或「哥倫比亞 薇拉」；不確定就直接在 LINE 問我們。"),
    ("豆子買回家要怎麼放？", "放密封罐，避開陽光和潮濕，不用放冰箱；開封後兩到三週內喝完。"),
    ("可以幫我磨成粉嗎？", "可以，告訴我們你用手沖、法式濾壓壺還是摩卡壺。"),
    ("可以送禮嗎？", "可以，在 LINE 說要送禮，我們會附一張手寫卡片。"),
]
NAME = "巷口烘豆所"
TAGLINE = "每週小批烘焙，讓你在家也喝得到新鮮的咖啡。"
STORY = ("阿豪以前是上班族，每天早上排隊買一杯咖啡。後來自己沖，才發現新鮮烘好的豆子，香氣差這麼多。",
         "五年前，他在巷子口租了一個小店面，擺一台小烘豆機。每週只烘一點點，賣完就等下週。我們不賣最貴的豆子，只賣自己每天也會喝的豆子。")
HOURS = "週四至週日 12:00–19:00<br>週一至週三公休（週三在店裡烘豆）"
CTA = '<a class="btn" href="#">加 LINE 訂豆</a>'
IMG = "../../assets/"


def header():
    return f"""<header class="site-head"><div class="wrap">
  <a class="logo" href="#hero">{NAME}</a>
  <nav><a href="#story">故事</a><a href="#products">這週的豆子</a><a href="#how">怎麼訂</a><a href="#info">營業資訊</a></nav>
</div></header>
"""


def footer():
    return f"""<footer id="footer"><div class="wrap">
  <p>© {NAME}（虛構店家，課堂練習用）・本網站與 AI 協作完成</p>
</div></footer>
</body>
</html>
"""


def bean_cards(cls="card"):
    return "\n".join(
        f'    <li class="{cls}"><h3>{n}</h3><p class="muted">{f}</p><p>{w}</p><p class="price">{p} / 200g</p></li>'
        for n, f, w, p in BEANS)


def steps_list():
    return "\n".join(f"    <li><h3>{t}</h3><p class=\"muted\">{d}</p></li>" for t, d in STEPS)


def faq_list():
    return "\n".join(f"    <details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQ)


def info_block():
    return f"""<section id="info"><div class="wrap info-grid">
  <div><span class="eyebrow">營業資訊</span><h2>什麼時候來</h2><p>{HOURS}</p><p class="muted">到店自取，或選擇宅配。</p></div>
  <div><span class="eyebrow">常見問題</span>
{faq_list()}
  </div>
</div></section>
"""


def cta_block():
    return f"""<section id="cta"><div class="wrap cta-box">
  <h2>想喝喝看這週的豆子嗎？</h2>
  <p class="muted">每週三烘豆，週四開始可以取貨。</p>
  {CTA}
</div></section>
"""


SKELETONS = {}

# ---------- A: centered hero ----------
SKELETONS["a-center"] = ("A 置中主視覺", """
#hero { text-align: center; }
#hero h1 { margin-bottom: 1rem; }
#hero p { max-width: 34em; margin: 0 auto 2rem; }
#hero .media { margin-top: calc(var(--section-gap) / 2); aspect-ratio: 16 / 7; }
#story .wrap { display: grid; grid-template-columns: 1fr 1fr; gap: clamp(24px, 5vw, 64px); align-items: center; }
#story .media { aspect-ratio: 4 / 3; }
#products h2, #how h2 { text-align: center; margin-bottom: 2rem; }
.grid-3 { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 20px; }
.steps { display: grid; grid-template-columns: repeat(3, 1fr); gap: 24px; text-align: center; }
.info-grid { display: grid; grid-template-columns: 1fr 1.4fr; gap: clamp(24px, 5vw, 64px); }
.cta-box { text-align: center; }
.cta-box .btn { margin-top: 1.5rem; }
@media (max-width: 720px) {
  #story .wrap, .info-grid, .steps { grid-template-columns: 1fr; }
  #hero .media { aspect-ratio: 4 / 3; }
}
""", lambda: f"""{header()}
<section id="hero"><div class="wrap">
  <span class="eyebrow">自家烘焙・每週三出爐</span>
  <h1>{NAME}</h1>
  <p>{TAGLINE}</p>
  {CTA}
  <div class="media"><img src="{IMG}hero.jpg" alt="剛烘好的咖啡豆在冷卻盤裡攪拌"></div>
</div></section>

<section id="story"><div class="wrap">
  <div class="media"><img src="{IMG}roaster.jpg" alt="小型烘豆機"></div>
  <div><span class="eyebrow">我們的故事</span><h2>每週只烘一點點</h2><p>{STORY[0]}</p><p>{STORY[1]}</p></div>
</div></section>

<section id="products"><div class="wrap">
  <h2>這週的豆子</h2>
  <ul class="grid-3">
{bean_cards()}
  </ul>
</div></section>

<section id="how"><div class="wrap">
  <h2>怎麼訂</h2>
  <ol class="steps">
{steps_list()}
  </ol>
</div></section>

{info_block()}
{cta_block()}
{footer()}""")

# ---------- B: split hero, zigzag sections ----------
SKELETONS["b-split"] = ("B 左右分割", """
#hero .wrap { display: grid; grid-template-columns: 1fr 1.1fr; gap: clamp(24px, 5vw, 72px); align-items: center; min-height: min(80vh, 720px); }
#hero h1 { margin-bottom: 1rem; }
#hero p { margin-bottom: 2rem; max-width: 26em; }
#hero .media { aspect-ratio: 4 / 5; }
.zig .wrap { display: grid; grid-template-columns: 1fr 1fr; gap: clamp(24px, 5vw, 72px); align-items: center; }
.zig.flip .media { order: 2; }
.zig .media { aspect-ratio: 4 / 3; }
.list-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin-top: 2rem; }
.steps { display: grid; gap: 18px; margin-top: 1.5rem; }
.steps li { display: grid; grid-template-columns: auto 1fr; column-gap: 16px; }
.steps li::before { grid-row: span 2; margin: 0; }
.info-grid { display: grid; grid-template-columns: 1fr 1.4fr; gap: clamp(24px, 5vw, 64px); }
.cta-box { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 20px; }
.cta-box h2 { margin: 0; }
@media (max-width: 720px) {
  #hero .wrap, .zig .wrap, .list-2, .info-grid { grid-template-columns: 1fr; }
  #hero .wrap { min-height: 0; }
  #hero .media { order: -1; aspect-ratio: 4 / 3; }
  .zig.flip .media { order: 0; }
}
""", lambda: f"""{header()}
<section id="hero"><div class="wrap">
  <div>
    <span class="eyebrow">自家烘焙・每週三出爐</span>
    <h1>{NAME}</h1>
    <p>{TAGLINE}</p>
    {CTA}
  </div>
  <div class="media"><img src="{IMG}hero.jpg" alt="剛烘好的咖啡豆在冷卻盤裡攪拌"></div>
</div></section>

<section id="story" class="zig"><div class="wrap">
  <div class="media"><img src="{IMG}roaster.jpg" alt="小型烘豆機"></div>
  <div><span class="eyebrow">我們的故事</span><h2>每週只烘一點點</h2><p>{STORY[0]}</p><p>{STORY[1]}</p></div>
</div></section>

<section id="products"><div class="wrap">
  <span class="eyebrow">每包 200 克</span><h2>這週的豆子</h2>
  <ul class="list-2">
{bean_cards()}
  </ul>
</div></section>

<section id="how" class="zig flip"><div class="wrap">
  <div class="media"><img src="{IMG}brewing.jpg" alt="木桌上的手沖咖啡"></div>
  <div><span class="eyebrow">三個步驟</span><h2>怎麼訂</h2>
  <ol class="steps">
{steps_list()}
  </ol></div>
</div></section>

{info_block()}
{cta_block()}
{footer()}""")

# ---------- C: story scroll, narrow reading column, full-bleed photos ----------
SKELETONS["c-story"] = ("C 故事捲動", """
.narrow { width: min(680px, 100% - 40px); margin-inline: auto; }
#hero { position: relative; padding: 0; min-height: 88vh; display: grid; align-items: end; color: #fff; }
#hero .bg { position: absolute; inset: 0; background: var(--surface); }
#hero .bg img { width: 100%; height: 100%; object-fit: cover; }
#hero .bg::after { content: ""; position: absolute; inset: 0; background: linear-gradient(to top, rgba(0,0,0,.65), rgba(0,0,0,0) 60%); }
#hero .narrow { position: relative; padding-bottom: 12vh; }
#hero .eyebrow { color: rgba(255,255,255,.8); }
#hero p { margin: 1rem 0 2rem; }
.bleed { padding: 0; }
.bleed img { width: 100%; height: min(70vh, 640px); object-fit: cover; }
#story p { font-size: 1.15em; }
.stack { display: grid; gap: 0; margin-top: 1.5rem; }
.stack li { padding-block: 1.25rem; border-bottom: var(--border) solid var(--line); background: none; box-shadow: none; border-radius: 0; }
.stack li:first-child { border-top: var(--border) solid var(--line); }
.steps { display: grid; gap: 1.5rem; margin-top: 1.5rem; }
.info-grid { width: min(680px, 100% - 40px); display: grid; gap: 2.5rem; }
.cta-box { width: min(680px, 100% - 40px); text-align: center; }
.cta-box .btn { margin-top: 1.5rem; }
""", lambda: f"""{header()}
<section id="hero">
  <div class="bg"><img src="{IMG}hero.jpg" alt="剛烘好的咖啡豆在冷卻盤裡攪拌"></div>
  <div class="narrow">
    <span class="eyebrow">自家烘焙・每週三出爐</span>
    <h1>{NAME}</h1>
    <p>{TAGLINE}</p>
    {CTA}
  </div>
</section>

<section id="story"><div class="narrow">
  <span class="eyebrow">我們的故事</span><h2>每週只烘一點點</h2>
  <p>{STORY[0]}</p><p>{STORY[1]}</p>
</div></section>

<section class="bleed"><img src="{IMG}roaster.jpg" alt="小型烘豆機"></section>

<section id="products"><div class="narrow">
  <span class="eyebrow">每包 200 克</span><h2>這週的豆子</h2>
  <ul class="stack">
{bean_cards("item")}
  </ul>
</div></section>

<section class="bleed"><img src="{IMG}brewing.jpg" alt="木桌上的手沖咖啡"></section>

<section id="how"><div class="narrow">
  <h2>怎麼訂</h2>
  <ol class="steps">
{steps_list()}
  </ol>
</div></section>

{info_block()}
{cta_block()}
{footer()}""")

# ---------- D: bento grid ----------
SKELETONS["d-bento"] = ("D Bento 格狀", """
.bento { display: grid; grid-template-columns: repeat(4, 1fr); grid-auto-rows: minmax(150px, auto); gap: 16px; }
.tile { background: var(--surface); border-radius: var(--radius); border: var(--border) solid var(--line); box-shadow: var(--shadow); padding: 1.5rem; overflow: hidden; }
.tile.media { padding: 0; }
.t-title { grid-column: span 2; grid-row: span 2; display: flex; flex-direction: column; justify-content: flex-end; gap: 1rem; }
.t-photo { grid-column: span 2; grid-row: span 2; }
.t-wide { grid-column: span 2; }
#hero { padding-top: 24px; }
#products ul { grid-auto-rows: auto; }
#products .card:first-child { grid-column: span 2; grid-row: span 2; display: flex; flex-direction: column; justify-content: flex-end; }
#products .card:first-child h3 { font-size: var(--h2); }
.steps { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }
.steps li { background: var(--surface); border-radius: var(--radius); border: var(--border) solid var(--line); box-shadow: var(--shadow); padding: 1.5rem; }
.info-grid { display: grid; grid-template-columns: 1fr 2fr; gap: 16px; }
.info-grid > div { background: var(--surface); border-radius: var(--radius); border: var(--border) solid var(--line); box-shadow: var(--shadow); padding: 1.5rem; }
.cta-box { text-align: center; }
.cta-box .btn { margin-top: 1.5rem; }
@media (max-width: 860px) { .bento { grid-template-columns: repeat(2, 1fr); } }
@media (max-width: 560px) {
  .bento, .steps, .info-grid { grid-template-columns: 1fr; }
  .t-title, .t-photo, .t-wide, #products .card:first-child { grid-column: auto; grid-row: auto; }
  .t-photo { aspect-ratio: 4 / 3; }
}
""", lambda: f"""{header()}
<section id="hero"><div class="wrap bento">
  <div class="tile t-title">
    <span class="eyebrow">自家烘焙・每週三出爐</span>
    <h1>{NAME}</h1>
    <p>{TAGLINE}</p>
    <div>{CTA}</div>
  </div>
  <div class="tile media t-photo"><img src="{IMG}hero.jpg" alt="剛烘好的咖啡豆在冷卻盤裡攪拌"></div>
  <div class="tile"><span class="eyebrow">烘豆日</span><h3>每週三</h3></div>
  <div class="tile"><span class="eyebrow">營業</span><h3>週四至週日</h3></div>
  <div id="story" class="tile t-wide"><span class="eyebrow">我們的故事</span><p>{STORY[1]}</p></div>
  <div class="tile media t-wide"><img src="{IMG}roaster.jpg" alt="小型烘豆機"></div>
</div></section>

<section id="products"><div class="wrap">
  <h2>這週的豆子</h2>
  <ul class="bento">
{bean_cards()}
  </ul>
</div></section>

<section id="how"><div class="wrap">
  <h2>怎麼訂</h2>
  <ol class="steps">
{steps_list()}
  </ol>
</div></section>

{info_block()}
{cta_block()}
{footer()}""")

# ---------- E: magazine / editorial ----------
SKELETONS["e-magazine"] = ("E 雜誌欄", """
#hero { padding-top: 32px; }
.masthead { display: flex; justify-content: space-between; gap: 12px; border-bottom: var(--border) solid var(--text); padding-bottom: .6rem; margin-bottom: 1.5rem; font-size: .85rem; color: var(--muted); }
#hero h1 { font-size: calc(var(--h1) * 1.35); line-height: 1; }
#hero .lede { display: grid; grid-template-columns: 2fr 1fr; gap: 32px; align-items: end; margin-top: 1.5rem; }
#hero .lede p { font-size: 1.2em; }
#hero .media { margin-top: 2rem; aspect-ratio: 21 / 9; }
.cols { columns: 2; column-gap: 48px; }
.cols p:first-child::first-letter { float: left; font-family: var(--font-head); font-size: 3.6em; line-height: .9; padding-right: .1em; }
#story .wrap { display: grid; grid-template-columns: 1fr 2fr; gap: 48px; }
.index li { display: grid; grid-template-columns: 3rem 1fr auto; gap: 16px; align-items: baseline; padding-block: 1.2rem; border-top: var(--border) solid var(--line); background: none; box-shadow: none; border-radius: 0; }
.index li::before { content: counter(bean, decimal-leading-zero); counter-increment: bean; font-family: var(--font-head); color: var(--muted); }
.index li > * { grid-column: 2; }
.index li .price { grid-column: 3; grid-row: 1; }
.steps { display: grid; grid-template-columns: repeat(3, 1fr); gap: 32px; border-top: var(--border) solid var(--text); padding-top: 1.5rem; }
.info-grid { display: grid; grid-template-columns: 1fr 2fr; gap: 48px; }
.cta-box { border-top: var(--border) solid var(--text); border-bottom: var(--border) solid var(--text); padding-block: 2.5rem; display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 20px; }
.cta-box h2 { margin: 0; }
@media (max-width: 720px) {
  #hero .lede, #story .wrap, .steps, .info-grid { grid-template-columns: 1fr; }
  .cols { columns: 1; }
  #hero .media { aspect-ratio: 4 / 3; }
  .index li { grid-template-columns: 2.2rem 1fr; }
  .index li .price { grid-column: 2; grid-row: auto; }
}
""", lambda: f"""{header()}
<section id="hero"><div class="wrap">
  <div class="masthead"><span>第 214 週・本週烘焙</span><span>台北・巷口</span></div>
  <h1>{NAME}</h1>
  <div class="lede"><p>{TAGLINE}</p><div>{CTA}</div></div>
  <div class="media"><img src="{IMG}hero.jpg" alt="剛烘好的咖啡豆在冷卻盤裡攪拌"></div>
</div></section>

<section id="story"><div class="wrap">
  <div><span class="eyebrow">我們的故事</span><h2>每週只烘一點點</h2></div>
  <div class="cols"><p>{STORY[0]}</p><p>{STORY[1]}</p></div>
</div></section>

<section id="products"><div class="wrap">
  <span class="eyebrow">每包 200 克</span><h2>這週的豆子</h2>
  <ul class="index">
{bean_cards("item")}
  </ul>
</div></section>

<section id="how"><div class="wrap">
  <h2>怎麼訂</h2>
  <ol class="steps">
{steps_list()}
  </ol>
</div></section>

{info_block()}
{cta_block()}
{footer()}""")

# ---------- F: menu / price list first ----------
SKELETONS["f-menu"] = ("F 商品清單", """
#hero { padding-bottom: 0; }
#hero .wrap { display: grid; grid-template-columns: 1.3fr 1fr; gap: 32px; align-items: center; }
#hero h1 { margin-bottom: .75rem; }
#hero p { margin-bottom: 1.5rem; }
#hero .media { aspect-ratio: 3 / 2; }
.menu { background: var(--surface); border-radius: var(--radius); border: var(--border) solid var(--line); box-shadow: var(--shadow); padding: clamp(20px, 4vw, 48px); }
.menu li { display: grid; grid-template-columns: 1fr auto; column-gap: 16px; padding-block: 1rem; border-bottom: 1px dashed var(--line); background: none; box-shadow: none; border-radius: 0; border-left: 0; border-right: 0; border-top: 0; }
.menu li:last-child { border-bottom: 0; }
.menu li h3 { grid-column: 1; }
.menu li .price { grid-column: 2; grid-row: 1; }
.menu li p { grid-column: 1 / -1; margin-top: .2rem; }
#story .wrap { display: grid; grid-template-columns: 1fr 1.5fr; gap: 40px; align-items: center; }
#story .media { aspect-ratio: 1; }
.steps { display: grid; grid-template-columns: repeat(3, 1fr); gap: 24px; }
.info-grid { display: grid; grid-template-columns: 1fr 1.4fr; gap: 40px; }
.cta-box { text-align: center; }
.cta-box .btn { margin-top: 1.5rem; }
@media (max-width: 720px) {
  #hero .wrap, #story .wrap, .steps, .info-grid { grid-template-columns: 1fr; }
}
""", lambda: f"""{header()}
<section id="hero"><div class="wrap">
  <div>
    <span class="eyebrow">自家烘焙・每週三出爐</span>
    <h1>{NAME}</h1>
    <p>{TAGLINE}</p>
    {CTA}
  </div>
  <div class="media"><img src="{IMG}beans-scoop.jpg" alt="量勺和麻布袋裡的咖啡豆"></div>
</div></section>

<section id="products"><div class="wrap">
  <h2>這週的豆子</h2>
  <ul class="menu">
{bean_cards("item")}
  </ul>
</div></section>

<section id="how"><div class="wrap">
  <h2>怎麼訂</h2>
  <ol class="steps">
{steps_list()}
  </ol>
</div></section>

<section id="story"><div class="wrap">
  <div class="media"><img src="{IMG}roaster.jpg" alt="小型烘豆機"></div>
  <div><span class="eyebrow">我們的故事</span><h2>每週只烘一點點</h2><p>{STORY[0]}</p><p>{STORY[1]}</p></div>
</div></section>

{info_block()}
{cta_block()}
{footer()}""")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for slug, (title, css, body) in SKELETONS.items():
        html = HEAD.format(title=f"骨架 {title}", layout_css=css.strip()) + body()
        (OUT / f"{slug}.html").write_text(html, encoding="utf-8", newline="\n")
        print("wrote", slug)


if __name__ == "__main__":
    main()
