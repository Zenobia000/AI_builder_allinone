# -*- coding: utf-8 -*-
"""Day 2｜把你的 Skill 變成產品 — 兩版共用一支腳本

用法：
    python build_day2.py dsh "../Day2_方向一_DeepSeek.pptx"
    python build_day2.py cc  "../Day2_方向二_ClaudeCode.pptx"

兩版頁碼一致（57 頁）。相同的頁只寫一次；不同的頁用 pick(dsh版, cc版) 或 if DSH 分支。
"""
import sys
from deck_lib import *

TRACK = sys.argv[1] if len(sys.argv) > 1 else "cc"
assert TRACK in ("dsh", "cc"), "第一個參數必須是 dsh 或 cc"
DSH = TRACK == "dsh"
OUT = sys.argv[2] if len(sys.argv) > 2 else f"Day2_{TRACK}.pptx"

def pick(dsh, cc):
    return dsh if DSH else cc

TOOL     = pick("DeepSeek Harness", "Claude Code")
BR       = pick("workshop-2026-dsh", "workshop-2026-cc")
SK       = pick(".agents/skills", ".claude/skills")
CONTRACT = pick("AGENTS.md", "CLAUDE.md")
REPO     = "SDD-agent-coding-beginner"
DSHCMD   = "npx @deepseek-ai/dsh@<版本> web"

D = Deck()
G = lambda u, k: (k, f"Day 2 · {u} · 第 {k} 關 / 共 {TOTAL_GATES} 關")


def banner(s, text, y, h=1.15, size=26, fill=ACC):
    r = rect(s, LEFT, y, 17.76, h, fill=fill)
    rtf = r.text_frame
    rtf.vertical_anchor = MSO_ANCHOR.MIDDLE
    para(rtf, text, size=size, bold=True, color=WHITE, name=FONTB,
         align=PP_ALIGN.CENTER, first=True, space_after=0)


def note(s, text, y, size=14, color=MUTED):
    b, tf = tb(s, LEFT, y, 17.76, 0.45)
    para(tf, text, size=size, color=color, first=True, space_after=0)


def row_list(s, rows, y0=3.35, pitch=1.32, h=1.12, hi=(), c1=2.9, c2_x=4.2, c2_w=13.0,
             s1=22, s2=17):
    """一列一個項目：左粗體名稱，右說明。hi＝要用重點色的列"""
    for i, (a, b_) in enumerate(rows):
        y = y0 + i * pitch
        on = i in hi
        rect(s, LEFT, y, 17.76, h, fill=ACC_SOFT if on else CARD)
        b, tf = tb(s, LEFT + 0.5, y + (h - 0.5) / 2 - 0.02, c1 + 0.6, 0.55)
        para(tf, a, size=s1, bold=True, color=ACC if on else INK, name=FONTB,
             first=True, space_after=0)
        b, tf = tb(s, LEFT + c2_x, y + (h - 0.45) / 2, c2_w, 0.6)
        para(tf, b_, size=s2, color=INK2, first=True, space_after=0)


# ══════════════════════ 前置 1-4 ══════════════════════
# 1 封面
s = D.page()
b, tf = tb(s, LEFT, 1.15, 10.0, 0.5)
para(tf, "桑尼資料科學 ｜ 最好吸收的 AI 科學", size=16, color=MUTED, first=True, space_after=0)
b, tf = tb(s, 12.6, 1.05, 6.28, 0.5, align=PP_ALIGN.RIGHT)
para(tf, pick("今天繼續用昨天那個工具", "今天全程開著終端機"), size=15, color=MUTED,
     align=PP_ALIGN.RIGHT, first=True, space_after=0)
b, tf = tb(s, LEFT, 3.90, 17.0, 2.6)
para(tf, "把你的 Skill 變成產品", size=62, bold=True, color=INK, name=FONTB,
     first=True, space_after=6, line=1.2)
b, tf = tb(s, LEFT, 6.30, 17.0, 1.0)
para(tf, "Day 2 ｜ 規格驅動開發（SDD）", size=34, bold=True, color=MUTED, name=FONTB,
     first=True, space_after=0)
b, tf = tb(s, LEFT, 7.60, 15.0, 0.6)
rich(tf, [("昨天寫給 AI 用的，", False), ("今天做成給別人用的。", "acc")],
     size=22, first=True, space_after=0)
for i, (k, v) in enumerate([("COURSE:", "AI Builder 兩日工作坊"),
                            ("PRESENTED BY:", "Sunny 桑尼"),
                            ("TOOL:", TOOL)]):
    x = LEFT + i * 3.70
    b, tf = tb(s, x, 9.49, 3.6, 0.3)
    para(tf, k, size=11, color=FAINT, first=True, space_after=0)
    b, tf = tb(s, x, 9.81, 3.6, 0.35)
    para(tf, v, size=14, color=INK2, first=True, space_after=0)

# 2 昨天你做了什麼
s = D.page()
title(s, "昨天你做了什麼")
twocol(s,
       ["你把自己的方法寫成一個 Skill 檔。", "你把它掛到一個會自己跑的代理上。",
        "你替它接上可以碰真實世界的手。", "", "**昨天：把你的方法 → 寫成 Skill（給 AI 用）**"],
       ["你要讓別人寫好的 skill 反過來拷問你。", "你要把你的 Skill 逼成一份規格。",
        "你要把規格交出去，換回一個能點的東西。", "", "@@今天：把你的 Skill → 做成產品（給別人用）"],
       y=3.4, head_l="Day 1 — 讓 AI 替我做事", head_r="Day 2 — 把 Skill 變成產品", size=19)
banner(s, pick("而且今天用的，還是昨天那個工具。", "今天換一個工具——你的 Skill 會跟著走。"), 7.55, h=1.25)
footer(s, "同一個 Skill，兩個方向")

# 3 今日路線
s = D.page()
title(s, "今日路線｜一個 repo，走到底")
b, tf = tb(s, 10.4, 1.80, 8.48, 0.6)
para(tf, "上午把 Skill 逼成規格，下午把規格變成產品", size=20, color=MUTED, first=True, space_after=0)
route = [(pick("換一個工作區", "拉下來"), pick(f"switch 分支\n{DSHCMD[:22]}…", f"git switch\n{BR}"), "U8", "09:10"),
         ("看規範＋帶進 Skill", pick("AGENTS.md\n權限設定", ".claude/\n規則、技能、防線"), "U8", "09:40"),
         ("讓它拷問你", "/grill-with-docs\n/to-spec", "U7", "10:20"),
         ("產出三份文件", "PRD / user_flow / spec\n/to-tickets", "U9", "11:20"),
         (pick("在 dsh 裡做出來", "變成能點的東西"), pick("app/index.html\n→ GitHub Pages", "原型 → 美化 → 部署"), "U10·U11", "13:10"),
         ("交付", "發表 + 作品集", "U12", "15:20")]
cw, gap = 2.66, 0.36
for i, (a, b_, u, t) in enumerate(route):
    x = LEFT + i * (cw + gap)
    hi = i < 2
    rect(s, x, 3.55, cw, 4.6, fill=ACC_SOFT if hi else CARD)
    b, tf = tb(s, x + 0.32, 3.88, cw - 0.64, 0.4)
    rich(tf, [(t, "acc" if hi else False), ("　" + u, False)], size=13,
         color=MUTED, first=True, space_after=0)
    b, tf = tb(s, x + 0.32, 4.55, cw - 0.64, 1.1)
    para(tf, a, size=21, bold=True, color=ACC if hi else INK, name=FONTB,
         first=True, space_after=0, line=1.3)
    b, tf = tb(s, x + 0.32, 5.90, cw - 0.64, 1.9)
    for j, ln in enumerate(b_.split("\n")):
        para(tf, ln, size=13, color=INK2,
             name=MONO if any(k in ln for k in ("/", "git", "npx", ".md", ".")) else FONT,
             first=(j == 0), space_after=4, line=1.4)
    if i < 5:
        b, tf = tb(s, x + cw + 0.02, 5.55, gap - 0.04, 0.4, align=PP_ALIGN.CENTER)
        para(tf, "→", size=19, bold=True, color=MUTED, align=PP_ALIGN.CENTER,
             first=True, space_after=0)
b, tf = tb(s, LEFT, 8.45, 17.76, 0.6)
para(tf, "上午三小時，你不會寫半行程式碼。", size=24, bold=True, color=INK,
     name=FONTB, first=True, space_after=0)
footer(s, "而那三小時，是今天最省時間的三小時")

# 4 開場提問
s = D.page()
bigquote(s, ["我的 Skill 叫（　　　），", "我想把它做成給（　　　）用的東西"], sizes=[42, 42],
         sub="請三位學員唸出昨天的回家作業。講師當場追問：誰？多具體？他現在沒有你的 Skill，怎麼將就？")
footer(s, "我剛剛做的事，等一下有個 skill 會幫你做——而且它比我更不留情面")

# ══════════════════════ CH01 地基 5-12 ══════════════════════
g = G("U8", 8)
# 5 扉頁
s = D.page()
section(s, "01", "地基",
        pick("同一個工具\n換一個工作區", "今天不從空白開始\n從一個有規矩的地方開始"),
        [("01", pick("三行指令\n把工作區準備好", "三行指令\n把工作區準備好")),
         ("02", "main 是空的\n教材在分支上"),
         ("03", "hooksPath 那行不能省\n不然防線等於沒裝")])

# 6
s = D.page(*g)
if DSH:
    title(s, "同一個工具，換一個工作區")
    yy = table(s, ["", "昨天", "今天"],
               [["**工作區**", "my-ai-builder/", f"{REPO}/"],
                ["**裡面有什麼**", "你的一個 Skill", "30 個專業 skill ＋ 規範 ＋ 防線 ＋ 你的 Skill"],
                ["**要學新工具嗎**", "—", "@@不用。昨天學的全部回收"],
                ["**做錯了**", "你自己發現", "@@權限設定與 git hook 會擋下來"]],
               y=3.35, col_w=[4.4, 5.4, 7.96], size=19, row_h=0.95, head_h=0.72)
    b, tf = tb(s, LEFT, yy + 0.55, 17.76, 1.3)
    rich(tf, [("今天只換一件事：", False), ("你在哪個資料夾裡工作。", "acc")],
         size=26, first=True, space_after=10)
    para(tf, "那個資料夾是別人已經整理好的專案——有規矩、有技能、有防線。你把它拉下來、看懂、用它。",
         size=19, color=MUTED, space_after=0)
    footer(s, "工具不變，專案變了")
else:
    title(s, "為什麼今天要開終端機")
    yy = table(s, ["", "昨天：工具", "今天：專案資料夾"],
               [["**你看到的**", "一段回覆", "整個專案的所有檔案"],
                ["**AI 看到的**", "你貼的那一段", "你的規格、你的規範、你的歷史"],
                ["**規則放哪**", "每次重講", "寫在檔案裡，它自己會讀"],
                ["**做錯了**", "你自己發現", "@@hook 會當場擋下來"]],
               y=3.35, col_w=[4.4, 6.68, 6.68], size=19, row_h=0.95, head_h=0.72)
    b, tf = tb(s, LEFT, yy + 0.55, 17.76, 1.3)
    rich(tf, [("最後一行是今天的重點：", False), ("規範不能只靠嘴巴講，要變成檔案。", "acc")],
         size=26, first=True, space_after=10)
    para(tf, "而且今天換一個工具——業界最常用的那個。你昨天寫的 Skill 會跟著走。",
         size=19, color=MUTED, space_after=0)
    footer(s, "工具是你打開它才在；專案是它有結構、有規範、有歷史")

# 7 指令卡
s = D.page(*g)
title(s, "三行指令，把工作區準備好")
if DSH:
    cmdcard(s,
            [("# 課前已在 GitHub fork 講師的 repo，並 clone 自己那份", "d"),
             f"cd {REPO}", "",
             ("# 1. 開一條自己的工作分支", "d"),
             "git switch -c workshop/<你的名字>", "",
             ("# 2. 讓 repo 自帶的防線生效", "d"),
             ("git config core.hooksPath .githooks", "a"), "",
             ("# 3. 在這個資料夾裡啟動 dsh（釘版本）", "d"),
             (DSHCMD, "a")],
            [("Switched to a new branch", ""),
             ("  'workshop/<你的名字>'", ""), "",
             ("dsh web", "a"),
             ("  http://127.0.0.1:3080", "a"), "",
             ("瀏覽器會自動打開", "n")],
            ["提示字元前面出現 workshop/<名字>",
             "core.hooksPath 設定完成",
             "瀏覽器打開了 dsh"],
            stuck="3080 被占用 → 昨天的 dsh 還開著，去那個終端機按 Ctrl + C 關掉再重來。")
else:
    cmdcard(s,
            [("# 課前已在 GitHub fork 講師的 repo，並 clone 自己那份", "d"),
             f"cd {REPO}", "",
             ("# 1. 確認在課程分支（fork 的預設分支就是它）", "d"),
             (f"git switch {BR}", "a"), "",
             ("# 2. 開一條自己的工作分支", "d"),
             "git switch -c workshop/<你的名字>", "",
             ("# 3. 讓 repo 自帶的防線生效", "d"),
             ("git config core.hooksPath .githooks", "a")],
            [(f"Already on '{BR}'", "a"), "",
             ("Switched to a new branch", ""),
             ("  'workshop/<你的名字>'", "")],
            ["提示字元前面出現 workshop/<名字>",
             "資料夾裡看得到 .claude/",
             "core.hooksPath 設定完成"],
            stuck="「我在 Windows，這是完整錯誤訊息：<整段貼上>。請一次只給我一個指令。」")
footer(s, "指令你不用背——但你要知道每一行在做什麼")

# 8 檔案樹
s = D.page(*g)
title(s, "拉下來之後，你會看到這些")
if DSH:
    tree(s,
         [(f"{REPO}/", "a"),
          ("├── AGENTS.md            ← 課程合約", "a"),
          "├── README.md",
          ("├── .agents/", "a"),
          ("│   └── skills/          ← 30 個 skill", "a"),
          "│       ├── grill-with-docs/",
          "│       ├── to-spec/",
          "│       ├── to-tickets/",
          "│       └── ……",
          ("├── .githooks/           ← 擋金鑰進版控", "a"),
          "├── docs/                ← 今天的產出放這裡",
          ("└── app/                 ← 你的產品", "a")],
         [("AGENTS.md 是給 AI 讀的", "dsh 每次開工都會自動讀這份。\n講師已把它寫成本課的合約。"),
          (".agents/skills/ 是今天的主角", "30 個 skill 已經在裡面。\n等一下你的 Skill 也會放進來。"),
          ("docs/ 與 app/ 是今天要填的", "上午填 docs/（PRD、規格），\n下午填 app/（產品本身）。")],
         y=3.25, h=5.45, lw=9.4, size=14)
else:
    tree(s,
         [(f"{REPO}/", "a"),
          ("├── CLAUDE.md            ← 課程合約", "a"),
          "├── README.md            ← 從這裡開始",
          "├── CLAUDE-CODE.md       ← 延伸：元件速成",
          ("├── .claude/             ← 今天的主角", "a"),
          "│   ├── skills/          30 個技能",
          "│   ├── agents/  commands/  rules/",
          "│   ├── hooks/           防線",
          "│   └── settings.json    權限",
          ("├── .githooks/           ← 擋金鑰進版控", "a"),
          "├── docs/                ← 今天的產出放這裡",
          ("└── app/                 ← 你的產品", "a")],
         [("CLAUDE.md 是給 AI 讀的", "Claude Code 每次開工都會自動讀。\n講師已把它寫成本課的合約。"),
          (".claude/ 是今天的主角", "你不用背裡面的東西。\nAI 每次開始工作會自己讀。"),
          ("docs/ 與 app/ 是今天要填的", "上午填 docs/（PRD、規格），\n下午填 app/（產品本身）。")],
         y=3.25, h=5.45, lw=9.4, size=14)
footer(s, "你不是從空白開始，你是從一個有規矩的地方開始")

# 9 main 是空的
s = D.page(*g)
title(s, "第一個坑：main 分支是空的")
rect(s, LEFT, 3.35, 8.55, 4.5, fill=CARD)
b, tf = tb(s, LEFT + 0.5, 3.72, 7.55, 0.6)
para(tf, "✗　clone 上游，沒切分支", size=23, bold=True, color=MUTED, name=FONTB,
     first=True, space_after=0)
term(s, LEFT + 0.5, 4.55, 7.55, 2.9,
     [("$ ls", "d"), "LICENSE", "README.md", "", ("# ……就這樣。沒有教材。", "d")], size=15)
rect(s, 10.33, 3.35, 8.55, 4.5, fill=ACC_SOFT)
b, tf = tb(s, 10.83, 3.72, 7.55, 0.6)
para(tf, "✓　切到課程分支之後", size=23, bold=True, color=ACC, name=FONTB,
     first=True, space_after=0)
term(s, 10.83, 4.55, 7.55, 2.9,
     [(f"$ git switch {BR}", "a"), ("$ ls", "d"),
      f"{CONTRACT}  README.md  app/",
      pick(".agents/  .githooks/  docs/", ".claude/  .githooks/  docs/")], size=15)
b, tf = tb(s, LEFT, 8.15, 17.76, 0.9)
rich(tf, [("main 只是導覽頁，沒有任何教材。", "acc"),
          ("　講師已把 fork 的預設分支設好，課堂上不會踩到——但課後你自己 clone 上游時一定會遇到。", False)],
     size=19, first=True, space_after=0)
footer(s, "記住這一坑，課後就不會整個晚上在找檔案")

# 10 hooksPath
s = D.page(*g)
title(s, "第二個坑：hooksPath 沒生效等於沒裝")
cmdcard(s,
        [("# 確認防線真的生效了", "d"),
         ("git config core.hooksPath", "a"), "",
         ("# 必須印出 .githooks", "d"),
         ("# 印不出任何東西 = 上一步沒跑到", "d"), "",
         ("# 沒生效就補跑一次", "d"),
         "git config core.hooksPath .githooks"],
        [(".githooks", "a"), "", ("← 有印出這行才算過", "n")],
        ["指令有印出 .githooks",
         "印不出來的人，回去補跑上一頁第 2 行"],
        stuck="core.hooksPath 是「每個 clone 各自的設定」——別人設過不等於你設過。",
        y=3.30, h=4.55)
b, tf = tb(s, LEFT, 8.92, 17.76, 0.6)
rich(tf, [("為什麼在意這行：", False),
          ("它是下午要擋你把金鑰 commit 上去的那道防線。", "acc")],
     size=20, first=True, space_after=0)
footer(s, "昨天講的「金鑰不進版控」，今天變成一個會擋下你的程式")

# 11
s = D.page(*g)
if DSH:
    title(s, "選擇工作區")
    steps = [("瀏覽器裡的 dsh", "點左側的\n「選擇工作區」"),
             ("加入這個資料夾", f"選 {REPO}\n——就是剛剛啟動 dsh 的地方"),
             ("選中它", "對話框亮起來\n就可以打字了")]
    cw, gap = 5.72, 0.30
    for i, (a, b_) in enumerate(steps):
        x = LEFT + i * (cw + gap)
        rect(s, x, 3.30, cw, 3.3, fill=ACC_SOFT if i == 2 else CARD)
        b, tf = tb(s, x + 0.45, 3.62, cw - 0.9, 0.5)
        para(tf, f"STEP {i+1}", size=15, bold=True, color=ACC if i == 2 else MUTED,
             name=FONTN, first=True, space_after=0)
        b, tf = tb(s, x + 0.45, 4.28, cw - 0.9, 0.7)
        para(tf, a, size=24, bold=True, color=INK, name=FONTB, first=True, space_after=0)
        b, tf = tb(s, x + 0.45, 5.20, cw - 0.9, 1.3)
        for j, ln in enumerate(b_.split("\n")):
            para(tf, ln, size=16, color=INK2, first=(j == 0), space_after=4, line=1.45)
    b, tf = tb(s, LEFT, 6.95, 17.76, 1.0)
    rich(tf, [("選中工作區之前，對話框是不能打字的。", "acc"),
              ("　這是 dsh 的設計：它一定要知道自己在哪個資料夾工作。", False)],
         size=19, first=True, space_after=0)
    note(s, "備援：dsh 真的起不來 → OpenCode（也讀 .agents/skills/，同一個分支直接能用）；連終端機都裝不起來 → sdd-lite 分支",
         7.95, size=15)
    note(s, "※ 介面位置以講師實機截圖替換", 8.55, size=13, color=FAINT)
    footer(s, "它要先知道自己在哪裡，才會開始工作")
else:
    title(s, "兩條軌，選一條")
    cards(s, [(f"主線：{BR}", ["@@整個 .claude/ harness 都在這裡",
                              "要開終端機，但今天只用四個指令。",
                              "30 個技能已經裝好，不用再下載。",
                              "",
                              "**適合：想看懂 AI 怎麼被規範的人**"]),
              ("備援：sdd-lite 分支", ["**零程式、只要瀏覽器**",
                                  "不用 git、不用終端機。",
                                  "教材是八站的需求定義流程，",
                                  "產出一樣是 PRD / SRS。",
                                  "",
                                  "**適合：終端機真的裝不起來的人**"])],
          y=3.35, h=4.9, x0=LEFT, total_w=17.76, gap=0.6,
          num_style=False, title_size=28, body_size=17)
    note(s, "兩條軌的產出是一樣的三份文件。下午的原型與部署完全共用。", 8.50, size=19)
    footer(s, "流程不能省，工具可以換")

# 12 實作卡 U8-a
s = D.page(*g)
if DSH:
    practice(s, "U8-a", "把工作區準備好", 18,
             [("開自己的分支", "3 min"),
              ("git config core.hooksPath .githooks ＋ 驗證", "3 min"),
              ("在 repo 資料夾啟動 dsh（釘版本）→ 選擇工作區", "8 min"),
              ("在新工作區說「你好」——金鑰昨天就存好了", "4 min")],
             ["提示字元顯示 workshop/<你的名字>",
              "core.hooksPath 印出 .githooks",
              "dsh 的工作區是這個 repo",
              "AI 有回應"],
             "① 照 CER 卡整段貼給 AI　② 舉手找助教　③ 備援：OpenCode／sdd-lite",
             note="比昨天快：不用裝新工具、不用設金鑰。省下的時間留給下一段。")
else:
    practice(s, "U8-a", "把工作區準備好", 18,
             [(f"確認在 {BR} ＋ 開自己的分支", "7 min"),
              ("git config core.hooksPath .githooks", "2 min"),
              ("驗證：git config core.hooksPath 印出 .githooks", "2 min"),
              ("cc-switch 設昨天那組金鑰，Claude Code 裡說「你好」", "7 min")],
             ["提示字元顯示 workshop/<你的名字>",
              "core.hooksPath 印出 .githooks",
              "看得到 .claude/ 資料夾",
              "AI 有回應"],
             "① 照 CER 卡整段貼給 AI　② 舉手找助教　③ 切 sdd-lite 備援軌")
footer(s, "18 分鐘之內全班要在同一個起點上")

# ══════════════════════ CH02 規範 13-24 ══════════════════════
# 13 扉頁
s = D.page()
section(s, "02", "規範",
        pick("昨天你在白板上寫紅線\n今天你看它怎麼變成設定", "昨天你在白板上寫紅線\n今天你看它怎麼變成程式"),
        [("01", f"{CONTRACT}\n每次開始都會讀的合約"),
         ("02", pick("權限設定\n沙箱與審批", "settings.json\n它不准碰的東西")),
         ("03", pick("git hook\n設定是底線，hook 是最後一道", "hooks\n提示詞是建議，hook 才是防線"))])

# 14
s = D.page(*g)
if DSH:
    title(s, "專案裡的四個關鍵位置")
    cards(s, [("AGENTS.md", ["**課程合約**", "",
                             "每次開工都會讀。", "講規矩，永遠適用。"]),
              (".agents/skills/", ["**技能**", "",
                                  "30 個 SDD skill，", "等一下放進你的 Skill。"]),
              (".githooks/", ["**git 層的防線**", "",
                             "擋金鑰進版控。", "擋人，也擋 AI。"]),
              ("docs/ ＋ app/", ["**工單與產品**", "",
                                "docs/ 放規格，", "app/ 放產品。"])],
          y=3.40, h=4.3, num_style=True, title_size=21, body_size=16)
    b, tf = tb(s, LEFT, 8.05, 17.76, 0.9)
    rich(tf, [("還有一個不在檔案裡的：", False),
              ("dsh 的權限設定——等一下兩頁會講。", "acc")],
         size=20, first=True, space_after=0)
    footer(s, "你不用背這些。AI 每次開始工作會自己讀")
else:
    title(s, ".claude/ 七個資料夾")
    tree(s,
         [("CLAUDE.md", "a"), "    每次 session 常駐的課程合約", "",
          (".claude/", "a"),
          "├── rules/          開發規範",
          "├── skills/         30 個可載入的技能",
          "├── agents/         專門任務的子代理",
          "├── commands/       自訂斜線指令",
          ("├── hooks/          事件閘門（會擋你）", "a"),
          ("└── settings.json   權限：能碰什麼", "a"), "",
          (".githooks/         git 層的防線", "a")],
         [("你叫它才來 vs 它自己判斷", "commands 是你打 / 叫出來的。\nskills 多半是 AI 自己判斷要不要載入\n——跟昨天 description 決定觸發是同一件事。"),
          ("rules 與 CLAUDE.md 是「規矩」", "永遠適用，每次都讀。\n合約歸合約。"),
          ("hooks 與 settings 是「防線」", "規矩是講給它聽的，\n防線是它違反時會被擋下來的。")],
         y=3.25, h=5.45, lw=9.4, size=15)
    footer(s, "你不用背這些。AI 每次開始工作會自己讀")

# 15 課程合約（兩版內容相同，檔名不同）
s = D.page(*g)
title(s, f"{CONTRACT}｜課程合約")
codepanel(s,
          [(f"# {CONTRACT}", "d"),
           ("# 工作坊專案：把你的 Skill 做成產品", "a"), "",
           "## 指令優先序",
           "1. 使用者當下的明確指示 — 最高",
           "2. 已載入的 skill",
           "3. 本檔",
           "4. 預設系統行為 — 最低", "",
           "## 產品的核心邏輯",
           (f"照 {SK}/<你的skill>/SKILL.md", "a"),
           ("的方法做，不要另外發明一套。", "a"), "",
           "## 絕對不要做",
           ("- 不要把任何金鑰寫進 app/", "a"),
           "- 一次做一張票"],
          [("你講的話最大", "AI 不會因為檔案裡寫了什麼，\n就擴大你交代的範圍。\n**這是安全設計，不是限制。**"),
           ("這一段把 Day1 和 Day2 接起來", "@@AI 做產品時，會回頭讀你昨天寫的 Skill。\n它不是在猜你要什麼，是照你的方法做。"),
           ("合約 vs 工單", f"{CONTRACT} 是長期合約，講規矩。\ndocs/ 是這次的工單，講要做什麼。")],
          y=3.25, h=5.5, lw=8.9, size=14)
footer(s, f"講師已用這份課程合約，取代教材 repo 原本的 {pick('CLAUDE.md', 'CLAUDE.md')}")

# 16 紅線②
s = D.page(*g)
if DSH:
    title(s, "權限設定之一：沙箱")
    b, tf = tb(s, 10.4, 1.80, 8.48, 0.6)
    para(tf, "→ 紅線 ②　權限收斂", size=20, bold=True, color=ACC, name=FONTB, first=True, space_after=0)
    row_list(s, [("read-only", "只能看，不能改任何東西（dsh 的安全預設）"),
                 ("workspace-write", "只能改「工作區這個資料夾」裡的東西　← 今天選這個"),
                 ("danger-full-access", "整台電腦都能動")],
             y0=3.40, pitch=1.36, h=1.14, hi=(1,), c1=4.2, c2_x=5.4, c2_w=11.9, s1=21, s2=17)
    banner(s, "昨天白板上寫「只給它一個資料夾」——就是 workspace-write 這一個選項。", 7.70, size=22)
    note(s, "※ 介面位置以講師實機截圖替換", 9.00, size=13, color=FAINT)
    footer(s, "昨天的白板第二條，今天是一個選單", rules=False)
else:
    title(s, "settings.json｜它不准碰的東西")
    codepanel(s,
              [("\"permissions\": {", ""),
               "  \"allow\": [",
               "    \"Bash(git status:*)\",",
               "    \"Bash(git diff:*)\",",
               "    \"Bash(git log:*)\"",
               "  ],",
               ("  \"deny\": [", "a"),
               ("    \"Read(./.env)\",", "a"),
               ("    \"Read(./**/*.pem)\",", "a"),
               ("    \"Read(./**/id_rsa*)\",", "a"),
               ("    \"Read(./secrets/**)\"", "a"),
               ("  ]", "a"),
               "}"],
              [("allow：不用每次問你", "唯讀的 git 指令直接放行。\n不然你會被問到崩潰。"),
               ("deny：它讀都讀不到", ".env、私鑰、secrets 資料夾。\n**不是「請它不要讀」，是它讀不到。**"),
               ("這就是紅線 ②：權限收斂", "@@昨天講「只給它一個資料夾」\n今天你看到那句話寫成 JSON 長什麼樣。")],
              y=3.25, h=5.5, lw=8.9, size=15)
    footer(s, "昨天的白板第二條，今天是這五行")

# 17 紅線①
s = D.page(*g)
if DSH:
    title(s, "權限設定之二：審批")
    b, tf = tb(s, 10.4, 1.80, 8.48, 0.6)
    para(tf, "→ 紅線 ①　不可逆的事不無條件交出去", size=20, bold=True, color=ACC, name=FONTB,
         first=True, space_after=0)
    row_list(s, [("ask", "需要審批的操作，介面會先跳出來問你　← 今天選這個"),
                 ("never", "不問，直接做")],
             y0=3.45, pitch=1.46, h=1.22, hi=(0,), c1=2.4, c2_x=3.6, c2_w=13.7, s1=24, s2=18)
    rect(s, LEFT, 6.55, 17.76, 1.20, fill=CARD)
    b, tf = tb(s, LEFT + 0.5, 6.78, 16.8, 0.9)
    rich(tf, [("跳出來問你的時候：", "acc"),
              ("看清楚它要做什麼、動哪個檔案，再按同意。按之前不懂，就先問它「這一步會改到什麼？」", False)],
         size=17, first=True, space_after=0, line=1.45)
    banner(s, "選 ask，然後看清楚再按——這就是「不可逆的事，一定要你自己按」。", 8.05, size=22)
    footer(s, "昨天的白板第一條，今天是一個選項加一個習慣", rules=False)
else:
    title(s, "hooks｜不可逆的指令會被當場擋下")
    codepanel(s,
              [("# .claude/hooks/guard-bash.py", "d"),
               ("\"\"\"Ask before destructive shell", "d"),
               ("   actions and deny catastrophic", "d"),
               ("   recursive deletes.\"\"\"", "d"), "",
               "# 這些直譯器會把 heredoc 內容",
               "# 當指令執行，內容照樣要掃。",
               "SHELL_INTERPRETERS = {",
               "  \"bash\", \"sh\", \"zsh\",",
               "  \"ksh\", \"dash\", \"eval\", \"source\"",
               "}", "",
               ("def decision(kind, reason):", "a"),
               ("    # permissionDecision:", "a"),
               ("    #   ask / deny", "a")],
              [("它掛在 Bash 之前", "AI 每次要下指令，這支程式先看過。\n危險的：先問你。\n毀滅性的：直接拒絕。"),
               ("連 heredoc 都會掃", "把指令藏在多行字串裡也沒用。\n**寫這支的人想過你會怎麼被繞過。**"),
               ("這就是紅線 ①", "@@不可逆的事，不無條件交出去。\n昨天是口頭提醒，今天是一支會攔你的程式。")],
              y=3.25, h=5.5, lw=8.9, size=14)
    footer(s, "提示詞是建議，hook 才是防線")

# 18 .githooks（共用）
s = D.page(*g)
title(s, ".githooks｜金鑰進不了版控")
codepanel(s,
          [("#!/usr/bin/env bash", "d"),
           ("# 機械層 secret 閘門：誤提交真實", "d"),
           ("# .env 或明顯 API key 時中止 commit。", "d"),
           ("# 文件規則只能提醒；", "d"),
           ("# Git hook 同時約束人與任何 agent。", "d"), "",
           "case \"$f\" in",
           "  .env|.env.*|*/.env)",
           ("    echo \"🔴 擋下：不要 commit $f\"", "a"),
           ("    echo \"（secret 會外洩）\"", "a"),
           "    fail=1 ;;",
           "  *.pem|id_rsa*|secrets/*)",
           ("    echo \"🔴 擋下：私鑰或 secrets\"", "a"),
           "    fail=1 ;;",
           "esac"],
          [("注意那句註解", "「文件規則只能提醒；\nGit hook 同時約束人與任何 agent。」\n**這句話是今天整章的主旨。**"),
           ("它擋的是你，也是 AI", "不管是你手滑，還是 AI 自作主張，\n同一道閘門。跟你用哪個工具無關。"),
           ("這就是紅線 ③", "@@產出一定要驗收。\n只是這次「驗收」是自動的。")],
          y=3.25, h=5.5, lw=8.9, size=14)
footer(s, "所以剛剛那行 core.hooksPath 不能省")

# 19 三條紅線 → 設定／程式
s = D.page(*g)
title(s, pick("昨天的三條紅線，今天變成設定", "昨天的三條紅線，今天變成程式"))
rows3 = pick(
    [("① 不可逆的事\n不無條件交出去", "審批 ask", "需要審批的操作先跳出來問你，看清楚再按"),
     ("② 權限收斂", "沙箱 workspace-write", "只能改工作區資料夾裡的東西"),
     ("③ 產出一定要驗收", ".githooks/pre-commit", "金鑰、私鑰、secrets 進不了版控——擋人也擋 AI")],
    [("① 不可逆的事\n不無條件交出去", ".claude/hooks/guard-bash.py", "AI 下指令前先攔截，危險的問你、毀滅性的直接拒絕"),
     ("② 權限收斂", ".claude/settings.json → deny", ".env、*.pem、id_rsa、secrets/ 讀都讀不到"),
     ("③ 產出一定要驗收", ".githooks/pre-commit", "金鑰、私鑰、secrets 進不了版控——擋人也擋 AI")])
for i, (a, f, d_) in enumerate(rows3):
    y = 3.35 + i * 1.62
    rect(s, LEFT, y, 17.76, 1.38, fill=ACC_SOFT if i == 0 else CARD)
    b, tf = tb(s, LEFT + 0.5, y + 0.24, 4.6, 1.0)
    for j, ln in enumerate(a.split("\n")):
        para(tf, ln, size=20, bold=True, color=ACC if i == 0 else INK, name=FONTB,
             first=(j == 0), space_after=2, line=1.3)
    b, tf = tb(s, LEFT + 5.5, y + 0.45, 6.2, 0.5)
    para(tf, f, size=16, color=INK2, name=MONO, first=True, space_after=0)
    b, tf = tb(s, LEFT + 12.1, y + 0.40, 5.2, 0.9)
    para(tf, d_, size=15, color=MUTED, first=True, space_after=0, line=1.4)
banner(s, pick("提示詞是建議，設定才是防線。", "提示詞是建議，hook 才是防線。"), 8.30, size=30)
footer(s, "這一頁請停 3 分鐘——它是兩天之間最重要的一個扣環", rules=False)

# 20 skills
s = D.page(*g)
title(s, f"{SK}/｜30 個技能，今天只用四個")
tree(s,
     [(f"{SK}/", "a"),
      ("├── grilling/          ← 訪談基元", "a"),
      ("├── grill-with-docs/   ← 你打這個", "a"),
      ("├── to-spec/           ← 產 PRD", "a"),
      ("├── to-tickets/        ← 切任務", "a"),
      ("├── workflow/          ← 卡住時問它", "a"),
      "├── implement/",
      "├── tdd/",
      "├── code-review/",
      "├── security-review/",
      "├── domain-modeling/",
      "├── handoff/",
      ("└── …… 共 30 個", "d")],
     [("已經在 repo 裡了", "@@今天不需要下載任何東西。\nclone 下來就有——現場網路擋不住你。"),
      ("今天只碰五個", "其餘的是課後路線圖。\n知道它們存在就好。"),
      ("每個 skill 就是一個 SKILL.md", "跟昨天你自己寫的那個檔案\n同一種格式。")],
     y=3.25, h=5.45, lw=9.4, size=15)
footer(s, "昨天你寫一個，今天你有三十個")

# 21 frontmatter
s = D.page(*g)
title(s, "有些你叫它才來，有些你叫不動")
codepanel(s,
          [(f"# {SK}/grilling/SKILL.md", "d"),
           "name: grilling",
           "description: 深度訪談一個計畫、需求",
           "  或決策……",
           ("user-invocable: false", "a"),
           "", "",
           (f"# {SK}/grill-with-docs/SKILL.md", "d"),
           "name: grill-with-docs",
           "description: 以一次一題的深度訪談",
           "  釐清工程需求……",
           ("disable-model-invocation: true", "a"),
           "argument-hint: \"要釐清的功能或決策\""],
          [("grilling：你打不出來", "**user-invocable: false**\n它是給其他 skill 呼叫的訪談基元。\n打 / 找不到它。"),
           ("grill-with-docs：這個才是你打的", "@@這是今天上午的主角。\n它拷問你，同時幫你維護名詞表與決策紀錄。"),
           pick(("跟 Claude Code 讀的是同一組欄位", "DeepSeek Harness 讀的就是這兩個欄位，\n名字一字不差。\n**這就是「開放標準」的證據。**"),
                ("為什麼要知道這件事", "網路文章叫你打 /grill-me，\n在這個 repo 裡會找不到。\n**看 frontmatter，不要憑印象。**"))],
          y=3.25, h=5.5, lw=8.9, size=14)
footer(s, "frontmatter 那兩行，決定它是不是你叫得動的")

# 22 斜線清單
s = D.page(*g)
title(s, "打一個斜線，你會看到這些")
term(s, LEFT, 3.30, 9.0, 5.3,
     [("> /", "a"), "",
      ("/grill-with-docs", "a"), "    拷問需求，維護名詞表",
      ("/to-spec", "a"), "         把討論整理成 PRD",
      ("/to-tickets", "a"), "      切成可獨立完成的任務",
      ("/workflow", "a"), "        我現在該用哪一個？", "",
      ("/implement   /handoff", "d"),
      ("/triage      /wayfinder", "d"),
      ("/setup-project", "d")],
     size=15, title=f"在 {TOOL} 對話框打一個斜線")
notes = [("上面四個是今天的主線", "順序就是今天上午的流程：\n拷問 → 產 PRD → 切任務。"),
         ("/workflow 是你的自助路由", "@@卡住不知道下一步時打它。\n它會看你的 repo 現況，推薦一條路。"),
         ("下面那些是課後路線圖", "今天不碰。知道它們在那裡就好。")]
for i, (a, b_) in enumerate(notes):
    y = 3.30 + i * 1.82
    rect(s, 10.68, y, 8.2, 1.58, fill=ACC_SOFT if i == 1 else CARD)
    b, tf = tb(s, 11.08, y + 0.24, 7.4, 0.5)
    para(tf, a, size=19, bold=True, color=ACC if i == 1 else INK, name=FONTB,
         first=True, space_after=0)
    b, tf = tb(s, 11.08, y + 0.82, 7.4, 0.7)
    for j, ln in enumerate(b_.split("\n")):
        mark(tf, ln, size=15, first=(j == 0), space_after=2, line=1.4)
footer(s, "打不出來的人現在舉手——下一節整段做不了")

# 23 ⊕ 把你昨天的 Skill 帶進來
s = D.page(*g)
title(s, "把你昨天的 Skill 帶進來")
cmdcard(s,
        [("# 在專案資料夾裡", "d"),
         f"cd {REPO}", "",
         ("# 把昨天的 Skill 整個資料夾複製進來", "d"),
         pick("# 從 .agents/skills 到 .agents/skills", "# 從 .agents/skills 到 .claude/skills"),
         ("cp -r ../my-ai-builder/.agents/skills/<你的skill> \\", "a"),
         (f"      {SK}/", "a")],
        [("> /", ""),
         ("  grill-with-docs", ""),
         ("  to-spec", ""),
         ("  to-tickets", ""),
         ("  <你的skill>     ← 在這裡", "a")],
        ["清單裡看得到你的 Skill 名字",
         "它是 <名字>/SKILL.md 這種資料夾",
         pick("不用重啟就出現（dsh 會自動發現）", "沒出現就重開一次 Claude Code")],
        stuck="PowerShell 用 Copy-Item -Recurse；或直接在檔案總管把資料夾拖過去，一樣。",
        y=3.20, h=4.85)
b, tf = tb(s, LEFT, 9.05, 17.76, 0.5)
rich(tf, [(pick("連資料夾名都一樣——", "資料夾名換了，檔案一個字都沒改——"), False),
          ("因為你昨天寫的，就是一份開放標準的技能說明書。", "acc")],
     size=18, first=True, space_after=0)
footer(s, "它跟 30 個專業 skill 並排坐在一起", rules=False)

# 24 實作卡 U8-b
s = D.page(*g)
if DSH:
    practice(s, "U8-b", "設好防線，帶進你的 Skill", 17,
             [("會話權限切到 workspace-write ＋ ask", "4 min"),
              ("打一個 /，確認看得到 grill-with-docs", "3 min"),
              ("把 Day1 的 Skill 複製進 .agents/skills/，打 / 看到它", "5 min"),
              ("請 AI 讀完 AGENTS.md，用自己的話複述這個專案", "5 min")],
             ["權限設定正確",
              "斜線指令出得來",
              "自己的 Skill 出現在清單裡",
              "AI 複述得對"],
             "① 工作區選錯資料夾　② Skill 不是 <名字>/SKILL.md　③ 還在 main 分支",
             note="最後一步是驗收：AI 複述得對 = 你的文件夠清楚；複述錯 = 現在就修。")
else:
    practice(s, "U8-b", "驗證 harness，帶進你的 Skill", 17,
             [("打開 .claude/settings.json，找出 deny 那五行", "4 min"),
              ("打一個 /，確認看得到 grill-with-docs", "4 min"),
              ("把 Day1 的 Skill 複製進 .claude/skills/，打 / 看到它", "4 min"),
              ("請 AI 讀完 CLAUDE.md，用自己的話複述這個專案", "5 min")],
             ["找得到 deny 清單",
              "斜線指令出得來",
              "自己的 Skill 出現在清單裡",
              "AI 複述得對"],
             "① 斜線出不來 → 確認在課程分支　② Skill 不是 <名字>/SKILL.md　③ 舉手找助教",
             note="最後一步是驗收：AI 複述得對 = 你的文件夠清楚；複述錯 = 現在就修。")
footer(s, "這一關不過，上午就沒了")

# ══════════════════════ CH03 拷問 25-35（兩版共用）══════════════════════
g = G("U7", 9)
# 25 扉頁
s = D.page()
section(s, "03", "拷問",
        "自己問自己，多數人會放水\n所以找一個不會放水的來問",
        [("01", "你給的是願望\n不是規格"),
         ("02", "/grill-with-docs\n一次只問一題"),
         ("03", "答不出來的\n就是你的漏洞")])

# 26 願望 vs 規格
s = D.page(*g)
title(s, "為什麼 AI 做出來的不是你要的")
rect(s, LEFT, 3.35, 8.55, 4.7, fill=CARD)
b, tf = tb(s, LEFT + 0.5, 3.72, 7.55, 0.6)
para(tf, "✗　願望", size=23, bold=True, color=MUTED, name=FONTB, first=True, space_after=0)
b, tf = tb(s, LEFT + 0.5, 4.55, 7.55, 1.2)
para(tf, "「幫我把我的筆記 Skill 做成網站」", size=21, color=INK2, first=True, space_after=0, line=1.45)
b, tf = tb(s, LEFT + 0.5, 6.05, 7.55, 1.7)
para(tf, "→ AI 產出一坨你沒想過的東西：", size=16, color=MUTED, first=True, space_after=6)
for ln in ["登入註冊、分享功能、深色模式…", "就是沒有你真正要的那個流程。"]:
    para(tf, "　" + ln, size=16, color=MUTED, space_after=4)
rect(s, 10.33, 3.35, 8.55, 4.7, fill=ACC_SOFT)
b, tf = tb(s, 10.83, 3.72, 7.55, 0.6)
para(tf, "✓　規格", size=23, bold=True, color=ACC, name=FONTB, first=True, space_after=0)
b, tf = tb(s, 10.83, 4.55, 7.55, 2.6)
para(tf, "「單頁網頁。學弟妹貼上筆記，按一個按鈕，"
         "照我的 Skill 組出一段複習講義提示詞，可以一鍵複製。"
         "不需登入，不呼叫任何 AI。」",
     size=19, color=INK2, first=True, space_after=0, line=1.5)
b, tf = tb(s, LEFT, 8.30, 17.76, 0.7)
rich(tf, [("AI 不會讀心。", False), ("它只會把模糊的地方自己填滿——填的通常不是你要的。", "acc")],
     size=22, first=True, space_after=0)
footer(s, "差別不在字數，在於有沒有把邊界講死")

# 27 四階漏斗
s = D.page(*g)
title(s, "四階漏斗 ↔ 你要打的四個指令")
stages = [("問題定義", "誰會用你的 Skill？\n什麼情境？\n他現在怎麼將就？", "/grill-with-docs"),
          ("需求擬定", "範圍到哪？\n名詞怎麼定義？\n哪些不做？", "/grill-with-docs"),
          ("產品設計", "長什麼樣？\n怎麼用？", "/to-spec"),
          ("功能模組切分", "拆成幾塊？\n怎麼驗收？", "/to-tickets")]
cw, gap = 4.14, 0.42
for i, (a, q, cmd) in enumerate(stages):
    x = LEFT + i * (cw + gap)
    rect(s, x, 3.40, cw, 3.55, fill=CARD)
    b, tf = tb(s, x + 0.4, 3.75, cw - 0.8, 0.6)
    para(tf, a, size=23, bold=True, color=INK, name=FONTB, first=True, space_after=0)
    b, tf = tb(s, x + 0.4, 4.60, cw - 0.8, 2.1)
    for j, ln in enumerate(q.split("\n")):
        para(tf, ln, size=16, color=INK2, first=(j == 0), space_after=5, line=1.4)
    rect(s, x, 7.15, cw, 0.82, fill=ACC)
    b, tf = tb(s, x, 7.36, cw, 0.4, align=PP_ALIGN.CENTER)
    para(tf, cmd, size=16, bold=True, color=WHITE, name=MONO,
         align=PP_ALIGN.CENTER, first=True, space_after=0)
    if i < 3:
        b, tf = tb(s, x + cw + 0.02, 5.00, gap - 0.04, 0.4, align=PP_ALIGN.CENTER)
        para(tf, "→", size=20, bold=True, color=MUTED, align=PP_ALIGN.CENTER,
             first=True, space_after=0)
note(s, "每一階都在消除一種不確定性。文件只是那個動作的殘留物。", 8.35, size=20)
footer(s, "上午三小時，就是把這四格填完")

# 28 /grill-with-docs
s = D.page(*g)
title(s, "打這一行，然後閉嘴回答")
cmdcard(s,
        [(f"# 在 {TOOL} 對話框裡打", "d"),
         ("/grill-with-docs", "a"), "",
         ("# 接著貼上你的回家作業那句話", "d"),
         "我有一個 Skill 叫 study-note-digest，",
         "它能把上課筆記整理成複習講義。",
         "我想把它做成給同系學弟妹用的網頁。", "",
         ("# 然後它開始問。一次一題。", "d")],
        [("> 第 1 題　你說的「講義」", "a"),
         ("  是條列重點、段落摘要，", ""),
         ("  還是含考題的完整版？", ""), "",
         ("  推薦答案：條列重點＋三題考題", "n"),
         ("  理由：跟你的 Skill 輸出一致", "n"),
         ("  會翻盤的條件：學弟妹要的", "n"),
         ("  其實是考前速讀版", "n")],
        ["它開始一次問一題",
         "每題都附推薦答案與理由",
         "你有回答，不是按 Enter 跳過"],
        stuck=pick("打不出 /grill-with-docs → 確認工作區選的是這個 repo，不是昨天的 my-ai-builder。",
                   "打不出 /grill-with-docs → 你可能還在 main 分支，回去確認課程分支。"))
footer(s, "起點是你的 Skill，不是一個憑空的點子")

# 29 七件事
s = D.page(*g)
title(s, "它會逼你回答這七件事")
asks = [("範圍界定", "你到底做到哪裡？邊界在哪？"),
        ("名詞定義", "你說的「講義」是條列、段落，還是表格？"),
        ("資料從哪來", "使用者貼上？上傳檔案？"),
        ("成功指標", "怎麼算做成了？講一個可以被檢查的標準。"),
        ("失敗怎麼辦", "輸入太短、格式不對、空白的時候呢？"),
        ("狀態流轉", "東西從 A 狀態到 B 狀態，中間發生什麼？"),
        ("哪些不做", "明確的 out-of-scope。")]
for i, (a, b_) in enumerate(asks):
    y = 3.30 + i * 0.78
    rect(s, LEFT, y, 17.76, 0.66, fill=ACC_SOFT if i in (1, 6) else CARD)
    b, tf = tb(s, LEFT + 0.5, y + 0.14, 4.0, 0.45)
    para(tf, a, size=19, bold=True, color=ACC if i in (1, 6) else INK, name=FONTB,
         first=True, space_after=0)
    b, tf = tb(s, LEFT + 5.0, y + 0.16, 12.2, 0.45)
    para(tf, b_, size=17, color=INK2, first=True, space_after=0)
b, tf = tb(s, LEFT, 8.95, 17.76, 0.6)
rich(tf, [("它的產出不是文章，是", False), ("一份你必須拍板的決策清單。", "acc")],
     size=21, first=True, space_after=0)
footer(s, "而且它會把名詞寫進 domain glossary，之後全程共用同一組詞", rules=False)

# 30 三條規矩
s = D.page(*g)
bigquote(s, ["不准說「都可以」", "不准說「以後再說」", "答不出來的，就是你的漏洞"],
         sizes=[42, 42, 48])
b, tf = tb(s, LEFT, 8.30, 17.76, 0.8)
para(tf, "「都可以」的意思是你還沒想。「以後再說」——今天下午就要做，沒有以後。",
     size=18, color=MUTED, align=PP_ALIGN.CENTER, first=True, space_after=0)
footer(s, "愣住是好事。那一刻你才發現你以為你想清楚了")

# 31 Demo
s = D.page(*g)
title(s, "Demo｜講師實跑一輪")
rect(s, LEFT, 3.30, 11.2, 5.3, fill=CARD)
b, tf = tb(s, LEFT + 0.6, 3.75, 10.0, 4.4)
para(tf, "〔此處放講師課前錄的實跑影片／截圖連環〕", size=22, bold=True,
     color=MUTED, name=FONTB, first=True, space_after=16)
for ln in ["・它問了幾題", "・每題花多久", "・學生愣住的是哪一題",
           "・最後產出的決策清單長什麼樣"]:
    para(tf, ln, size=18, color=INK2, space_after=9)
rect(s, 12.72, 3.30, 6.16, 5.3, fill=ACC_SOFT)
b, tf = tb(s, 13.12, 3.75, 5.36, 4.4)
para(tf, "講師必做", size=20, bold=True, color=ACC, name=FONTB, first=True, space_after=12)
para(tf, f"開課前在 {TOOL} 裡自己完整跑一次，全程錄影。", size=17, color=INK2, space_after=10, line=1.45)
para(tf, "這一頁的素材，是 Day2 上午的全部價值所在。", size=17, bold=True,
     color=INK, space_after=10, line=1.45)
para(tf, "順便記錄它問了幾題、花多久——用來校準這一節給多少時間。",
     size=17, color=MUTED, space_after=0, line=1.45)
footer(s, "素材 C3-2：/grill-with-docs 實跑錄影")

# 32 /to-spec
s = D.page(*g)
title(s, "拷問完，讓它整理成 PRD")
cmdcard(s,
        [("# 拷問結束後，同一個對話直接打", "d"),
         ("/to-spec", "a"), "",
         ("# 它會把整段討論合成一份 PRD", "d"),
         ("# 存到 docs/ 底下", "d"), "",
         ("# ⚠ 它只用「已經談過的東西」", "d"),
         ("#   沒談到的會標成 open question", "d"),
         ("#   不會自己補成決定", "d")],
        [("已寫入 docs/PRD.md", "a"), "",
         ("## 背景", ""), ("## 目標使用者", ""), ("## 核心問題", ""),
         ("## 功能清單", ""), ("## 不做什麼", "a"), ("## 成功標準", ""),
         ("## Open questions", "a")],
        ["docs/PRD.md 檔案存在",
         "六個段落齊全",
         "「不做什麼」至少三條"],
        stuck="它標了 open question 表示你剛剛沒回答。回去補，不要讓它猜。")
footer(s, "產出的是初稿，不是聖旨——沒有經過你修改的 PRD，不是你的 PRD")

# 33 不做什麼
s = D.page(*g)
title(s, "「不做什麼」比「要做什麼」更重要")
note(s, "今天下午只有三小時。現場示範砍一份 PRD：", 3.30, size=20)
cuts = ["登入註冊", "後台管理", "多人協作", "通知推播", "深色模式",
        "「以後可能會用到」的一切"]
for i, c in enumerate(cuts):
    y = 4.20 + i * 0.72
    rect(s, LEFT, y, 8.4, 0.60, fill=CARD)
    b, tf = tb(s, LEFT + 0.45, y + 0.13, 7.5, 0.4)
    para(tf, "✗　" + c, size=18, color=MUTED, first=True, space_after=0)
rect(s, 10.33, 4.20, 8.55, 4.32, fill=ACC_SOFT)
b, tf = tb(s, 10.83, 4.60, 7.55, 0.6)
para(tf, "只留一條主線", size=26, bold=True, color=ACC, name=FONTB, first=True, space_after=0)
b, tf = tb(s, 10.83, 5.55, 7.55, 2.6)
for j, ln in enumerate(["貼上筆記", "→ 照你的 Skill 產生結果", "→ 一鍵複製", "→ 完成"]):
    para(tf, ln, size=20, bold=(j == 0), color=INK if j == 0 else INK2,
         first=(j == 0), space_after=10, line=1.4)
b, tf = tb(s, LEFT, 8.85, 17.76, 0.6)
para(tf, "走得完就贏了。", size=26, bold=True, color=INK, name=FONTB,
     first=True, space_after=0)
footer(s, "一天的專案，砍到只剩一條主線")

# 34 ⊕ 你的產品裡，AI 在哪裡？
s = D.page(*g)
title(s, "你的產品裡，AI 在哪裡？")
b, tf = tb(s, 10.4, 1.80, 8.48, 0.6)
para(tf, "PRD 階段就要決定", size=20, color=MUTED, first=True, space_after=0)
types = [("A｜提示詞產生器", "網頁收集輸入 → 套進你的 Skill 指示 → 組出完整提示詞 → 一鍵複製，貼到任何 AI",
          "不需要金鑰", "基礎軌首選"),
         ("B｜規則型工具", "你的 Skill 的方法能寫成固定規則：計算、排序、分類、檢查清單",
          "不需要金鑰", "Skill 偏邏輯的人"),
         ("C｜平台內建 AI", "用原型平台自己的 AI 功能，金鑰屬於你自己的平台帳號",
          "用你自己的", "挑戰軌")]
cw, gap = 5.72, 0.30
for i, (a, d_, k, fit_) in enumerate(types):
    x = LEFT + i * (cw + gap)
    rect(s, x, 3.30, cw, 4.10, fill=ACC_SOFT if i == 0 else CARD)
    b, tf = tb(s, x + 0.42, 3.62, cw - 0.84, 0.6)
    para(tf, a, size=23, bold=True, color=ACC if i == 0 else INK, name=FONTB,
         first=True, space_after=0)
    b, tf = tb(s, x + 0.42, 4.42, cw - 0.84, 1.8)
    para(tf, d_, size=16, color=INK2, first=True, space_after=0, line=1.5)
    b, tf = tb(s, x + 0.42, 6.38, cw - 0.84, 0.9)
    rich(tf, [("金鑰：", False), (k, "acc" if i < 2 else True)], size=15, first=True, space_after=4)
    para(tf, "適合：" + fit_, size=15, color=MUTED, space_after=0)
banner(s, "紅線：課程金鑰絕對不能放進產品。部署出去等於公開；課後回收，產品就壞。", 7.70, size=21)
note(s, pick("今天下午在 dsh 裡直接做產品，建議選 A——一個 app/index.html 就能完成，雙擊就能打開。",
             "基礎軌建議直接選 A。A 型不是退而求其次：把好用的 Skill 包成「填幾格就拿到專業提示詞」，是很真實的產品。"),
     9.00, size=15)
footer(s, "A 型把你昨天學的「講清楚才拿得到」，交到使用者手上", rules=False)

# 35 實作卡 U7
s = D.page(*g)
practice(s, "U7", "被拷問，然後產出 PRD", 38,
         [("打 /grill-with-docs，貼上「我的 Skill 叫…想做成…」", "5 min"),
          ("認真回答每一題", "20 min"),
          ("/to-spec 產出 docs/PRD.md", "7 min"),
          ("人工修改 ＋ 兩人互審", "6 min")],
         ["docs/PRD.md 存在，六段齊全",
          "「不做什麼」至少三條",
          "寫明產品型態（A／B／C）",
          "對方能複述你要做什麼"],
         "① Skill 不適合做產品 → 當成功能，或跟隔壁交換 Skill　② 斜線出不來 → 人工版 15 題　③ 舉手")
pending(s, "H", "拷問時間現行 20 min。講師實測 /grill-with-docs 的題數與耗時後，可能要加到 30 min（從 U9-1 借）。")
footer(s, "這 20 分鐘是今天最有價值的 20 分鐘", rules=False)

# ══════════════════════ CH04 切分 36-42（兩版共用）══════════════════════
g = G("U9", 10)
# 36 扉頁
s = D.page()
section(s, "04", "切分",
        "一個模組\n＝ 一個可以獨立驗收的東西",
        [("01", "User Flow\n使用者實際會走的路"),
         ("02", "/to-tickets\n切成垂直切片"),
         ("03", "讓 AI 反過來審你\n實作層的拷問")])

# 37 User Flow
s = D.page(*g)
title(s, "User Flow｜用文字畫，因為 AI 讀得懂")
term(s, LEFT, 3.30, 9.6, 5.4,
     [("```mermaid", "d"),
      "flowchart TD",
      "    A[打開網頁] --> B[貼上筆記]",
      "    B --> C{內容夠長?}",
      ("    C -->|否| B", "a"),
      "    C -->|是| D[照 Skill 產生提示詞]",
      "    D --> E[一鍵複製]",
      ("```", "d")],
     size=15, title="docs/user_flow.md")
notes = [("畫的時候問三件事", "第一個畫面看到什麼？\n使用者第一個動作是什麼？\n**哪裡會出錯？**"),
         ("菱形就是「會出錯的地方」", "@@C{內容夠長?} 那個菱形\n是整張圖最重要的一格。\n沒有它，AI 會假設使用者永遠填對。"),
         ("你不用會畫圖", "叫 AI 依 PRD 產一張，\n你只負責看對不對、改哪裡不對。")]
for i, (a, b_) in enumerate(notes):
    y = 3.30 + i * 1.86
    rect(s, 11.16, y, 7.72, 1.62, fill=ACC_SOFT if i == 1 else CARD)
    b, tf = tb(s, 11.56, y + 0.24, 6.92, 0.5)
    para(tf, a, size=19, bold=True, color=ACC if i == 1 else INK, name=FONTB,
         first=True, space_after=0)
    b, tf = tb(s, 11.56, y + 0.84, 6.92, 0.72)
    ls = b_.split("\n")
    ns = fit(len(ls), 0.72, 15, line=1.4, gap_pt=2)
    for j, ln in enumerate(ls):
        mark(tf, ln, size=ns, first=(j == 0), space_after=2, line=1.4)
footer(s, "不是畫架構圖，是回答「一個人從進來到達成目的，按了什麼」")

# 38 /to-tickets
s = D.page(*g)
title(s, "把 PRD 切成可以一次做完的任務")
cmdcard(s,
        [("# 同一個對話，接著打", "d"),
         ("/to-tickets", "a"), "",
         ("# 它會切成「垂直切片」", "d"),
         ("# 每一片都是從畫面到結果", "d"),
         ("# 完整的一小條", "d"), "",
         ("# 跑完自己看一遍：", "d"),
         ("#   太細 → 合併", "d"),
         ("#   太粗 → 再拆", "d")],
        [("TICKET-001  貼上筆記", "a"),
         ("  驗收：少於 300 字會提示", ""), "",
         ("TICKET-002  產生提示詞", "a"),
         ("  blocked by: TICKET-001", ""),
         ("  驗收：輸出含 Skill 四段式", ""), "",
         ("TICKET-003  一鍵複製", "a")],
        ["每張票都能單獨驗收",
         "相依關係標出來了",
         "寫進 docs/spec.md"],
        stuck=pick("下午是一張票一張票在 dsh 裡做出來的——票切得好，下午就順。",
                   "切太細會一直切換 context。三到五張票，今天下午做得完。"))
footer(s, "AI 一次做四個模組，錯了你不知道錯在哪")

# 39 垂直切
s = D.page(*g)
title(s, "垂直切，不要水平切")
rect(s, LEFT, 3.35, 8.55, 4.5, fill=CARD)
b, tf = tb(s, LEFT + 0.5, 3.72, 7.55, 0.6)
para(tf, "✗　水平切", size=23, bold=True, color=MUTED, name=FONTB, first=True, space_after=0)
b, tf = tb(s, LEFT + 0.5, 4.60, 7.55, 2.9)
for j, ln in enumerate(["先做完全部畫面", "↓", "再做完全部邏輯", "↓", "最後才知道能不能用"]):
    para(tf, ln, size=19, color=INK2, first=(j == 0), space_after=7, line=1.35)
rect(s, 10.33, 3.35, 8.55, 4.5, fill=ACC_SOFT)
b, tf = tb(s, 10.83, 3.72, 7.55, 0.6)
para(tf, "✓　垂直切", size=23, bold=True, color=ACC, name=FONTB, first=True, space_after=0)
b, tf = tb(s, 10.83, 4.60, 7.55, 2.9)
for j, ln in enumerate(["TICKET-001 從輸入到結果整條做完", "↓ 驗收過了", "TICKET-002 整條做完",
                        "↓ 驗收過了", "每一步都知道自己站在哪"]):
    para(tf, ln, size=19, bold=(j == 4), color=INK if j == 4 else INK2,
         first=(j == 0), space_after=7, line=1.35)
b, tf = tb(s, LEFT, 8.20, 17.76, 0.7)
rich(tf, [("水平切的問題不是慢，是", False), ("你到最後一刻才知道方向錯了。", "acc")],
     size=22, first=True, space_after=0)
footer(s, "每一片都是從畫面到結果完整的一小條")

# 40 規格書五件事
s = D.page(*g)
title(s, "規格書：每個模組寫五件事")
five = [("輸入", "使用者給什麼？格式是什麼？"),
        ("處理", f"照 {SK}/<你的skill>/SKILL.md 的方法——你的 Skill 就是核心規格"),
        ("輸出", "吐出什麼？長什麼樣？"),
        ("邊界狀況", "使用者亂來的時候怎麼辦——空白、太短、貼錯東西"),
        ("驗收條件", "怎麼算做對了？寫成一句可以被檢查的話")]
for i, (a, b_) in enumerate(five):
    y = 3.35 + i * 1.02
    hi = i in (1, 3, 4)
    rect(s, LEFT, y, 17.76, 0.88, fill=ACC_SOFT if hi else CARD)
    b, tf = tb(s, LEFT + 0.5, y + 0.22, 3.2, 0.5)
    para(tf, a, size=22, bold=True, color=ACC if hi else INK, name=FONTB,
         first=True, space_after=0)
    b, tf = tb(s, LEFT + 4.2, y + 0.26, 13.0, 0.5)
    para(tf, b_, size=17, color=INK2, name=MONO if i == 1 else FONT, first=True, space_after=0)
b, tf = tb(s, LEFT, 8.65, 17.76, 0.7)
rich(tf, [("「處理」你不用重寫——AI 讀得到你的 Skill。", False),
          ("「驗收條件」空著是還沒寫完，不是之後再補。", "acc")],
     size=20, first=True, space_after=0)
footer(s, "沒有驗收條件的規格，等於沒有規格")

# 41 實作卡 U9-1
s = D.page(*g)
practice(s, "U9-1", "流程與模組切分", 25,
         [("請 AI 依 PRD 產 Mermaid 主線流程圖，你只負責改", "8 min"),
          ("跑 /to-tickets 切模組，人工調整後寫進 spec.md", "12 min"),
          ("自我檢查：每個模組都能單獨驗收嗎", "5 min")],
         ["docs/user_flow.md 存在",
          "docs/spec.md 草稿存在",
          "每張票都寫得出驗收條件"],
         "① 切太細就合併　② 切太粗就再拆　③ 三到五張票，今天下午做得完")
footer(s, "你不用會畫圖，你要會看圖對不對")

# 42 U9-2
s = D.page(*g)
title(s, "U9-2｜讓 AI 反過來審你")
term(s, LEFT, 3.30, 11.4, 3.5,
     ["你要照這份規格實作。", "",
      ("在開始之前，列出所有你不確定、", "a"),
      ("需要我決定的地方，", "a"),
      ("一次列 5 個最重要的。", "a"), "",
      ("不要自己猜。", "a")],
     size=19, title="把 spec.md 丟給 AI，然後下這個提示")
rect(s, 12.96, 3.30, 5.92, 3.5, fill=CARD)
b, tf = tb(s, 13.36, 3.68, 5.12, 2.8)
para(tf, "它會問出你沒想到的", size=19, bold=True, color=INK, name=FONTB,
     first=True, space_after=10)
for ln in ["筆記很長要不要截斷？", "按鈕按兩次怎麼辦？", "複製失敗要提示嗎？", "手機要能用嗎？"]:
    para(tf, "・" + ln, size=16, color=INK2, space_after=6)
banner(s, "先把爭議吵完，再開始做。", 7.15, size=28)
b, tf = tb(s, LEFT, 8.60, 17.76, 0.8)
rich(tf, [("上午在", False), ("需求層", "acc"), ("拷問你，現在在", False),
          ("實作層", "acc"), ("拷問你。同一招用兩次，一次比一次具體。", False)],
     size=20, first=True, space_after=0)
footer(s, "把答案補回 spec.md——這 10 分鐘是全課最關鍵的動作之一")

# ══════════════════════ CH05 交付 43-52 ══════════════════════
g = G("U10", 11)
# 43 扉頁
s = D.page()
section(s, "05", "交付",
        "上午三小時沒寫半行程式碼\n下午你會發現那是最省時間的三小時",
        [("01", pick("在同一個視窗裡\n一張票一張票做出來", "先做原型\n錯的方向做再快也白做")),
         ("02", "醜不是 AI 的錯\n是你沒給美感的規格"),
         ("03", "15:05 一到\n不管好不好看，全部去部署")])

# 44 為什麼先做原型
s = D.page(*g)
title(s, "為什麼先做原型")
cards(s, [("原型要回答的\n只有一個問題", ["@@這樣做出來，真的解決那個人的問題嗎？", "",
                                "所以原型可以醜、可以假資料、\n可以只有一條路走得通。"]),
          ("一次只改一件事", ["一次改五件，壞了你不知道是哪一件。", "",
                        "一張票做完、驗收過，再做下一張。"]),
          ("卡超過 10 分鐘", ["**照 CER 卡整段丟給 AI。**", "",
                         "Context 執行了什麼\nError 完整報錯\nRequest 我期待什麼"])],
      y=3.40, h=4.5, num_style=False, title_size=25, body_size=16)
b, tf = tb(s, LEFT, 8.25, 17.76, 0.8)
para(tf, "產出跟規格不一樣時，先問自己：是它做錯，還是我規格寫得不清楚？",
     size=22, bold=True, color=INK, name=FONTB, first=True, space_after=0)
footer(s, "錯的方向，做得再快也是白做")

# 45
s = D.page(*g)
if DSH:
    title(s, "在同一個視窗裡做出來")
    cmdcard(s,
            [("照 docs/spec.md，在 app/ 做出這個產品。", ""),
             ("核心邏輯照", ""),
             (".agents/skills/<你的skill>/SKILL.md", "a"),
             ("的方法。", ""), "",
             ("先只做 TICKET-001，", "a"),
             ("做完告訴我怎麼打開來看。", "")],
            [("已建立 app/index.html", "a"), "",
             ("在檔案總管雙擊它", "n"),
             ("→ 瀏覽器打開", "n"),
             ("→ 看到輸入框", "n")],
            ["app/index.html 雙擊能開",
             "TICKET-001 驗收過了"],
            stuck="打不開或畫面怪怪的 → 截圖貼給它，照 CER 卡問：「我做了什麼、看到什麼、期待什麼」。",
            cmd_title="在 dsh 對話框裡打", exp_title="你應看到", y=3.20, h=4.85)
    b, tf = tb(s, LEFT, 9.05, 17.76, 0.5)
    rich(tf, [("這一刻就是 vibe coding：", "acc"),
              ("你講一句話，網頁出現在你眼前——而且它是照你的 Skill 做的。", False)],
         size=18, first=True, space_after=0)
    footer(s, "上午用 dsh 寫規格，下午用同一個 dsh 做產品", rules=False)
else:
    title(s, "把 spec.md 貼進平台")
    term(s, LEFT, 3.30, 9.8, 5.3,
         [("# 不用裝環境、不用管伺服器", "d"),
          ("# 開網頁就能做", "d"), "",
          ("1. 建一個新專案", "a"),
          ("2. 把 docs/spec.md 整份貼進去", "a"),
          ("3. 也把你的 SKILL.md 貼進去", "a"),
          ("   當作「核心邏輯說明」", ""), "",
          ("# 然後一次只改一件事", "d"),
          "#   逐項對照規格，改完立刻看"],
         size=16, title="線上 AI 開發平台")
    nts = [("平台差異看這份", "sdd-lite 分支的 docs/PLATFORMS.md\n整理了誰吃長 prompt、\nSystem Instructions 放哪、能否一鍵部署。"),
           ("別忘了你的 Skill", "@@平台讀不到你的 .claude/skills/。\n把 SKILL.md 的內容一起貼進去，\n它才知道核心邏輯要照什麼做。"),
           ("主推一個、備援一個", "講師課前定案，\n現場不要讓學生自己選。")]
    for i, (a, b_) in enumerate(nts):
        y = 3.30 + i * 1.84
        rect(s, 11.36, y, 7.52, 1.6, fill=ACC_SOFT if i == 1 else CARD)
        b, tf = tb(s, 11.76, y + 0.22, 6.72, 0.5)
        para(tf, a, size=19, bold=True, color=ACC if i == 1 else INK, name=FONTB,
             first=True, space_after=0)
        b, tf = tb(s, 11.76, y + 0.80, 6.72, 0.72)
        ls = b_.split("\n")
        ns = fit(len(ls), 0.72, 15, line=1.4, gap_pt=2)
        for j, ln in enumerate(ls):
            mark(tf, ln, size=ns, first=(j == 0), space_after=2, line=1.4)
    pending(s, "-", "主推平台（Replit / Lovable / Bolt / AI Studio）待講師課前定案並實測免費額度。", y=9.00)
    footer(s, "上午那份 spec.md，現在變成輸入", rules=False)

# 46 誠實檢查（共用）
s = D.page(*g)
title(s, "誠實檢查清單")
b, tf = tb(s, 10.4, 1.80, 8.48, 0.6)
para(tf, "貼在牆上。做完每一張票都走一次。", size=20, color=MUTED, first=True, space_after=0)
checks = [("我真的按過每一個按鈕嗎？", "不是看畫面，是真的用滑鼠點下去"),
          ("我輸入亂七八糟的東西，它會怎樣？", "空白、太短、貼錯東西"),
          ("我重新整理頁面，資料還在嗎？", "如果規格說要在"),
          ("我用手機開，看得到嗎？", "等一下要拿手機 demo")]
for i, (a, b_) in enumerate(checks):
    y = 3.40 + i * 1.32
    rect(s, LEFT, y, 17.76, 1.12, fill=CARD if i % 2 == 0 else ACC_SOFT)
    b, tf = tb(s, LEFT + 0.55, y + 0.30, 1.0, 0.5)
    para(tf, "□", size=26, color=ACC, first=True, space_after=0)
    b, tf = tb(s, LEFT + 1.7, y + 0.18, 9.0, 0.6)
    para(tf, a, size=23, bold=True, color=INK, name=FONTB, first=True, space_after=0)
    b, tf = tb(s, LEFT + 11.0, y + 0.28, 6.2, 0.6)
    para(tf, b_, size=16, color=MUTED, first=True, space_after=0)
b, tf = tb(s, LEFT, 8.75, 17.76, 0.6)
rich(tf, [("「它跑起來了」不等於「它對了」。", "acc"),
          ("　這句話昨天早上你聽過一次。", False)],
     size=21, first=True, space_after=0)
footer(s, "醜但能走完流程 > 漂亮但點不動")

# 47 實作卡 U10
s = D.page(*g)
if DSH:
    practice(s, "U10", "在 dsh 裡做出原型", 55,
             [("請 dsh 做 TICKET-001，雙擊 app/index.html 驗收", "15 min"),
              ("一張票一張票往下做，每張都驗收", "25 min"),
              ("走完整條主線，確認真的能用", "10 min"),
              ("把「跟規格不一樣的地方」記回 spec.md", "5 min")],
             ["app/index.html 雙擊能開",
              "主線流程從頭到尾走得完",
              "誠實檢查清單四項都過"],
             "① 卡超過 10 分鐘照 CER 卡問 AI　② 14:00 還沒有畫面 → 助教介入，砍到只剩 TICKET-001",
             note="挑戰軌：用 repo 裡的 /implement 照票實作（會走 TDD 與 code review，比較重）。")
else:
    practice(s, "U10", "做出可以點的原型", 55,
             [("建專案，貼上 spec.md 與你的 SKILL.md 產第一版", "10 min"),
              ("逐項對照規格，一次只改一件事", "25 min"),
              ("走完整條主線，確認真的能用", "15 min"),
              ("把「跟規格不一樣的地方」記回 spec.md", "5 min")],
             ["主線流程從頭到尾走得完",
              "誠實檢查清單四項都過",
              "spec.md 已更新"],
             "① 卡超過 10 分鐘就照 CER 卡問 AI　② 14:00 還沒有畫面 → 助教介入砍功能",
             note="也可以不用平台：在 Claude Code 裡請它照 spec.md 做出 app/index.html——它讀得到你的 Skill。")
footer(s, "上午那三小時的規格，現在開始還你時間")

# 48 很醜怎麼辦（共用）
g = G("U11", 12)
s = D.page(*g)
title(s, "功能有了但很醜，怎麼辦")
b, tf = tb(s, 10.4, 1.80, 8.48, 0.6)
para(tf, "由簡到繁，今天只教第一種", size=20, color=MUTED, first=True, space_after=0)
sols = [("給參考", "貼一張你覺得好看的截圖，\n講風格、下限制。\n\n@@最快，所有人都做得到。", True),
        ("裝設計 skill", "把設計方法論裝進專案。\n\n要下載時間——\n14:00 之後不要裝。", False),
        ("用元件庫", "shadcn/ui 等現成漂亮元件。\n\n會動到專案結構，\n功能穩定後才做。", False)]
cw, gap = 5.72, 0.30
for i, (a, b_, main) in enumerate(sols):
    x = LEFT + i * (cw + gap)
    rect(s, x, 3.40, cw, 4.5, fill=ACC_SOFT if main else CARD)
    b, tf = tb(s, x + 0.45, 3.75, cw - 0.9, 0.5)
    para(tf, "今天做這個" if main else "知道有就好", size=13, bold=True,
         color=ACC if main else FAINT, name=FONTB, first=True, space_after=0)
    b, tf = tb(s, x + 0.45, 4.35, cw - 0.9, 0.7)
    para(tf, a, size=26, bold=True, color=ACC if main else RGBColor(0x8A, 0x82, 0x76),
         name=FONTB, first=True, space_after=0)
    b, tf = tb(s, x + 0.45, 5.30, cw - 0.9, 2.3)
    for j, ln in enumerate(b_.split("\n")):
        mark(tf, ln, size=16, color=INK2 if main else RGBColor(0x8A, 0x82, 0x76),
             first=(j == 0), space_after=4, line=1.45)
b, tf = tb(s, LEFT, 8.25, 17.76, 0.7)
rich(tf, [("醜不是 AI 的錯，", False), ("是你沒給美感的規格。", "acc")],
     size=24, first=True, space_after=0)
footer(s, "你沒說要什麼風格，它就給你預設值")

# 49 美化提示詞（共用）
s = D.page(*g)
title(s, "美化提示詞骨架")
term(s, LEFT, 3.30, 11.4, 4.2,
     ["這個頁面請重做視覺設計。", "",
      "風格：<簡潔專業 / 溫暖手感 / 科技感 / 學術嚴謹>",
      "主色：<顏色或色碼>",
      "字體：系統字即可",
      "必須：手機要能正常顯示", "",
      ("不要改任何功能邏輯，只改樣式。", "a")],
     size=18, title="照這個骨架填，不要自由發揮")
rect(s, 12.96, 3.30, 5.92, 4.2, fill=ACC_SOFT)
b, tf = tb(s, 13.36, 3.70, 5.12, 3.4)
para(tf, "最後那一句是重點", size=20, bold=True, color=ACC, name=FONTB,
     first=True, space_after=12)
para(tf, "不講，它會順手把你的功能改壞。", size=17, color=INK2, space_after=14, line=1.45)
para(tf, "然後你會花 20 分鐘找為什麼按鈕不能按了——而那時候只剩 15 分鐘可以部署。",
     size=17, color=MUTED, space_after=0, line=1.45)
note(s, "三個加分技巧：貼截圖 ／ 給限制（只用兩種顏色、不要圓角、留白多一點）／ 一次只改一處", 7.90, size=19)
footer(s, "「做好看一點」不是規格。「簡潔、兩個顏色、留白多、手機優先」才是")

# 50 hook 擋你一次（共用）
s = D.page(*g)
title(s, "推上去——然後你會被 hook 擋一次")
cmdcard(s,
        [("# 推到你自己的 fork——這就是你的作品集", "d"),
         "git add .",
         "git commit -m \"完成主線流程\"",
         "git push", "",
         ("# 你不用背。跟 AI 說：", "d"),
         ("# 「幫我把改動推上去，commit 訊息你寫」", "d"), "",
         ("# 但如果你手滑 add 到 .env……", "d")],
        [("$ git add .env", ""),
         ("$ git commit -m \"設定\"", ""), "",
         ("🔴 擋下：不要 commit .env", "a"),
         ("（secret 會外洩）。", "a"), "",
         ("commit 中止。", "")],
        ["作品集推上你自己的 fork",
         "沒有任何金鑰進到版控裡"],
        stuck="被擋下來不是壞事——那表示防線在工作。把那個檔案從 staging 拿掉就好。")
footer(s, "昨天講「金鑰不進版控」；今天它真的擋了你一次——這才是你會記得的方式")

# 51
s = D.page(*g)
if DSH:
    title(s, "部署到 GitHub Pages")
    b, tf = tb(s, 10.4, 1.80, 8.48, 0.6)
    para(tf, "網頁操作，不用指令", size=20, color=MUTED, first=True, space_after=0)
    steps = [("New repository", "右上角 +\n名稱例如 note-digest\n選 Public"),
             ("Upload files", "把 app/ 資料夾\n「裡面的」檔案\n拖進去 → Commit"),
             ("Settings → Pages", "Branch 選 main\n資料夾 / (root)\n→ Save"),
             ("等 1–2 分鐘", "網址會是\n<帳號>.github.io\n/note-digest/")]
    cw, gap = 4.14, 0.42
    for i, (a, b_) in enumerate(steps):
        x = LEFT + i * (cw + gap)
        rect(s, x, 3.30, cw, 3.75, fill=ACC_SOFT if i == 3 else CARD)
        b, tf = tb(s, x + 0.40, 3.62, cw - 0.8, 0.5)
        para(tf, f"STEP {i+1}", size=15, bold=True, color=ACC if i == 3 else MUTED,
             name=FONTN, first=True, space_after=0)
        b, tf = tb(s, x + 0.40, 4.22, cw - 0.8, 0.7)
        para(tf, a, size=21, bold=True, color=INK, name=FONTB, first=True, space_after=0)
        b, tf = tb(s, x + 0.40, 5.12, cw - 0.8, 1.8)
        for j, ln in enumerate(b_.split("\n")):
            para(tf, ln, size=15, color=INK2, name=MONO if "." in ln and "/" in ln else FONT,
                 first=(j == 0), space_after=4, line=1.4)
    note(s, "為什麼另開一個 repo：Pages 只能從根目錄或 /docs 部署，而你的 docs/ 已經放了 PRD。另開一個最單純。",
         7.30, size=15)
    banner(s, "15:05 一到，不管好不好看，全部去部署。", 8.00, h=1.05, size=27)
    footer(s, "每年都有人在調顏色，調到沒東西可以發表", rules=False)
else:
    title(s, "上線前 10 分鐘一定要做的四件事")
    last = [("標題和文案改成你的", "不要留 AI 產的預設文字。「My App」不是你的作品。"),
            ("手機開一次", "等一下發表要拿手機 demo。現在不測，等一下才發現就來不及。"),
            ("從頭走一次主線流程", "不是看畫面，是真的從第一步走到最後一步。"),
            ("README.md 寫上網址", "這是什麼、給誰用、網址在哪。三行就好。")]
    for i, (a, b_) in enumerate(last):
        y = 3.40 + i * 1.28
        rect(s, LEFT, y, 17.76, 1.08, fill=ACC_SOFT if i == 1 else CARD)
        b, tf = tb(s, LEFT + 0.55, y + 0.28, 1.0, 0.5)
        para(tf, "□", size=26, color=ACC, first=True, space_after=0)
        b, tf = tb(s, LEFT + 1.7, y + 0.16, 7.4, 0.6)
        para(tf, a, size=23, bold=True, color=INK, name=FONTB, first=True, space_after=0)
        b, tf = tb(s, LEFT + 9.4, y + 0.26, 7.8, 0.7)
        para(tf, b_, size=16, color=MUTED, first=True, space_after=0, line=1.4)
    banner(s, "15:05 一到，不管好不好看，全部去部署。", 8.60, h=1.05, size=27)
    footer(s, "每年都有人在調顏色，調到沒東西可以發表", rules=False)

# 52 實作卡 U11
s = D.page(*g)
if DSH:
    practice(s, "U11", "部署，拿到公開網址", 35,
             [("功能修整 ＋（想美化的人）給參考風格", "12 min"),
              ("commit ＋ push 到自己的 fork（順便被 hook 擋一次）", "8 min"),
              ("GitHub Pages 部署，拿到公開網址", "10 min"),
              ("手機打開、網址寫進 README、貼班級表單", "5 min")],
             ["任何人點開都能用的網址",
              "手機開得起來",
              "產品裡沒有任何課程金鑰",
              "已貼到班級共享表單"],
             "① Pages 卡住 → 直接把 index.html 用助教筆電投影，一樣能發表　② 不要為了部署犧牲發表")
else:
    practice(s, "U11", "部署，拿到公開網址", 35,
             [("作品集 commit ＋ push 到自己的 fork", "8 min"),
              ("功能修整 ＋（想美化的人）給參考風格", "12 min"),
              ("部署，取得公開網址", "10 min"),
              ("手機打開、網址寫回 README、貼班級表單", "5 min")],
             ["任何人點開都能用的網址",
              "手機開得起來",
              "產品裡沒有任何課程金鑰",
              "已貼到班級共享表單"],
             "① 部署卡住 → 改用平台內建分享連結，一樣能展示　② 不要為了部署犧牲發表")
footer(s, "15:05 助教會喊——聽到就停手去部署")

# ══════════════════════ CH06 交付與活下去 53-57 ══════════════════════
g = G("U12", 13)
# 53 發表格式（共用）
s = D.page(*g)
title(s, "發表格式｜每人 3.5 分鐘")
items = [("我的 Skill 做成了給誰用的產品", "30 秒", "講一個具體的人，不是「大學生」"),
         ("Demo", "90 秒", "直接開網址，不要放簡報"),
         ("我卡在哪、怎麼解的", "60 秒", "卡關的過程比成果更有價值"),
         ("拷問時問我的哪一題，\n是我原本完全沒想到的？", "30 秒", "這一題逼你回看上午那三小時")]
for i, (a, t, b_) in enumerate(items):
    y = 3.35 + i * 1.42
    hi = (i == 3)
    rect(s, LEFT, y, 17.76, 1.20, fill=ACC_SOFT if hi else CARD)
    b, tf = tb(s, LEFT + 0.5, y + 0.30, 0.9, 0.5)
    para(tf, "0" + str(i + 1), size=19, bold=True, color=ACC if hi else MUTED,
         name=FONTN, first=True, space_after=0)
    b, tf = tb(s, LEFT + 1.7, y + 0.18, 8.2, 0.9)
    for j, ln in enumerate(a.split("\n")):
        para(tf, ln, size=22, bold=True, color=ACC if hi else INK, name=FONTB,
             first=(j == 0), space_after=2, line=1.3)
    b, tf = tb(s, LEFT + 10.2, y + 0.33, 1.4, 0.5)
    para(tf, t, size=17, bold=True, color=MUTED, first=True, space_after=0)
    b, tf = tb(s, LEFT + 11.9, y + 0.35, 5.3, 0.6)
    para(tf, b_, size=16, color=MUTED, first=True, space_after=0, line=1.4)
note(s, "多數人會發現：當時最卡的那個問題，就是下午最省時間的地方。", 9.00, size=20)
footer(s, "第四題是這個工作坊最想留下的體悟", rules=False)

# 54 作品集
s = D.page(*g)
title(s, "這個資料夾就是你的履歷")
tree(s,
     [("你的 fork（workshop/<你的名字>）", "a"),
      f"├── {CONTRACT}",
      (f"├── {SK}/<你的skill>/", "a"),
      ("│     ↑ Day1 寫的，Day2 用上了", "a"),
      ("├── docs/", "a"),
      "│   ├── PRD.md        被拷問出來的",
      "│   ├── user_flow.md  使用者流程",
      "│   └── spec.md       功能規格書",
      ("├── app/              你的產品", "a"),
      "└── README.md         含公開網址", "",
      ("外加：一個運作中的 Agent（Day 1）", "d")],
     [("七項全部打勾", "少一項就補一項。\n今天不補，回家就不會補了。"),
      ("面試時你不是說「我會用 AI」", "@@你是打開這個資料夾：\n我寫了一個 Skill，\n然後用一套工程流程把它做成產品。"),
      ("連結放進履歷", pick("fork 的網址 ＋ GitHub Pages 的網址，\n兩個都放。", "fork 的網址 ＋ 產品的網址，\n兩個都放。"))],
     y=3.25, h=5.3, lw=9.4, size=16)
footer(s, "沒有作品的課，一週後就忘光了")

# 55 明天開始你用什麼
s = D.page(*g)
title(s, "明天開始，你用什麼")
b, tf = tb(s, 10.4, 1.80, 8.48, 0.6)
para(tf, "講師金鑰今天回收", size=20, color=MUTED, first=True, space_after=0)
opts = pick(
    [("繼續用同一個 dsh", "設定頁換成你自己的 DeepSeek 金鑰——很便宜，記得設用量上限", True),
     ("dsh 接免費端點", "「自訂模型 API」可以接任何 OpenAI 相容的端點", False),
     ("OpenCode ＋ 免費模型", "它也讀 .agents/skills/，打開今天這個資料夾就能繼續", False)],
    [("OpenCode ＋ 免費模型", "它同時讀 .claude/skills/ 與 .agents/skills/，打開今天這個 repo 就能繼續", True),
     ("Google AI Plus 學生方案", "2026/12/31 前可領一年（台灣資格請先確認）", False),
     ("自己的金鑰 ＋ cc-switch", "申請一組便宜的金鑰接回 Claude Code，記得設用量上限", False)])
cw, gap = 5.72, 0.30
for i, (a, b_, main) in enumerate(opts):
    x = LEFT + i * (cw + gap)
    rect(s, x, 3.40, cw, 2.75, fill=ACC_SOFT if main else CARD)
    b, tf = tb(s, x + 0.45, 3.75, cw - 0.9, 1.0)
    para(tf, a, size=21, bold=True, color=ACC if main else INK, name=FONTB,
         first=True, space_after=0, line=1.3)
    b, tf = tb(s, x + 0.45, 4.75, cw - 0.9, 1.3)
    para(tf, b_, size=16, color=INK2, first=True, space_after=0, line=1.45)
rect(s, LEFT, 6.45, 17.76, 1.90, fill=CARD)
b, tf = tb(s, LEFT + 0.55, 6.78, 16.66, 1.4)
para(tf, "還有一條：repo 的 progressive-sdd 分支", size=22, bold=True, color=INK,
     name=FONTB, first=True, space_after=8)
para(tf, "今天你走的是入門線。那個分支是同一套方法的進階版——compass、test-blueprint、"
         "uat-cases、writing-hooks。你已經有帳號、有 repo、有一個做過的專案，接著往下走就好。",
     size=17, color=INK2, space_after=0, line=1.45)
pending(s, "I", "金鑰是否延長、要不要教學生自己申請，待與設計課程的老師討論後定稿（見 README.md 的 D-1）。")
footer(s, "沒有這一頁，這門課明天就結束了", rules=False)

# 56 接下來一個月（共用）
s = D.page(*g)
title(s, "接下來一個月")
weeks = [("第 1 週", "把 Day1 的 Agent 用在真實生活裡\n累積 3 個 Skill"),
         ("第 2 週", "挑另一個 Skill\n自己走一次完整的 SDD 流程"),
         ("第 3-4 週", "progressive-sdd 分支\n同一套方法的進階版")]
cw, gap = 5.72, 0.30
for i, (a, b_) in enumerate(weeks):
    x = LEFT + i * (cw + gap)
    rect(s, x, 3.40, cw, 3.0, fill=ACC_SOFT if i == 1 else CARD)
    b, tf = tb(s, x + 0.45, 3.80, cw - 0.9, 0.6)
    para(tf, a, size=24, bold=True, color=ACC if i == 1 else INK, name=FONTB,
         first=True, space_after=0)
    b, tf = tb(s, x + 0.45, 4.75, cw - 0.9, 1.4)
    for j, ln in enumerate(b_.split("\n")):
        para(tf, ln, size=18, color=INK2, first=(j == 0), space_after=6, line=1.45)
b, tf = tb(s, LEFT, 6.95, 17.76, 1.6)
para(tf, "兩天各學到的一件事", size=20, bold=True, color=MUTED, name=FONTB,
     first=True, space_after=12)
rich(tf, [("Day 1：", False), ("你的方法可以變成 AI 的能力。", "acc")], size=24, space_after=8)
rich(tf, [("Day 2：", False), ("AI 可以反過來逼你把事情想清楚。", "acc")], size=24, space_after=0)
footer(s, "工具會換，這兩件事不會")

# 57 Thank you（共用）
s = D.page()
bigquote(s, ["工具兩年就會換一輪", "但「把想法講清楚，然後驗收結果」", "不會過期"],
         sizes=[40, 40, 52])
b, tf = tb(s, LEFT, 8.60, 8.0, 1.4)
para(tf, "CONTACT", size=13, bold=True, color=FAINT, first=True, space_after=8)
for ln in ["sunne.commercial@gmail.com", "@datasunnie　｜　https://sunnydatascience.com/"]:
    para(tf, ln, size=16, color=INK2, space_after=5)
b, tf = tb(s, 12.0, 8.60, 6.88, 1.4, align=PP_ALIGN.RIGHT)
para(tf, "課後問卷 ／ 學員交流群 ／ 作品牆", size=16, color=MUTED,
     align=PP_ALIGN.RIGHT, first=True, space_after=6)
para(tf, "〔QR code 置於此〕", size=14, color=FAINT, align=PP_ALIGN.RIGHT, space_after=0)
footer(s, "Thank you", rules=False)

D.save(OUT)
print(f"Day2 [{TRACK}] done:", D.n, "slides →", OUT)
