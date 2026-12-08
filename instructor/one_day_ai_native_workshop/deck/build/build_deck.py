"""Build the 62-slide deck (direction 1: white Swiss grid) from the slide script.

Usage: python build/build_deck.py
Writes slides/NN-*.html and rewrites the MANIFEST in index.html.
"""
from __future__ import annotations

import io
import re
from pathlib import Path

import qrcode
import qrcode.image.svg

ROOT = Path(__file__).resolve().parent.parent
SLIDES = ROOT / "slides"
HANDBOOK_URL = "https://github.com/Zenobia000/AI_builder_allinone"

SEGMENTS = {
    "A": ("開場", "AI 時代，業界在想什麼"),
    "B": ("業界案例", "業界的人實際怎麼做"),
    "C": ("實作一：做網站", "Q1　天天用 AI，為什麼業界說你不會用？"),
    "L": ("午休", "12:20–13:10　吃飽再回來"),
    "D": ("實作二：剪短影片", "Q2　AI 都會做了，人還要會什麼？"),
    "E": ("別人的 Skill", "Q3　工具一直換，今天學的會不會過期？"),
    "F": ("收尾", "三個疑問，三個答案"),
}

HEAD = """<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="UTF-8">
<title>P{n:02d} · {title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@400;500;700;900&family=JetBrains+Mono:wght@400;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../shared/tokens.css">
</head>
"""


def vlen(s: str) -> float:
    """Approximate rendered width in em for one line (CJK = 1em, ASCII ~0.56em)."""
    s = re.sub(r"<[^>]+>", "", s)
    w = 0.0
    for ch in s:
        if ch == " ":
            w += 0.28
        elif ord(ch) < 0x2E80:
            w += 0.58
        else:
            w += 1.0
    return w


def fit(lines: list[str], max_px: int, width: int = 1728) -> int:
    longest = max(vlen(x) for x in lines)
    return int(min(max_px, width / max(longest, 1) * 0.97))


def band(seg: str) -> str:
    name, quest = SEGMENTS[seg]
    letter = seg if seg != "L" else "—"
    cells = "".join(
        f'<span class="on">{c}</span>' if c == seg else f"<span>{c}</span>" for c in "ABCDEF"
    )
    return (
        f'<header class="band"><div class="seg"><b>{letter}</b>{name}</div>'
        f'<div class="quest">{quest}</div><div class="map">{cells}</div></header>'
    )


def turn(t: tuple | None) -> str:
    if not t:
        return ""
    kind, ask, n, unit = (list(t) + [None, None, None])[:4]
    ask_html = f'<div class="ask">{ask}</div>' if ask else ""
    return (
        f'<aside class="turn"><div class="say">換你了</div>'
        f'<div class="what"><div class="kind">{kind}</div>{ask_html}</div>'
        f'<div class="time"><span class="n">{n}</span><span class="u">{unit or "分鐘"}</span></div></aside>'
    )


# ---------------- page bodies ----------------

def d1(lines: list[str], setup: str | None = None, q: str | None = None, sub: str | None = None,
       max_px: int = 160) -> str:
    allv = lines + ([setup] if setup else [])
    size = fit(allv, max_px)
    out = f'<p class="d1-q">{q}</p>' if q else ""
    st = f'<span class="setup">{setup}</span>' if setup else ""
    out += f'<p class="d1" style="font-size:{size}px">{st}{"<br>".join(lines)}</p>'
    if sub:
        out += f'<p class="d1-sub">{sub}</p>'
    return out


def number(pre: str, num: str, post: str, src: str) -> str:
    return (f'<p class="d2-pre">{pre}</p><p class="d2-num">{num}</p>'
            f'<p class="d2-post">{post}</p><p class="d2-src">出處：{src}</p>')


def statement(pre: str, big: str, post: str = "", src: str = "") -> str:
    out = f'<p class="d2-pre ink2">{pre}</p><p class="d2-big">{big}</p>'
    if post:
        out += f'<p class="d2-post">{post}</p>'
    if src:
        out += f'<p class="d2-src">{src}</p>'
    return out


def quote(lines: list[str], who: str, gloss: str = "") -> str:
    size = fit(lines, 76)
    out = f'<p class="d2-quote" style="font-size:{size}px">{"<br>".join(lines)}</p><p class="d2-who">—— {who}</p>'
    if gloss:
        out += f'<p class="d2-gloss">{gloss}</p>'
    return out


def h(title: str, lede: str = "", small: bool = False) -> str:
    cls = "h small" if small else "h"
    out = f'<h1 class="{cls}">{title}</h1>'
    if lede:
        out += f'<p class="lede">{lede}</p>'
    return out


def lst(items: list, cls: str = "") -> str:
    lis = []
    for it in items:
        k, txt = it[0], it[1]
        b = f'<span class="b">{it[2]}</span>' if len(it) > 2 else ""
        lis.append(f'<li><span class="k">{k}</span><span>{txt}{b}</span></li>')
    return f'<ul class="list {cls}">{"".join(lis)}</ul>'


def cmp(left: tuple, right: tuple, dim: str = "") -> str:
    def col(c, is_dim):
        tag, hd, *ps = c
        body = "".join(f"<p>{p}</p>" for p in ps)
        return f'<div class="{"dim" if is_dim else ""}"><div class="tag">{tag}</div><div class="hd">{hd}</div>{body}</div>'
    return f'<div class="cmp">{col(left, dim == "left")}{col(right, dim == "right")}</div>'


def prompt(code: str, tag: str = "指令（寶典裡可以直接複製）", sm: bool = False) -> str:
    return f'<div class="prompt"><div class="tag">{tag}</div><code class="{"sm" if sm else ""}">{code}</code></div>'


def steps(items: list[str]) -> str:
    return '<ol class="steps">' + "".join(
        f'<li><span class="k">{"①②③④⑤⑥"[i]}</span><span>{t}</span></li>' for i, t in enumerate(items)
    ) + "</ol>"


def qr_svg(url: str) -> str:
    img = qrcode.make(url, image_factory=qrcode.image.svg.SvgPathImage, border=0)
    buf = io.BytesIO()
    img.save(buf)
    svg = buf.getvalue().decode()
    return svg[svg.index("<svg"):]


# ---------------- the deck ----------------
# Each entry: (n, seg, density, slug, title, body_html, turn_or_None, notes)

S = []


def add(n, seg, dens, slug, title, body, t=None, notes=""):
    S.append(dict(n=n, seg=seg, dens=dens, slug=slug, title=title, body=body, turn=t, notes=notes))


# ---- A ----
add(1, "A", "D1", "cover", "封面", "", None, "不自我介紹，直接進第 2 頁")
add(2, "A", "D1", "question", "問題：會用 AI 嗎",
    d1(["業界會說你", "「會用 AI」嗎？"], setup="你每天都在用 AI。"),
    ("舉手", "覺得會的舉手", 1), "先數人數，不給答案。「我們下午 4 點再回來看這個問題。」")
add(3, "A", "D2", "data-11", "數據：11%",
    number("學生覺得學校教的 AI 能力", "11%", "認為完全夠職場用", "1111 人力銀行，2026"),
    None, "強調：不是學校不好，是業界變太快")
add(4, "A", "D2", "data-62", "數據：62%",
    number("給新鮮人的 AI 職缺", "62%", "不限科系", "104 人力銀行，2026 Q1"),
    None, "對文科、商科學生說：「這裡面有你的位置。」")
add(5, "A", "D3", "about-me", "我是誰",
    h("我是誰，為什麼來教你們")
    + lst([("現在", '<span class="todo">在業界做什麼（一行）【待講師填】</span>'),
           ("做過", '<span class="todo">一個代表作（一行）【待講師填】</span>'),
           ("為什麼", "學校教的，和業界在用的，中間有一段落差", "我想幫你補上這一段")]),
    None, "Why me。講一個自己的真實故事，不要念履歷")
add(6, "A", "D3", "promise", "今天帶走什麼",
    h("今天結束，你會帶走四樣東西", "都是你自己做出來的")
    + lst([("①", "一個放上網路的網站"), ("②", "一支 60 秒的短影片"),
           ("③", "一套跟 AI 工作的方法"), ("④", "一本寶典，回家繼續用")]),
    None, "What benefit")
add(7, "A", "D1", "what-is-chatgpt", "問題：ChatGPT 是什麼",
    d1(["ChatGPT", "到底是什麼？"], sub="搜尋引擎？　很會講話的程式？　還是別的東西？"),
    ("想一想", "三個選項，你選哪一個？", 30, "秒"), "先讓學生選，不給答案")
add(8, "A", "D2", "brain-in-vat", "圖解：缸中之腦",
    statement("把 AI 想成", "一顆泡在缸裡的大腦", "它只收得到你打的字"),
    None, "沿用 v3。「它沒看過你的教室、你的老師，也不知道你昨天發生什麼事。」")
add(9, "A", "D3", "three-limits", "三個限制",
    h("所以，它有三個限制")
    + lst([("①", "記不住", "換一個對話，就忘了你是誰"),
           ("②", "沒有手腳", "只能說，不能幫你動手做"),
           ("③", "會亂講", "說得很有自信，但不一定對")]),
    None, "每個限制一句話帶過，下午會一個一個解")
add(10, "A", "D2", "karpathy", "引言：Karpathy",
    quote(["「LLM 是人的魂魄：", "對人的隨機模擬。」"], "Andrej Karpathy，2025",
          "LLM＝大型語言模型，也就是 ChatGPT、Claude 背後的那顆大腦"),
    None, "白話：你不是在查資料，是在交代工作給一個很聰明、但不完美的同事")
add(11, "A", "D1", "pause-5y", "停頓：五年變多少",
    d1(["那這個同事", "五年內變了多少？"]), None, "轉場，停 3 秒")

timeline = '<div class="cols" style="grid-template-columns:repeat(4,1fr)">' + "".join(
    f'<div><div class="yr">{y}</div><div class="tx">{a}</div><div class="sm">人要會：{b}</div></div>'
    for y, a, b in [("2022", "會聊天", "會問"), ("2024", "會思考", "把事情講清楚"),
                    ("2025", "會動手做事", "出題、驗收"), ("2026", "會帶著技能上工", "把經驗存下來")]
) + "</div>"
add(12, "A", "D3", "timeline", "時間軸", h("AI 這幾年長大的速度") + timeline, None,
    "每一站只講一句：人的工作因此變成什麼")
add(13, "A", "D2", "data-young", "數據：新人變少",
    number("22–25 歲、在 AI 影響大的職業", "−16–19%", "就業人數少了這麼多",
           "Stanford，Brynjolfsson 等人，2025"),
    None, "重點是少招新人，不是裁員。先讓學生緊張一下")
add(14, "A", "D2", "reversal", "反轉",
    statement("但同一份研究也發現：", "AI 當「幫手」的工作", "人數反而持平，甚至成長",
              "差別不在 AI，在你是被取代的用法，還是被加強的用法"),
    None, "反轉")
add(15, "A", "D3", "industry-quotes", "業界要求",
    h("業界已經這樣要求了")
    + lst([("Shopify", "「反射性地使用 AI，是基本要求。」", "執行長 Tobi Lütke，2025"),
           ("Microsoft", "「新人第一天就是主管，因為他管的是 AI。」", "Microsoft 工作趨勢報告，2025"),
           ("台灣大", "7 成員工，自己做出 AI 小工具", "總經理規定 IT 不幫做，大家自己來")], cls="wide tight"),
    None, "三則都標出處和年份。台灣大那則講細一點")
add(16, "A", "D2", "jian-lifeng", "引言：簡立峰",
    quote(["「一問一答叫抄襲，", "十問十答叫學習，", "百問百答叫創造。」"], "簡立峰，2025"),
    ("舉手", "你通常問 AI 幾次就收手？", 1),
    "先問再翻這頁。補一句：多輪對話成功率約 67%，只問一次約 49%（Anthropic，2026）")
add(17, "A", "D3", "three-questions", "今天的三個疑問",
    h("今天要解開三個疑問")
    + lst([("Q1", "天天用 AI，為什麼業界說你不會用？"), ("Q2", "AI 都會做了，人還要會什麼？"),
           ("Q3", "工具一直換，今天學的會不會過期？")], cls="tight"),
    ("想一想", "選一題你最想知道答案的", 1), "這頁之後，三個疑問會出現在每段的頁首")

# ---- B ----
add(18, "B", "D1", "transition", "過場：看業界", d1(["先看業界的人", "實際怎麼做"]))
add(19, "B", "D2", "case-task", "案例一：任務",
    statement("案例一", "兩週內，設計一門給你們的課", "就是今天這堂"), None, "這堂課就是這樣備出來的")
add(20, "B", "D3", "case-decompose", "案例一：拆解",
    h("第一步：我沒有直接叫 AI「幫我設計課程」", small=True)
    + lst([("①", "專家怎麼教？"), ("②", "研究怎麼說？"), ("③", "業界要什麼人？"),
           ("④", "工具現在長怎樣？"), ("⑤", "一天的課怎麼排？")], cls="tight")
    + '<p class="lede">我先拆成五個小問題</p>', None, "拆解。可補拆解筆記截圖")
add(21, "B", "D2", "case-agents", "案例一：派研究員",
    statement("然後", "讓 AI 同時派出 5 個研究員", "6 分鐘，讀了上百個來源")
    + '<div class="ph" style="margin-top:40px;height:200px">截圖：AI 同時跑 5 個研究的畫面【待放】</div>',
    None, "秀 workflow 畫面截圖")
add(22, "B", "D3", "case-reject", "案例一：退件",
    h("第一版，被我退件了")
    + cmp(("AI 的第一版", "家教模式", "一步一步教你寫程式"),
          ("我的意見", "學生要的是業界", "不是考試，是工作上真的用得到的做法"), dim="left")
    + '<p class="note"><b>判斷「這版不對」的是我，不是 AI。</b></p>', None, "迭代")
add(23, "B", "D2", "case-result", "案例一：結果",
    statement("結果", "上百個來源，每句話都附出處", "全部存成檔案，就是你手上的寶典"), None, "沉澱")
add(24, "B", "D3", "case-two", "案例二",
    h("案例二：<span class=\"todo\">【待講師提供】</span>")
    + lst([("任務", '<span class="todo">要解決什麼問題（一行）</span>'),
           ("做法", '<span class="todo">怎麼拆、怎麼跟 AI 來回（一行）</span>'),
           ("結果", '<span class="todo">省了多少時間、做出什麼（一行）</span>')], cls="wide"),
    None, "講師工作上的真實案例")
add(25, "B", "D2", "four-moves", "四個動作",
    h("業界跟 AI 工作，只有四個動作", small=True)
    + '<div class="moves"><b>拆解</b><i>→</i><b>對話</b><i>→</i><b>修改</b><i>→</i><b>存下來</b></div>'
    + '<p class="d1-sub">接下來的每個實作，都照這四步走</p>', None, "全天最重要的一頁")

# ---- C ----
add(26, "C", "D1", "q1", "Q1", d1(["天天用 AI，", "為什麼業界說你不會用？"], q="Q1", max_px=128),
    None, "答案在第 33 頁")
add(27, "C", "D2", "task-card", "任務卡：網站",
    statement("任務", "幫「巷口烘豆所」做一頁網站", "目標：讓客人加 LINE 訂豆子",
              "虛構的小店。接案、行銷、品牌工作最常遇到的需求"))
add(28, "C", "D3", "decompose", "先拆解",
    h("動手之前，先拆", "這一步不用電腦")
    + lst([("①", "給誰看？"), ("②", "要他做什麼？"), ("③", "頁面要有哪幾塊？"), ("④", "手上有什麼素材？")], cls="tight"),
    ("想一想", "寫在紙上", 2), "拆解")
add(29, "C", "D2", "round-1", "第一輪",
    h("第一輪：只說一句話") + prompt("幫我做一個咖啡店網站", tag="指令")
    + '<p class="note">看看結果：能用，但跟隔壁長得一樣，內容是 AI 編的。</p>',
    ("跟著做", "一起打這句", 5))
add(30, "C", "D4", "round-2", "第二輪",
    h("第二輪：給它說明書，並要它先提方案")
    + prompt("請讀 brief.md 和 assets 資料夾。先提出版面和配色方案，<mark>等我確認後再開始寫。</mark>")
    + '<p class="note">重點在<b>「等我確認後再寫」</b>：AI 會反問你，你負責回答。</p>',
    ("跟著做", None, 15))
add(31, "C", "D2", "round-3", "第三輪",
    h("第三輪：裝上設計師的 skill") + prompt("/plugin install frontend-design@claude-plugins-official", tag="指令")
    + '<p class="note">skill 就是把專家的做事方法，寫成 AI 看得懂的說明書。</p>',
    ("跟著做", None, 10))
add(32, "C", "D3", "three-rounds", "三輪並排",
    h("三輪的結果，放在一起看")
    + '<div class="shots">' + "".join(
        f'<div><div class="ph">截圖：{c}【課堂現場放】</div><div class="cap">{c}</div></div>'
        for c in ["第一輪", "第二輪", "第三輪"]) + "</div>",
    ("聊一聊", "哪一輪差最多？為什麼？", 3), "讓學生自己講出答案")
add(33, "C", "D1", "reveal-q1", "揭曉 Q1",
    d1(["差別不在工具，", "在你怎麼交代。"], q="Q1 的答案"),
    None, "會用 AI＝會拆解 + 會給脈絡 + 會借專家的 skill")
three = '<div class="cols" style="grid-template-columns:repeat(3,1fr)">' + "".join(
    f'<div><div class="yr" style="font-size:56px">{a}</div><div class="sm" style="font-size:30px">{b}</div></div>'
    for a, b in [("哪裡", "手機版第一屏"), ("看到什麼", "看不到加 LINE 的按鈕"), ("應該要", "按鈕要在第一屏")]
) + "</div>"
add(34, "C", "D3", "reject-3", "退件三段式",
    h("驗收是你的工作", "退件時，講清楚三件事") + three
    + '<p class="note">不要只說「不好，重來」。</p>', None, "沿用 v3 的退件三段式")
add(35, "C", "D4", "review", "自己做：驗收",
    h("用手機打開你的網站，找出 3 個問題")
    + steps(["用三段式退件：哪裡 → 看到什麼 → 應該要", "一次只改一件事", "改完再用手機看一次"])
    + '<p class="crit"><b>完成標準</b>　見寶典 02-website/starter/checklist.md</p>',
    ("自己做", "老師會下去巡", 25))
add(36, "C", "D4", "deploy", "自己做：放上網路",
    h("把網站放上網路")
    + steps(["請 AI 檢查：檔名沒有中文、路徑都是相對路徑", "打開 Netlify Drop（app.netlify.com/drop）",
             "把整個網站資料夾拖進去"])
    + '<p class="crit"><b>拿到網址後</b>　跟隔壁交換，用手機互看</p>',
    ("自己做", None, 15))
add(37, "C", "D4", "save-skill", "存成 skill",
    h("存下來：把剛剛的做法變成 skill")
    + prompt("把我們剛剛的做法整理成 .claude/skills/landing-page/SKILL.md，用五個問句的格式。"
             "<mark>我沒說過的地方標【待補】</mark>，不要自己編。", sm=True)
    + '<p class="note">做完這一步，你就有了第一個自己的 skill。</p>',
    ("自己做", None, 10))
add(38, "C", "D3", "five-questions", "五個問句",
    h("一份好的 skill，要回答五個問題", "對照你的 SKILL.md，缺哪一題？")
    + lst([("1", "什麼時候用？"), ("2", "要先給什麼？"), ("3", "怎麼做？"),
           ("4", "怎樣算好、什麼不能做？"), ("5", "最後交出什麼？")], cls="tight"))

# ---- lunch ----
add(39, "L", "D1", "lunch", "午餐", d1(["午餐時間"]),
    ("想一想", "你的網站，還想退件哪一點？", 50))

# ---- D ----
add(40, "D", "D1", "q2", "Q2", d1(["AI 都會做了，", "人還要會什麼？"], q="Q2", max_px=144))
add(41, "D", "D2", "80-20", "剪片 80/20",
    '<p class="d2-pre">業界剪一支片，時間花在哪？</p>'
    '<div class="pair"><div><div class="d2-num dim">20%</div><div class="cap dim">剪接</div></div>'
    '<div><div class="d2-num">80%</div><div class="cap">決定剪什麼</div></div></div>'
    '<p class="d2-src">業界經驗值，不是研究數字</p>')
add(42, "D", "D3", "license", "授權",
    h("剪別人的影片之前，先看能不能用")
    + cmp(("不行", "TED 演講", "授權寫明：不能剪成片段"),
          ("可以", "CC 授權的影片", "例如 Wikimedia Commons 上的影片", "標清楚出處，就能剪"), dim="left"),
    ("舉手", "先猜：TED 能不能剪？", 1), "先猜再翻牌")
add(43, "D", "D2", "task-video", "任務卡：短影片",
    statement("任務", "把 Bengio 的 20 分鐘訪談<br>剪成 60 秒中文字幕短影片", "",
              "Bengio：AI 領域的圖靈獎得主"))
add(44, "D", "D3", "video-steps", "短影片拆解",
    h("短影片，先拆成六步", "桌上的 A5 紙卡，就是這六格")
    + '<div class="cols" style="grid-template-columns:repeat(6,1fr)">' + "".join(
        f'<div><div class="yr" style="font-size:56px">{k}</div><div class="tx">{t}</div></div>'
        for k, t in zip("①②③④⑤⑥", ["看懂", "選一個觀點", "找金句", "排結構", "剪", "檢查"])) + "</div>")


def row(t, d, a, b):
    return (f'<div class="r"><div class="t">{t}</div><div class="d">{d}</div>'
            f'<div class="bar"><i style="left:{a/60*100:.1f}%;width:{(b-a)/60*100:.1f}%"></i></div></div>')


add(45, "D", "D3", "60s", "60 秒結構",
    h("60 秒怎麼排")
    + '<div class="rows">' + row("0–3 秒", "最讓人想停下來的一句", 0, 3) + row("3–15 秒", "他是誰、在回答什麼", 3, 15)
    + row("15–50 秒", "一個觀點，加一個例子", 15, 50) + row("50–60 秒", "收尾金句，加出處", 50, 60) + "</div>"
    + '<p class="d2-src">「3 秒定生死」是業界經驗法則，不是官方數字</p>')
add(46, "D", "D1", "demo", "示範", d1(["先看我做一次"], sub="這段你只要看，不用動手"),
    None, "老師示範 25 分鐘，照寶典 03-video-short 的步驟")
add(47, "D", "D2", "fail-demo", "失敗示範",
    h("出錯很正常：直接裁成直式，臉被切掉了", small=True)
    + '<div class="vv">'
      '<figure><div class="phone"><div class="face" style="left:150px"></div></div>'
      '<figcaption>直接裁切<span>臉只剩一半</span></figcaption></figure>'
      '<div class="to">→</div>'
      '<figure><div class="phone"><div class="blur"></div><div class="main"><div class="face"></div></div></div>'
      '<figcaption>背景模糊、主畫面置中<span>整個人都在</span></figcaption></figure>'
    '</div>', None, "故意示範失敗")
add(48, "D", "D4", "read-video", "讓 AI 讀懂影片",
    h("換你：先讓 AI 讀懂影片")
    + prompt("這是一段訪談的逐字稿 bengio.srt。用繁體中文列出 5 個主題，每個附上時間和一句最有力的原句。"),
    ("自己做", None, 20))
add(49, "D", "D4", "choose", "決定剪什麼",
    h("決定剪什麼（最重要的一步）")
    + prompt("<mark>先不要給我答案。</mark>問我 2 個問題，幫我自己選出開頭那一句。")
    + '<p class="note">讓 AI 反問你。你在回答的過程中，會自己想清楚。</p>',
    ("自己做", None, 20))
add(50, "D", "D1", "break", "休息", d1(["休息 10 分鐘"]))
add(51, "D", "D4", "cut", "剪、轉直式、上字幕",
    h("剪、轉直式、上字幕", "讓 AI 寫指令，你負責看結果、退件")
    + '<p class="crit" style="margin-top:48px"><b>完成標準</b><br>靜音也看得懂　·　前 3 秒有吸引力<br>沒有扭曲原意　·　有標出處</p>'
    + '<p class="note">卡住了？舉手，老師給你備案素材。</p>',
    ("自己做", None, 25))
add(52, "D", "D1", "reveal-q2", "揭曉 Q2", d1(["剪接交給 AI，", "判斷留給你。"], q="Q2 的答案"),
    None, "把網站和影片兩份 SKILL.md 並排：任務完全不同，四個動作一樣")

# ---- E ----
add(53, "E", "D1", "q3", "Q3", d1(["工具一直換，", "今天學的會不會過期？"], q="Q3", max_px=136))
add(54, "E", "D2", "reveal-q3", "揭曉 Q3",
    statement("Q3 的答案", "不會。", "skill 是你的工作方法，換工具也帶得走",
              "Skill 已經是跨平台的開放標準（2026 年 10 月交給 Linux 基金會管理）"))
add(55, "E", "D3", "catalog", "送你 Skill 大全",
    h("送你一份 Skill 大全", "寶典 04-skills/catalog.md")
    + '<div class="cols" style="grid-template-columns:repeat(3,1fr);row-gap:40px;margin-top:56px">' + "".join(
        f'<div><div class="tx" style="margin-top:0">{c}</div></div>'
        for c in ["做網站", "剪影片", "文件、簡報", "研究、學習", "工作效率", "自己做 skill"]) + "</div>"
    + '<p class="note">每一個都標了：信任等級、難不難、怎麼裝。</p>', None, "各類挑 1 個代表念出來")
add(56, "E", "D3", "trust", "三級信任",
    h("怎麼挑：看它從哪裡來", "熱門，不代表安全")
    + lst([("★★★", "官方的", "直接裝"), ("★★", "有名的作者", "先請 AI 讀說明，再決定"),
           ("★", "來路不明", "不要裝")], cls="wide"),
    None, "不講太硬的資安")
add(57, "E", "D3", "which-one", "你會裝哪個",
    h("同樣是「YouTube 轉短影片」，你會裝哪個？", small=True)
    + cmp(("左", "A", "有寫授權", "支援 Windows", "有很多人在用"),
          ("右", "B", "沒寫授權", "0 顆星", "說明只有一行")),
    ("舉手", "選左邊，還是右邊？", 1), "讓學生自己判斷")
add(58, "E", "D4", "install", "請 AI 幫你裝",
    h("叫 AI 幫你裝")
    + prompt("請幫我從 〈網址〉 安裝這個 skill。<br>"
             "1. <mark>先讀說明</mark>，告訴我它會做什麼、需不需要額外的密碼或軟體<br>"
             "2. 裝好後告訴我怎麼叫它", sm=True),
    ("跟著做", "從大全挑一個裝", 10), "第 1 點就是在教「看懂再裝」")

# ---- F ----
add(59, "F", "D1", "showcase", "作品快閃", d1(["作品快閃"], sub="全班的網站和短影片，每個 15 秒"),
    None, "峰終定律：最後的高峰。氣氛要熱")
add(60, "F", "D3", "summary", "一頁總結",
    h("三個疑問，三個答案")
    + lst([("Q1", "會用 AI＝會拆解、會交代、會借專家的 skill"), ("Q2", "剪接交給 AI，判斷留給你"),
           ("Q3", "skill 是你的，換工具也帶得走")], cls="tight"))
add(61, "F", "D1", "ask-again", "再問一次", d1(["現在，你會說自己", "「會用 AI」了嗎？"]),
    ("舉手", "跟早上比比看", 1), "回到第 2 頁的問題，比較人數")
add(62, "F", "D2", "next", "回家第一件事",
    h("寶典在這裡")
    + f'<div class="qr">{qr_svg(HANDBOOK_URL)}<div><div class="tx">回家第一件事：<br>用你的 skill，<br>做自己的求職作品集</div>'
      f'<div class="url">{HANDBOOK_URL.replace("https://", "")}</div></div></div>')


COVER = """<body class="cover" data-density="D1">
  <main class="frame">
    <p class="title">AI Builder</p>
    <p class="sub">業界怎麼跟 AI 一起工作</p>
  </main>
  <p class="by">一日工作坊　·　講師：Sunny（桑尼資料科學）</p>
</body>
</html>
"""


def render(s: dict) -> str:
    head = HEAD.format(n=s["n"], title=s["title"])
    notes = f"<!-- notes: {s['notes']} -->\n" if s["notes"] else ""
    if s["slug"] == "cover":
        return head + notes + COVER
    return (head + notes + f'<body data-density="{s["dens"]}">\n  {band(s["seg"])}\n'
            f'  <main class="frame">{s["body"]}</main>\n  {turn(s["turn"])}\n</body>\n</html>\n')


def main() -> None:
    SLIDES.mkdir(exist_ok=True)
    for old in SLIDES.glob("*.html"):
        old.unlink()
    manifest = []
    for s in S:
        name = f"{s['n']:02d}-{s['slug']}.html"
        (SLIDES / name).write_text(render(s), encoding="utf-8")
        tag = f"・{s['turn'][0]}" if s["turn"] else ""
        manifest.append(f'    {{ file: "slides/{name}", label: "P{s["n"]:02d} {s["title"]}（{s["dens"]}{tag}）" }},')
    idx = ROOT / "index.html"
    html = idx.read_text(encoding="utf-8")
    html = re.sub(r"window\.DECK_MANIFEST = \[.*?\];",
                  "window.DECK_MANIFEST = [\n" + "\n".join(manifest) + "\n  ];", html, flags=re.S)
    idx.write_text(html, encoding="utf-8")
    dens = {d: sum(1 for s in S if s["dens"] == d) for d in ("D1", "D2", "D3", "D4")}
    print(f"{len(S)} slides, density {dens}, turns {sum(1 for s in S if s['turn'])}")


if __name__ == "__main__":
    main()
