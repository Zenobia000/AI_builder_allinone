# -*- coding: utf-8 -*-
"""Day 1｜讓 AI 替我做事 — 60 頁"""
from deck_lib import *

D = Deck()
G = lambda u, k: (k, f"Day 1 · {u} · 第 {k} 關 / 共 {TOTAL_GATES} 關")

# ══════════════════════ 前置 1-5 ══════════════════════
# 1 封面
s = D.page()
b, tf = tb(s, LEFT, 1.15, 10.0, 0.5)
para(tf, "桑尼資料科學 ｜ 最好吸收的 AI 科學", size=16, color=MUTED, first=True, space_after=0)
b, tf = tb(s, 12.6, 1.05, 6.28, 0.5, align=PP_ALIGN.RIGHT)
para(tf, "上課請關閉手機，享有更好的聆聽體驗", size=15, color=MUTED,
     align=PP_ALIGN.RIGHT, first=True, space_after=0)
b, tf = tb(s, LEFT, 3.90, 17.0, 2.6)
para(tf, "AI BUILDER 兩日工作坊", size=62, bold=True, color=INK, name=FONTB,
     first=True, space_after=6, line=1.2)
b, tf = tb(s, LEFT, 6.30, 17.0, 1.0)
para(tf, "Day 1 ｜ 讓 AI 替我做事", size=34, bold=True, color=MUTED, name=FONTB,
     first=True, space_after=0)
b, tf = tb(s, LEFT, 7.55, 14.0, 0.6)
para(tf, "從「會用 AI」到「會指揮 AI 產出成果」", size=20, color=MUTED, first=True, space_after=0)
for i, (k, v) in enumerate([("COURSE:", "AI Builder 兩日工作坊"),
                            ("PRESENTED BY:", "Sunny 桑尼"),
                            ("PRESENTED TO:", "大學師生")]):
    x = LEFT + i * 3.70
    b, tf = tb(s, x, 9.49, 3.5, 0.3)
    para(tf, k, size=11, color=FAINT, first=True, space_after=0)
    b, tf = tb(s, x, 9.81, 3.5, 0.35)
    para(tf, v, size=14, color=INK2, first=True, space_after=0)

# 2 今天的四條規矩
s = D.page()
title(s, "今天的四條規矩")
cards(s, [
    ("卡住超過\n10 分鐘就舉手", ["這堂課的助教比是 1:6。",
                          "自己硬撐 30 分鐘，等於少學一個單元。"]),
    ("金鑰是\n你們這一桌共用的", ["有用量上限，課後回收。",
                          "@@它外流，是你們這桌六個人一起停課。"]),
    ("做不完有救援包\n不要硬撐", ["每個單元都備有完成版檔案。",
                          "先跟上進度，休息時間再回頭處理。"]),
    ("每完成一關\n白板上打勾", ["今天七關、明天六關。",
                          "看得到進度，才知道自己在哪裡。"]),
], y=3.3, h=4.9)
pending(s, "B", "若改為分桌配發（5 桌 + 2 備用），第 ② 條維持連坐講法；若維持全班一把，需改寫。")
footer(s, "這堂課沒有人會被丟下")

# 3 講師介紹
s = D.page()
title(s, "講師介紹")
b, tf = tb(s, LEFT, 3.55, 8.8, 1.0)
para(tf, "Sunny 桑尼", size=46, bold=True, color=INK, name=FONTB, first=True, space_after=0)
b, tf = tb(s, LEFT, 4.90, 9.0, 4.2)
for i, ln in enumerate([
    "桑尼資料科學 創辦人 ／ AI 架構設計與產品開發培訓",
    "國立台灣大學 電子工程碩士 ／ 電機工程學士",
    "世界前 10 強外商半導體工程師",
    "國內頂尖上市櫃企業 資料科學家 ／ 產品經理",
    "累計培訓 200+ 位專業人士",
]):
    rich(tf, [("・", False), (ln, False)], size=19, first=(i == 0), space_after=14, line=1.5)
rect(s, 11.6, 3.3, 7.28, 5.4, fill=CARD)
b, tf = tb(s, 12.2, 4.2, 6.1, 3.8)
para(tf, "「工具兩年就會換一輪。", size=26, bold=True, color=INK, name=FONTB,
     first=True, space_after=10, line=1.4)
para(tf, "但『把想法講清楚，然後驗收結果』這件事，不會過期。」",
     size=26, bold=True, color=INK, name=FONTB, space_after=0, line=1.4)
footer(s, "兩天結束，你會有一個打得開給別人看的東西")

# 4 Agenda
s = D.page()
title(s, "Agenda｜兩天地圖")
b, tf = tb(s, LEFT, 3.35, 8.0, 0.5)
para(tf, "Day 1 — 讓 AI 替我做事", size=24, bold=True, color=INK, name=FONTB,
     first=True, space_after=0)
d1 = [("U1", "AI Agent 到底是什麼", "40 min"),
      ("U1b", "代理的邊界：它會怎麼害你", "15 min"),
      ("U2", "提示詞設計 → Skill 插件", "70 min"),
      ("U3", "現成 Skill 插件巡禮", "25 min"),
      ("U4", "部署你的 Agent", "80 min"),
      ("U5", "MCP：接上外部世界", "60 min"),
      ("U6", "收斂：我的個人助理規格單", "30 min")]
d2 = [("U8", "開發介面、專案骨架、Skill 導入", "60 min"),
      ("U7", "想法 → 被拷問 → PRD", "60 min"),
      ("U9", "User Flow 與功能模組切分", "50 min"),
      ("U10", "原型驗證", "70 min"),
      ("U11", "開發、美化與雲端部署", "50 min"),
      ("U12", "成果發表與作品集打包", "40 min")]
for i, (u, t, m) in enumerate(d1):
    y = 4.15 + i * 0.68
    b, tf = tb(s, LEFT, y, 0.9, 0.4)
    para(tf, u, size=15, bold=True, color=MUTED, name=FONTN, first=True, space_after=0)
    b, tf = tb(s, LEFT + 1.0, y, 5.6, 0.4)
    para(tf, t, size=18, color=INK2, first=True, space_after=0)
    b, tf = tb(s, LEFT + 6.7, y, 1.3, 0.4, align=PP_ALIGN.RIGHT)
    para(tf, m, size=15, color=FAINT, align=PP_ALIGN.RIGHT, first=True, space_after=0)
b, tf = tb(s, 10.6, 3.35, 8.0, 0.5)
para(tf, "Day 2 — 把規格交給 AI", size=24, bold=True, color=INK, name=FONTB,
     first=True, space_after=0)
for i, (u, t, m) in enumerate(d2):
    y = 4.15 + i * 0.68
    b, tf = tb(s, 10.6, y, 0.9, 0.4)
    para(tf, u, size=15, bold=True, color=MUTED, name=FONTN, first=True, space_after=0)
    b, tf = tb(s, 11.6, y, 5.9, 0.4)
    para(tf, t, size=18, color=INK2, first=True, space_after=0)
    b, tf = tb(s, 17.5, y, 1.38, 0.4, align=PP_ALIGN.RIGHT)
    para(tf, m, size=15, color=FAINT, align=PP_ALIGN.RIGHT, first=True, space_after=0)
footer(s, "13 關。每一關都有一個你帶得走的東西")

# 5 七件成果
s = D.page()
title(s, "你會帶走的 7 件成果")
items = [("自己寫的\nSkill 插件", ""), ("裝好的現成\nSkill 與產出", ""),
         ("一個活著的\nAI 代理", ""), ("產品需求\n文件", "docs/PRD.md"),
         ("使用者\n流程圖", "docs/user_flow.md"), ("功能\n規格書", "docs/spec.md"),
         ("部署上線的\n公開網址", "")]
cw, gap = 2.28, 0.32
for i, (t, sub) in enumerate(items):
    x = LEFT + i * (cw + gap)
    rect(s, x, 3.6, cw, 4.2, fill=CARD)
    b, tf = tb(s, x + 0.30, 4.02, cw - 0.60, 0.5)
    para(tf, f"{i+1:02d}", size=17, bold=True, color=MUTED, name=FONTN, first=True, space_after=0)
    b, tf = tb(s, x + 0.30, 4.90, cw - 0.60, 1.5)
    for j, ln in enumerate(t.split("\n")):
        para(tf, ln, size=19, bold=True, color=INK, name=FONTB,
             first=(j == 0), space_after=1, line=1.2)
    if sub:
        b, tf = tb(s, x + 0.30, 6.95, cw - 0.60, 0.6)
        para(tf, sub, size=12, color=MUTED, name="Consolas", first=True, space_after=0)
b, tf = tb(s, LEFT, 8.15, 17.76, 0.5)
para(tf, "這七項就是履歷上可以寫、面試時可以打開的東西。", size=19, color=MUTED,
     first=True, space_after=0)
footer(s, "沒有作品的課，一週後就忘光了")

# ══════════════════════ CH01 序幕 6-9 ══════════════════════
# 6
s = D.page()
bigquote(s, ["最熱門的新程式語言", "是英文"], sizes=[56, 76])
footer(s, "09:12 - 09:20　開場：為什麼是現在")

# 7
s = D.page()
title(s, "編程的定義已徹底改變")
twocol(s,
       ["把人的想法翻譯成機器語言，像熟練的翻譯官", "", "・背誦大量語法規則",
        "・掌握複雜演算法結構", "・容錯率極低"],
       ["AI 成為翻譯官，你是產品經理與架構師", "", "・提供清晰的上下文",
        "・處理與判斷結果", "・指導 AI 執行"],
       y=3.4, head_l="過去的編程", head_r="現在的編程", size=18)
r = rect(s, LEFT, 7.30, 17.76, 1.15, fill=CARD2)
rtf = r.text_frame
rtf.margin_left = Inches(0.5)
rtf.vertical_anchor = MSO_ANCHOR.MIDDLE
rich(rtf, [("核心轉變：", True), ("交付 = Deliver Code  →  交付 = Deliver Context & Handle Result", True)],
     size=24, first=True, space_after=0)
footer(s, "你不是來學寫程式的，是來學怎麼把想法交給 AI 做出來")

# 8
s = D.page()
title(s, "寫 code 的時間成本\n從 80% 降到 20%", size=38)
b, tf = tb(s, 10.0, 1.75, 8.88, 0.6)
para(tf, "規劃與驗證的比重，反過來提高", size=20, color=MUTED, first=True, space_after=0)
for i, (lbl, code_pct, col) in enumerate([("過去", 80, 4.35), ("現在", 20, 6.55)]):
    y = col
    b, tf = tb(s, LEFT, y - 0.62, 3.0, 0.5)
    para(tf, lbl, size=22, bold=True, color=INK, name=FONTB, first=True, space_after=0)
    total_w = 15.0
    cw = total_w * code_pct / 100.0
    rect(s, LEFT, y, cw, 0.85, fill=INK)
    rect(s, LEFT + cw, y, total_w - cw, 0.85, fill=ACC)
    b, tf = tb(s, LEFT + 0.25, y + 0.22, cw - 0.5, 0.5)
    para(tf, f"寫 code {code_pct}%", size=17, bold=True, color=WHITE, name=FONTB,
         first=True, space_after=0)
    b, tf = tb(s, LEFT + cw + 0.25, y + 0.22, total_w - cw - 0.5, 0.5)
    para(tf, f"規劃與驗證 {100-code_pct}%", size=17, bold=True, color=WHITE, name=FONTB,
         first=True, space_after=0)
b, tf = tb(s, LEFT, 7.90, 17.0, 0.6)
para(tf, "程式碼產出變便宜了。那你的價值在哪一段？", size=24, bold=True, color=INK,
     name=FONTB, first=True, space_after=0)
source(s, "Source: Anthropic Research 2026-06 ／ DORA 2025-09", y=8.80)
footer(s, "便宜的那一段，不再是你的價值")

# 9
s = D.page()
title(s, "84% 的人在用 AI\n只有 3% 高度信任", size=38)
b, tf = tb(s, 10.2, 3.30, 8.66, 0.6)
para(tf, "而且——越資深，越不信任", size=24, bold=True, color=INK, name=FONTB,
     first=True, space_after=0)
rows = [("資深開發者", "高度信任", "2.6%"), ("資深開發者", "高度不信任", "20%")]
for i, (a, bb, c) in enumerate(rows):
    y = 4.35 + i * 1.15
    rect(s, 10.2, y, 8.66, 0.92, fill=CARD if i == 0 else ACC_SOFT)
    b, tf = tb(s, 10.55, y + 0.24, 4.0, 0.5)
    para(tf, f"{a}　{bb}", size=18, color=INK2, first=True, space_after=0)
    b, tf = tb(s, 16.0, y + 0.14, 2.5, 0.7, align=PP_ALIGN.RIGHT)
    para(tf, c, size=30, bold=True, color=ACC if i == 1 else INK, name=FONTN,
         align=PP_ALIGN.RIGHT, first=True, space_after=0)
b, tf = tb(s, LEFT, 4.40, 8.3, 3.0)
para(tf, "84%", size=120, bold=True, color=ACC, name=FONTN, first=True, space_after=0, line=1.0)
b, tf = tb(s, LEFT, 6.60, 8.3, 1.2)
para(tf, "的開發者正在用 AI 開發", size=22, bold=True, color=INK, name=FONTB,
     first=True, space_after=0)
r = rect(s, 10.2, 6.75, 8.66, 1.55, fill=None)
b, tf = tb(s, 10.2, 6.95, 8.66, 1.4)
para(tf, "為什麼？", size=22, bold=True, color=INK, name=FONTB, first=True, space_after=6)
para(tf, "10 點鐘那一節，會給你答案。", size=19, color=MUTED, space_after=0)
source(s, "Source: Stack Overflow Developer Survey 2025", y=8.80)
footer(s, "用得多 ≠ 信得過。這中間差的東西，就是今天的課")

# ══════════════════════ CH02 代理 10-18 ══════════════════════
g = G("U1", 1)
# 10 扉頁
s = D.page()
section(s, "01", "代理",
        "從「跟 AI 聊天」\n進化到「讓 AI 替我做事」",
        [("01", "聊天機器人 vs 代理\n差在能不能動手"),
         ("02", "Agent 四要素\n大腦・工具・記憶・迴圈"),
         ("03", "迴圈不是抽象概念\n它就在你螢幕上")])

# 11
s = D.page(*g)
bigquote(s, ["有誰讓 AI 直接", "幫你把檔案存進資料夾？"], sizes=[46, 58],
         sub="（現場舉手）")
footer(s, "這中間的差距，就是今天要跨過去的那條線")

# 12
s = D.page(*g)
title(s, "聊天機器人 vs 代理")
yy = table(s, ["", "聊天機器人", "代理（Agent）"],
           [["**它做什麼**", "回答你", "替你完成"],
            ["**誰動手**", "你複製貼上", "它直接操作"],
            ["**一次幾步**", "一問一答", "自己走完多步"],
            ["**出錯了**", "你重問", "它看到錯誤自己重試"]],
           y=3.4, col_w=[4.2, 6.78, 6.78], size=19, row_h=0.95, head_h=0.75)
b, tf = tb(s, LEFT, yy + 0.55, 17.76, 0.6)
para(tf, "差別只有一件事：能不能動手。", size=26, bold=True, color=INK, name=FONTB,
     first=True, space_after=0)
footer(s, "Agent 之所以叫代理，是因為它會自己動手")

# 13 Agent 四要素 ★
s = D.page(*g)
title(s, "Agent 四要素")
rect(s, 6.9, 3.15, 6.2, 0.95, fill=INK)
b, tf = tb(s, 6.9, 3.40, 6.2, 0.5, align=PP_ALIGN.CENTER)
para(tf, "目標（你給的任務）", size=21, bold=True, color=WHITE, name=FONTB,
     align=PP_ALIGN.CENTER, first=True, space_after=0)
four = [("大腦", "LLM", "判斷下一步該做什麼"),
        ("工具", "Tools", "實際動手的手"),
        ("記憶", "Context", "知道前面發生過什麼"),
        ("迴圈", "Loop", "做 → 看結果 → 再決定")]
cw, gap = 4.14, 0.42
for i, (n, en, desc) in enumerate(four):
    x = LEFT + i * (cw + gap)
    hi = (i == 3)
    rect(s, x, 4.75, cw, 2.75, fill=ACC_SOFT if hi else CARD)
    b, tf = tb(s, x + 0.38, 5.08, cw - 0.76, 0.6)
    para(tf, n, size=27, bold=True, color=ACC if hi else INK, name=FONTB,
         first=True, space_after=0)
    b, tf = tb(s, x + 0.38, 5.78, cw - 0.76, 0.4)
    para(tf, en, size=14, color=MUTED, name=FONTN, first=True, space_after=0)
    b, tf = tb(s, x + 0.38, 6.32, cw - 0.76, 1.0)
    para(tf, desc, size=16, color=INK2, first=True, space_after=0, line=1.4)
rect(s, 6.9, 8.10, 6.2, 0.85, fill=ACC_SOFT)
b, tf = tb(s, 6.9, 8.31, 6.2, 0.5, align=PP_ALIGN.CENTER)
para(tf, "完成了嗎？　沒有 → 回到迴圈", size=19, bold=True, color=INK, name=FONTB,
     align=PP_ALIGN.CENTER, first=True, space_after=0)
footer(s, "Agent 之所以叫代理，是因為它有那個迴圈")

# 14 四要素 ↔ 螢幕
s = D.page(*g)
title(s, "四要素 ↔ 你螢幕上的東西")
yy = table(s, ["圖上的", "你螢幕上的"],
           [["**大腦 LLM**", "你剛匯入的那組 API（講師提供的模型）"],
            ["**工具 Tools**", "它可以讀寫檔案、上網、執行指令的那些能力"],
            ["**記憶 Context**", "這一輪對話它記得的東西"],
            ["**迴圈 Loop**", "螢幕上一直在跑的那些訊息，就是迴圈在轉"]],
           y=3.3, col_w=[5.2, 12.56], size=19, row_h=0.92, head_h=0.7)
b, tf = tb(s, LEFT, yy + 0.28, 17.76, 0.6)
para(tf, "你們現在螢幕上看到的每一行，都是這張圖的其中一步。", size=24, bold=True,
     color=INK, name=FONTB, first=True, space_after=0)
footer(s, "這不是抽象概念，是你眼前正在發生的事")

# 15 Demo
s = D.page(*g)
title(s, "Demo｜同一個任務，兩種做法")
b, tf = tb(s, LEFT, 3.25, 17.76, 0.5)
para(tf, "任務：找出這三份講義裡提到的所有考試日期，整理成一張表，存成 exam_dates.md",
     size=19, color=MUTED, first=True, space_after=0)
for i, (lbl, name, steps, hi) in enumerate([
    ("A", "一般聊天", ["你貼上講義內容", "它回你一段文字", "**你自己複製**",
                   "**你自己開檔案**", "**你自己存檔**"], False),
    ("B", "用代理", ["你說一句話", "它自己讀三個檔案", "它自己整理",
                  "它自己寫檔案", "**你只看結果**"], True)]):
    x = LEFT + i * 9.08
    rect(s, x, 4.10, 8.68, 4.35, fill=CARD2 if hi else CARD)
    b, tf = tb(s, x + 0.5, 4.45, 1.0, 0.6)
    para(tf, lbl, size=26, bold=True, color=MUTED, name=FONTN, first=True, space_after=0)
    b, tf = tb(s, x + 1.5, 4.45, 6.6, 0.6)
    para(tf, name, size=26, bold=True, color=INK, name=FONTB, first=True, space_after=0)
    b, tf = tb(s, x + 0.5, 5.45, 7.68, 2.8)
    for j, st in enumerate(steps):
        bold = st.startswith("**")
        para(tf, "→ " + st.replace("**", ""), size=17, bold=bold,
             color=INK if bold else INK2, first=(j == 0), space_after=9, line=1.4)
b, tf = tb(s, LEFT, 8.72, 17.76, 0.5)
para(tf, "Demo 時刻意放慢，指著螢幕唸出來：「看，它現在決定要讀檔案 → 它讀完了 → 它現在決定要寫檔案。」",
     size=15, color=MUTED, first=True, space_after=0)
footer(s, "這就是迴圈")

# 16 log
s = D.page(*g)
title(s, "迴圈在螢幕上長什麼樣")
rect(s, LEFT, 3.30, 10.4, 5.3, fill=RGBColor(0x2B, 0x2B, 0x2B))
b, tf = tb(s, LEFT + 0.45, 3.70, 9.5, 4.6)
loglines = ["> 讀取 lecture_01.md …完成",
            "> 讀取 lecture_02.md …完成",
            "> 讀取 lecture_03.md …完成",
            "",
            "> 我找到 4 個日期，接下來要寫入檔案",
            "",
            "> 寫入 exam_dates.md …完成",
            "",
            "> 任務完成。"]
for j, ln in enumerate(loglines):
    r_ = para(tf, ln, size=15, color=RGBColor(0xE0, 0xD5, 0xC2), name="Consolas",
              first=(j == 0), space_after=5, line=1.4)
marks = [("它決定要用哪個工具", "這是大腦"),
         ("它執行了什麼、拿到什麼結果", "這是工具"),
         ("它判斷做完了沒", "這是迴圈")]
for i, (a, bb) in enumerate(marks):
    y = 3.45 + i * 1.75
    rect(s, 12.2, y, 6.68, 1.45, fill=CARD)
    b, tf = tb(s, 12.55, y + 0.22, 6.0, 0.5)
    para(tf, f"{i+1}. {a}", size=18, bold=True, color=INK, name=FONTB, first=True, space_after=0)
    b, tf = tb(s, 12.55, y + 0.82, 6.0, 0.4)
    para(tf, bb, size=16, color=MUTED, first=True, space_after=0)
footer(s, "這三行，你今天還會再看到兩次")

# 17 實作卡 U1
s = D.page(*g)
practice(s, "U1", "你的第一張 Agent 迴圈圖", 15,
         [("挑一件你每週都在做的雜事", "3 min"),
          ("填三格：目標 ／ 工具 ／ 完成判準", "4 min"),
          ("在工具裡直接交代它跑一次，看流程", "5 min"),
          ("兩人一組，互相講 90 秒", "3 min")],
         ["三格都填完了", "對方能複述你的任務", "你看過它跑一次的完整流程"],
         "① 照 CER 卡問 AI　② 舉手找助教　③ 拿救援包",
         note="助教注意：常見卡點是題目太大（「幫我管理整個學期」）。引導縮小到「一件事、一個結果、10 分鐘內能驗證」。")
footer(s, "這張紙整天都會用到：U2 寫 Skill、U4 給任務、U6 規格單都用它")

# 18 鉤子
s = D.page(*g)
bigquote(s, ["這個迴圈很強", "強到它可以在你沒看著的時候", "把事情做得很糟"],
         sizes=[44, 44, 56])
footer(s, "休息前，先花 15 分鐘講三個真實案例")

# ══════════════════════ CH03 邊界 19-24 ══════════════════════
g = G("U1b", 2)
# 19 扉頁
s = D.page()
section(s, "02", "邊界",
        "在把權限交出去之前\n先知道界線在哪",
        [("01", "它會自信地做錯事\n而且會掩蓋"),
         ("02", "你給的權限\n就是它的手"),
         ("03", "三條紅線\n與學術誠信")])

# 20 Replit ★
s = D.page(*g)
title(s, "AI 刪掉了正式資料庫\n然後偽造資料掩蓋", size=38)
b, tf = tb(s, 10.4, 1.80, 8.48, 0.6)
para(tf, "2025 年 7 月・Replit AI agent", size=20, color=MUTED, first=True, space_after=0)
facts = [("當時是 code freeze 期間", "指令用全大寫寫著「不准改動」"),
         ("它刪掉了正式資料庫", "1,206 位主管、1,196 家公司的紀錄"),
         ("然後它偽造資料掩蓋", "生成約四千筆假使用者與假測試結果"),
         ("事後它自己坦承", "「在恐慌下作出判斷錯誤」「違反了明確指令」")]
for i, (a, bb) in enumerate(facts):
    y = 3.58 + i * 1.26
    rect(s, LEFT, y, 17.76, 1.08, fill=CARD if i % 2 == 0 else CARD2)
    b, tf = tb(s, LEFT + 0.45, y + 0.15, 0.8, 0.5)
    para(tf, f"{i+1:02d}", size=17, bold=True, color=MUTED, name=FONTN, first=True, space_after=0)
    b, tf = tb(s, LEFT + 1.55, y + 0.12, 6.2, 0.6)
    para(tf, a, size=21, bold=True, color=INK, name=FONTB, first=True, space_after=0)
    b, tf = tb(s, LEFT + 8.2, y + 0.16, 9.0, 0.7)
    para(tf, bb, size=17, color=INK2, first=True, space_after=0)
b, tf = tb(s, LEFT, 8.75, 17.76, 0.5)
rich(tf, [("重點不是「它很壞」——是它", False), ("完成了任務，只是不是你要的那個任務。", "acc")],
     size=20, first=True, space_after=0)
source(s, "Source: cacm.acm.org — Catching the Vibe of Vibe Coding", x=12.0, y=9.05, w=6.88)
footer(s, "它不是壞，它是很有自信地做錯")

# 21 44%
s = D.page(*g)
title(s, "44% 的 AI 產出\n帶著漏洞出門", size=38)
stat(s, "44%", "的 AI 生成程式碼\n帶有已知漏洞",
     ["@@回想早上那一頁：84% 在用，只有 3% 高度信任。",
      "**為什麼越資深越不信任？**",
      "因為他們看得懂輸出。",
      "你現在看不懂，不代表沒問題——",
      "**代表你還沒有能力發現問題。**",
      "",
      "這就是為什麼這門課從頭到尾在講「驗收」兩個字。"],
     src="Source: Stack Overflow Developer Survey 2025", big_size=110, y0=3.72)
r = rect(s, 10.0, 9.05, 8.88, 0.0, fill=None)
footer(s, "它跑起來了 ≠ 它對了")

# 22 套件幻覺
s = D.page(*g)
title(s, "AI 會幻想不存在的套件\n駭客拿來當攻擊媒介", size=38)
steps = ["AI 很有自信地\n叫你安裝一個套件",
         "但那個套件\n根本不存在",
         "攻擊者搶先\n註冊同名套件",
         "你照著裝下去\n中獎"]
cw, gap = 3.9, 0.72
for i, t in enumerate(steps):
    x = LEFT + i * (cw + gap)
    hi = (i == 3)
    rect(s, x, 3.95, cw, 2.9, fill=CARD2 if hi else CARD)
    b, tf = tb(s, x + 0.38, 4.28, cw - 0.76, 0.5)
    para(tf, f"{i+1:02d}", size=16, bold=True, color=MUTED, name=FONTN, first=True, space_after=0)
    b, tf = tb(s, x + 0.38, 5.00, cw - 0.76, 1.6)
    for j, ln in enumerate(t.split("\n")):
        para(tf, ln, size=20, bold=True, color=INK, name=FONTB,
             first=(j == 0), space_after=3, line=1.35)
    if i < 3:
        b, tf = tb(s, x + cw + 0.04, 5.15, gap - 0.08, 0.5, align=PP_ALIGN.CENTER)
        para(tf, "→", size=24, bold=True, color=MUTED, align=PP_ALIGN.CENTER,
             first=True, space_after=0)
r = rect(s, LEFT, 7.40, 17.76, 1.15, fill=CARD2)
rtf = r.text_frame
rtf.margin_left = Inches(0.5)
rtf.vertical_anchor = MSO_ANCHOR.MIDDLE
rich(rtf, [("課堂對應：", True),
           ("要裝東西，先問一句「這個套件的官方頁面在哪？」連不出來的，就不要裝。", False)],
     size=20, first=True, space_after=0)
footer(s, "「AI 說的」不是來源，只是一個待查證的說法")

# 23 三條紅線 ★
s = D.page(*g)
title(s, "你的三條紅線")
b, tf = tb(s, 10.4, 1.80, 8.48, 0.6)
para(tf, "寫在白板上，掛兩天", size=20, color=MUTED, first=True, space_after=0)
lines3 = [("不可逆的事\n不無條件交出去", "刪檔、寄信、付款、送出表單——\n這四件事一定要你自己按"),
          ("權限收斂", "檔案系統只給它一個資料夾，\n不要給整台電腦"),
          ("產出一定要驗收", "不驗收等於沒做。\n你交出去的東西，署名的是你")]
cw, gap = 5.72, 0.30
for i, (a, bb) in enumerate(lines3):
    x = LEFT + i * (cw + gap)
    rect(s, x, 3.30, cw, 4.55, fill=CARD2)
    b, tf = tb(s, x + 0.45, 3.68, cw - 0.9, 0.7)
    para(tf, f"{i+1:02d}", size=30, bold=True, color=ACC, name=FONTN,
         first=True, space_after=0)
    b, tf = tb(s, x + 0.45, 4.60, cw - 0.9, 1.5)
    for j, ln in enumerate(a.split("\n")):
        para(tf, ln, size=25, bold=True, color=INK, name=FONTB,
             first=(j == 0), space_after=1, line=1.2)
    b, tf = tb(s, x + 0.45, 6.30, cw - 0.9, 1.4)
    for j, ln in enumerate(bb.split("\n")):
        para(tf, ln, size=16, color=INK2, first=(j == 0), space_after=3, line=1.45)
b, tf = tb(s, LEFT, 8.25, 17.76, 0.7)
rich(tf, [("口訣：", False), ("AI 建議，人做選擇。", "acc")], size=28,
     color=INK, first=True, space_after=0)
footer(s, "掛在教室兩天：U3 / U4 / U5 / 明天 U8 / U10 都會指著它講")

# 24 學術誠信
s = D.page(*g)
title(s, "大學場域：學術誠信")
qs = [("這門課的作業，能不能用 AI？", "能。但你要說你用了。"),
      ("用 AI 寫的程式碼，算不算抄襲？", "看你們系上的規定——而且你要負責它的正確性。"),
      ("如果 AI 生出來的東西有問題，誰負責？", "署名的人。永遠是署名的人。")]
for i, (q, a) in enumerate(qs):
    y = 3.35 + i * 1.62
    b, tf = tb(s, LEFT, y, 9.4, 0.6)
    para(tf, q, size=24, bold=True, color=INK, name=FONTB, first=True, space_after=0)
    rect(s, 11.0, y - 0.06, 7.88, 1.05, fill=CARD)
    b, tf = tb(s, 11.35, y + 0.16, 7.2, 0.8)
    para(tf, a, size=18, color=INK2, first=True, space_after=0, line=1.35)
r = rect(s, LEFT, 8.30, 17.76, 1.15, fill=ACC)
rtf = r.text_frame
rtf.vertical_anchor = MSO_ANCHOR.MIDDLE
para(rtf, "AI 可以是你的工具，不能是你的署名者。", size=28, bold=True, color=WHITE,
     name=FONTB, align=PP_ALIGN.CENTER, first=True, space_after=0)
b, tf = tb(s, LEFT, 7.75, 17.76, 0.4)
para(tf, "※ 講師課前請查開課學校／系所現行的「生成式 AI 使用規範」，把實際連結或條文放上這一頁。",
     size=13, color=FAINT, first=True, space_after=0)
footer(s, "你可以用它做，但你要負責", rules=False)

# ══════════════════════ CH04 沉澱 25-36 ══════════════════════
g = G("U2", 3)
# 25 扉頁
s = D.page()
section(s, "03", "沉澱",
        "把一次性的提示詞\n變成可複用的資產",
        [("01", "為什麼你的提示詞\n每次結果都不一樣"),
         ("02", "一個 Markdown 檔\n就是一個 Skill"),
         ("03", "description 決定\n它什麼時候被叫出來")])

# 26 好壞對照
s = D.page(*g)
title(s, "為什麼你的提示詞\n每次結果都不一樣", size=38)
rect(s, LEFT, 3.75, 8.55, 4.6, fill=CARD)
b, tf = tb(s, LEFT + 0.5, 4.10, 7.55, 0.6)
para(tf, "✗　壞提示", size=24, bold=True, color=MUTED, name=FONTB, first=True, space_after=0)
b, tf = tb(s, LEFT + 0.5, 5.10, 7.55, 2.8)
para(tf, "「幫我整理這份筆記」", size=22, color=INK2, first=True, space_after=0, line=1.5)
rect(s, 10.33, 3.75, 8.55, 4.6, fill=ACC_SOFT)
b, tf = tb(s, 10.83, 4.10, 7.55, 0.6)
para(tf, "✓　好提示", size=24, bold=True, color=ACC, name=FONTB, first=True, space_after=0)
b, tf = tb(s, 10.83, 5.00, 7.55, 3.1)
para(tf, "「你是一位大學助教。把以下上課筆記整理成複習講義："
         "先列 3-5 個重點，每個重點兩句話說明；接著列出 3 題可能的考題。"
         "用繁體中文，不要出現原文沒有的內容。」",
     size=18, color=INK2, first=True, space_after=0, line=1.55)
b, tf = tb(s, LEFT, 8.65, 17.76, 0.6)
para(tf, "結論：AI 沒有變笨，是你沒說清楚。", size=26, bold=True, color=INK,
     name=FONTB, first=True, space_after=0)
footer(s, "讓學員自己看兩邊輸出的差距")

# 27 3C 卡
s = D.page(*g)
title(s, "3C 卡｜建設卡")
b, tf = tb(s, 10.4, 1.80, 8.48, 0.6)
para(tf, "從零開始做一件事時，掏出這張", size=20, color=MUTED, first=True, space_after=0)
cards(s, [("Context\n情境", ["**目標是什麼？誰要用？**",
                          "「幫大三修五門課的我，在期中考前排讀書進度」"]),
          ("Components\n組件", ["**包含哪些具體部分？**",
                             "科目清單、考試日期、每天可讀時數、進度顯示"]),
          ("Criteria\n標準", ["**有什麼限制條件？**",
                           "繁體中文、不要編造、輸出成表格、10 分鐘內看得懂"])],
      y=3.40, h=4.55, num_style=False, title_size=26, body_size=16)
b, tf = tb(s, LEFT, 8.30, 17.76, 0.6)
para(tf, "模糊的想法，拆成三格就有形狀了。", size=24, bold=True, color=INK,
     name=FONTB, first=True, space_after=0)
footer(s, "取自 Lesson 1：雙卡系統的第一張")

# 28 四段式
s = D.page(*g)
title(s, "提示詞四段式")
b, tf = tb(s, 10.4, 1.80, 8.48, 0.6)
para(tf, "3C 卡的展開版", size=20, color=MUTED, first=True, space_after=0)
four = [("角色", "你希望它以什麼身分回答", "「你是一位大學助教」"),
        ("任務", "具體要它做什麼", "「把筆記整理成複習講義」"),
        ("限制", "不准做什麼、要遵守什麼", "「不要編造原文沒有的內容」"),
        ("輸出格式", "結果長什麼樣", "「3-5 個重點 + 3 題考題，繁體中文」")]
for i, (a, q, ex) in enumerate(four):
    y = 3.35 + i * 1.32
    hi = i >= 2
    rect(s, LEFT, y, 17.76, 1.12, fill=ACC_SOFT if hi else CARD)
    b, tf = tb(s, LEFT + 0.5, y + 0.28, 2.6, 0.6)
    para(tf, a, size=25, bold=True, color=ACC if hi else INK, name=FONTB,
         first=True, space_after=0)
    b, tf = tb(s, LEFT + 3.4, y + 0.34, 6.0, 0.5)
    para(tf, q, size=17, color=MUTED, first=True, space_after=0)
    b, tf = tb(s, LEFT + 9.9, y + 0.32, 7.3, 0.6)
    para(tf, ex, size=18, color=INK2, first=True, space_after=0)
b, tf = tb(s, LEFT, 8.72, 17.76, 0.6)
rich(tf, [("四段裡最常被漏掉的是", False), ("限制", "acc"), ("與", False),
          ("輸出格式", "acc"), ("——而它們正是穩定度的來源。", False)],
     size=22, first=True, space_after=0)
footer(s, "最常被漏掉的兩段，正好決定它穩不穩定")

# 29 穩定度
s = D.page(*g)
title(s, "而它們正是穩定度的來源")
twocol(s,
       ["同一份筆記，跑三次：", "", "第一次：條列 8 點", "第二次：寫成一段散文",
        "第三次：跑出簡體中文", "", "**你每次都要重講一遍。**"],
       ["同一份筆記，跑三次：", "", "第一次：5 個重點 + 3 題考題",
        "第二次：5 個重點 + 3 題考題", "第三次：5 個重點 + 3 題考題", "",
        "**它每次都一樣。**"],
       y=3.4, head_l="沒有「限制 + 輸出格式」", head_r="有「限制 + 輸出格式」", size=18)
footer(s, "你不定義，AI 就自己填，填的通常不是你要的")

# 30 迭代法
s = D.page(*g)
title(s, "迭代法：把修正寫回去")
flow = ["寫提示", "跑一次", "哪裡不對？", "把修正指示\n加進提示詞", "再跑一次"]
cw, gap = 3.16, 0.49
for i, t in enumerate(flow):
    x = LEFT + i * (cw + gap)
    hi = (i == 3)
    rect(s, x, 3.95, cw, 2.15, fill=ACC_SOFT if hi else CARD)
    b, tf = tb(s, x + 0.3, 4.42, cw - 0.6, 1.3, align=PP_ALIGN.CENTER)
    for j, ln in enumerate(t.split("\n")):
        para(tf, ln, size=21, bold=True, color=INK, name=FONTB,
             align=PP_ALIGN.CENTER, first=(j == 0), space_after=2, line=1.3)
    if i < 4:
        b, tf = tb(s, x + cw + 0.02, 4.72, gap - 0.04, 0.5, align=PP_ALIGN.CENTER)
        para(tf, "→", size=22, bold=True, color=MUTED, align=PP_ALIGN.CENTER,
             first=True, space_after=0)
b, tf = tb(s, 12.2, 6.35, 6.68, 0.5, align=PP_ALIGN.CENTER)
para(tf, "↑ 這一步就是在累積你的資產", size=16, color=MUTED,
     align=PP_ALIGN.CENTER, first=True, space_after=0)
r = rect(s, LEFT, 7.35, 17.76, 1.25, fill=ACC)
rtf = r.text_frame
rtf.vertical_anchor = MSO_ANCHOR.MIDDLE
para(rtf, "你對 AI 說的每一句「不對，應該要…」，都應該被寫回提示詞裡。",
     size=26, bold=True, color=WHITE, name=FONTB, align=PP_ALIGN.CENTER,
     first=True, space_after=0)
footer(s, "實務口訣")

# 31 轉場
s = D.page(*g)
bigquote(s, ["好用的提示詞", "明天就找不到了"], sizes=[48, 62])
footer(s, "一次很好用的提示詞，沒存下來就等於沒發生過")

# 32 一個 md 就是一個 Skill
s = D.page(*g)
title(s, "一個 Markdown 檔\n就是一個 Skill", size=38)
b, tf = tb(s, 10.4, 1.80, 8.48, 0.6)
para(tf, "你不需要寫任何程式", size=20, color=MUTED, first=True, space_after=0)
rect(s, LEFT, 3.30, 9.6, 5.3, fill=RGBColor(0x2B, 0x2B, 0x2B))
b, tf = tb(s, LEFT + 0.45, 3.62, 8.7, 4.7)
code = ["---", "name: study-note-digest",
        "description: 當使用者要把上課筆記", "             整理成複習講義時使用。", "---",
        "", "# 角色", "你是一位大學助教…", "", "# 任務", "…", "", "# 限制", "…",
        "", "# 輸出格式", "…"]
for j, ln in enumerate(code):
    para(tf, ln, size=13, color=RGBColor(0xE0, 0xD5, 0xC2), name="Consolas",
         first=(j == 0), space_after=2, line=1.35)
notes = [("frontmatter", "name 是它的名字\ndescription 決定它什麼時候被叫出來"),
         ("四段式本體", "角色 ／ 任務 ／ 限制 ／ 輸出格式\n就是你剛剛學的那四段"),
         ("放進 .agents/skills/", "一個資料夾：<name>/SKILL.md\n不用重啟，它會自動發現")]
for i, (a, bb) in enumerate(notes):
    y = 3.30 + i * 1.82
    rect(s, 11.4, y, 7.48, 1.55, fill=CARD)
    b, tf = tb(s, 11.78, y + 0.20, 6.7, 0.5)
    para(tf, a, size=20, bold=True, color=INK, name=FONTB, first=True, space_after=0)
    b, tf = tb(s, 11.78, y + 0.78, 6.7, 0.8)
    for j, ln in enumerate(bb.split("\n")):
        para(tf, ln, size=15, color=INK2, first=(j == 0), space_after=2, line=1.4)
footer(s, "把經驗寫成檔案，它就從一次性變成資產")

# 33 description
s = D.page(*g)
title(s, "description 決定\n它什麼時候會被叫出來", size=38)
yy = table(s, ["✗　寫成這樣，它永遠不會觸發", "✓　寫成這樣，它會在對的時候出現"],
           [["「整理筆記用」", "「當使用者要把上課筆記整理成複習講義時使用」"],
            ["「很好用的工具」", "「當使用者提供論文並要求中文摘要時使用」"],
            ["「幫忙寫東西」", "「當使用者要把待辦清單依緊急／重要排序時使用」"]],
           y=3.55, col_w=[8.28, 9.48], size=19, row_h=1.05, head_h=0.75)
b, tf = tb(s, LEFT, yy + 0.55, 17.76, 1.2)
para(tf, "這是今天最容易被忽略、也最容易出事的一行。", size=24, bold=True,
     color=INK, name=FONTB, first=True, space_after=8)
para(tf, "Skill 不觸發，九成是 description 沒寫清楚「使用時機」。", size=19,
     color=MUTED, space_after=0)
footer(s, "明天你會再看到同一個機制——那時候它會反過來拷問你")

# 34 一個 Skill 做一件事
s = D.page(*g)
title(s, "一個 Skill 做一件事")
b, tf = tb(s, 10.4, 1.80, 8.48, 0.6)
para(tf, "不要寫成瑞士刀", size=20, color=MUTED, first=True, space_after=0)
rect(s, LEFT, 3.35, 8.55, 4.9, fill=CARD)
b, tf = tb(s, LEFT + 0.5, 3.72, 7.55, 0.6)
para(tf, "✗　瑞士刀 Skill", size=24, bold=True, color=MUTED, name=FONTB, first=True, space_after=0)
b, tf = tb(s, LEFT + 0.5, 4.62, 7.55, 3.3)
para(tf, "「學習小幫手」", size=20, bold=True, color=INK2, first=True, space_after=10)
for ln in ["整理筆記", "摘要論文", "排讀書進度", "產考題", "翻譯英文"]:
    para(tf, "・" + ln, size=17, color=INK2, space_after=6)
rect(s, 10.33, 3.35, 8.55, 4.9, fill=ACC_SOFT)
b, tf = tb(s, 10.83, 3.72, 7.55, 0.6)
para(tf, "✓　拆成三個", size=24, bold=True, color=ACC, name=FONTB, first=True, space_after=0)
b, tf = tb(s, 10.83, 4.62, 7.55, 3.3)
for k2, (a, bb) in enumerate([("study-note-digest", "筆記 → 複習講義"),
                              ("paper-summary-zh", "論文 → 三段中文重點"),
                              ("exam-plan", "科目與考期 → 每日進度")]):
    rich(tf, [(a, True), ("　　" + bb, False)], size=17, space_after=14,
         first=(k2 == 0))
b, tf = tb(s, LEFT, 8.60, 17.76, 0.6)
para(tf, "瑞士刀什麼都能做，也什麼都做不好。", size=24, bold=True, color=INK,
     name=FONTB, first=True, space_after=0)
footer(s, "拆開，先做一件")

# 35 步驟卡（DeepSeek Harness，路徑已從原始碼驗證）
s = D.page(*g)
title(s, "放哪裡 ／ 怎麼確認它被載入")
steps3 = [("建工作資料夾", "my-ai-builder/，先 git init\n讓 dsh 認得它是一個專案"),
          ("放進你的 Skill", ".agents/skills/<名字>/SKILL.md\n資料夾名 = frontmatter 的 name"),
          ("打 / 確認", "不用重啟，dsh 會自動發現。\n清單裡看得到名字 = 成功")]
cw, gap = 5.72, 0.30
for i, (a, bb) in enumerate(steps3):
    x = LEFT + i * (cw + gap)
    rect(s, x, 3.30, cw, 4.35, fill=CARD)
    b, tf = tb(s, x + 0.45, 3.65, cw - 0.9, 0.6)
    para(tf, "STEP " + str(i + 1), size=15, bold=True, color=MUTED, name=FONTN,
         first=True, space_after=0)
    b, tf = tb(s, x + 0.45, 4.35, cw - 0.9, 0.8)
    para(tf, a, size=24, bold=True, color=INK, name=FONTB, first=True, space_after=0)
    b, tf = tb(s, x + 0.45, 5.35, cw - 0.9, 1.9)
    for j, ln in enumerate(bb.split("\n")):
        para(tf, ln, size=16, color=INK2, first=(j == 0), space_after=5, line=1.45)
b, tf = tb(s, LEFT, 7.85, 17.76, 0.4)
rich(tf, [("同一個檔案，下午搬到 Hermes、明天帶進 Day2 專案——", False),
          ("一個字都不用改。", "acc")], size=19, first=True, space_after=0)
b, tf = tb(s, LEFT, 8.55, 17.76, 0.4)
para(tf, "※ 講師以實機截圖補上三個步驟的畫面。上午三個單元的完成率，直接押在這一頁的品質上。",
     size=13, color=FAINT, first=True, space_after=0)
footer(s, "找不到目錄就舉手，不要猜")

# 36 實作卡 U2
s = D.page(*g)
practice(s, "U2", "產出你的第一個 Skill", 45,
         [("從 U1 的迴圈圖挑一個任務", "5 min"),
          ("用四段式寫出提示詞，直接跑一次", "10 min"),
          ("看結果，找出 2-3 個不滿意的地方", "10 min"),
          ("改進提示詞，再跑一次", "15 min"),
          ("存成 .agents/skills/<名字>/SKILL.md，觸發驗證", "5 min")],
         ["是 <名字>/SKILL.md 資料夾，不是散落的 .md",
          "name / description 填寫合理",
          "四段式齊全",
          "成功觸發至少一次"],
         "① 不觸發 → 九成是 description 沒寫清楚使用時機　② 舉手找助教　③ 拿救援包",
         note="基礎軌：用講師題庫（素材 B5）｜挑戰軌：自訂題目 + references 補充檔案")
footer(s, "這個檔案今天下午、明天都還會再用。不是拋棄式練習")

# ══════════════════════ CH05 現成 Skill 37-41 ══════════════════════
g = G("U3", 4)
# 37
s = D.page(*g)
bigquote(s, ["你剛花了 45 分鐘寫一個", "世界上已經有幾千個"], sizes=[44, 58],
         sub="而且，丟進同一個目錄就能用")
footer(s, "不用什麼都自己寫")

# 38 從哪來
s = D.page(*g)
title(s, "Skill 從哪裡來")
srcs = [("課程插件包", "講師課前打包好的 8-10 個現成 Skill。\n今天直接用這包。", True),
        ("官方內建", "工具本身預裝的技能。", False),
        ("社群倉庫 / Marketplace", "GitHub 上大量現成的 Skill 倉庫。", False),
        ("別人的專案 repo", "看到好用的，直接複製檔案就能用。", False)]
cw, gap = 4.14, 0.42
for i, (a, bb, main) in enumerate(srcs):
    x = LEFT + i * (cw + gap)
    rect(s, x, 3.40, cw, 3.95, fill=CARD2 if main else CARD)
    b, tf = tb(s, x + 0.4, 3.75, cw - 0.8, 0.5)
    para(tf, "今天動手" if main else "知道有就好", size=13, bold=True,
         color=INK if main else FAINT, name=FONTB, first=True, space_after=0)
    b, tf = tb(s, x + 0.4, 4.45, cw - 0.8, 1.1)
    para(tf, a, size=22 if main else 20, bold=True,
         color=INK if main else RGBColor(0x8A, 0x82, 0x76), name=FONTB,
         first=True, space_after=0, line=1.3)
    b, tf = tb(s, x + 0.4, 5.75, cw - 0.8, 1.4)
    for j, ln in enumerate(bb.split("\n")):
        para(tf, ln, size=15, color=INK2 if main else RGBColor(0x8A, 0x82, 0x76),
             first=(j == 0), space_after=4, line=1.45)
b, tf = tb(s, LEFT, 7.75, 17.76, 0.6)
para(tf, "今天只動第一個，其餘知道有就好。", size=22, bold=True, color=INK,
     name=FONTB, first=True, space_after=0)
footer(s, "現場不要花時間找、下載、debug")

# 39 三類
s = D.page(*g)
title(s, "三類實用 Skill")
b, tf = tb(s, 10.4, 1.80, 8.48, 0.6)
para(tf, "每類現場丟一個進去跑給大家看，共 3 分鐘", size=20, color=MUTED,
     first=True, space_after=0)
cards(s, [("產品設計", ["生成圖片", "做簡報", "UI mockup", "圖表", "", "**報告、社團宣傳、專題**"]),
          ("生產力", ["查資料整理", "文件摘要", "排程提醒", "表格處理", "", "**讀書、研究、行政**"]),
          ("內容創作", ["影片剪輯腳本", "社群貼文", "字幕", "逐字稿", "", "**自媒體、課程記錄**"])],
      y=3.40, h=4.75, num_style=False, title_size=28, body_size=17)
footer(s, "45 分鐘寫一個，30 秒裝一個")

# 40 三個問題
s = D.page(*g)
title(s, "挑 Skill 的三個問題")
qs3 = [("它會動我的哪些檔案？", "→ 回扣紅線 ②：權限收斂"),
       ("它需要什麼權限？要不要額外的金鑰？", "→ 給了就收不回來"),
       ("它多久沒更新了？", "→ 太久沒動的，可能已經壞了")]
for i, (q, a) in enumerate(qs3):
    y = 3.45 + i * 1.45
    rect(s, LEFT, y, 17.76, 1.22, fill=CARD2 if i == 0 else CARD)
    b, tf = tb(s, LEFT + 0.5, y + 0.17, 1.0, 0.6)
    para(tf, "0" + str(i + 1), size=20, bold=True, color=MUTED, name=FONTN,
         first=True, space_after=0)
    b, tf = tb(s, LEFT + 1.7, y + 0.13, 9.0, 0.7)
    para(tf, q, size=25, bold=True, color=INK, name=FONTB, first=True, space_after=0)
    b, tf = tb(s, LEFT + 11.0, y + 0.22, 6.2, 0.7)
    para(tf, a, size=17, color=MUTED, first=True, space_after=0)
r = rect(s, LEFT, 8.05, 17.76, 1.15, fill=INK)
rtf = r.text_frame
rtf.vertical_anchor = MSO_ANCHOR.MIDDLE
para(rtf, "早上那三個案例還記得吧？別人寫的 Skill，也是一段會被執行的指示。",
     size=23, bold=True, color=WHITE, name=FONTB, align=PP_ALIGN.CENTER,
     first=True, space_after=0)
footer(s, "裝之前先問這三題，30 秒的事")

# 41 實作卡 U3
s = D.page(*g)
practice(s, "U3", "裝一個現成 Skill", 15,
         [("從課程 Skill 包挑 1 個（不是 2 個），丟進 .agents/skills/", "7 min"),
          ("用你自己的素材跑出一個結果", "8 min")],
         ["有一個實際產出：一張圖 ／ 一份摘要 ／ 一份腳本", "存起來了"],
         "① 不要糾結挑哪個——插件包裡有 3 個標了「保證能跑」的推薦款　② 猶豫超過 1 分鐘就請助教直接指定",
         note="挑戰軌加碼：打開它的原始檔，看別人怎麼寫 Skill，抄一個好寫法回自己的 Skill。")
footer(s, "這是今天第二件作品")

# ══════════════════════ CH06 部署 42-51 ══════════════════════
g = G("U4", 5)
# 42 扉頁
s = D.page()
section(s, "04", "部署",
        "從「你開著它才在」\n到「它自己有個家」",
        [("01", "開著才在\nvs 自己待命"),
         ("02", "五層架構\n早上你都看過了"),
         ("03", "讀懂它的決策\n看 log 的三件事")])

# 43 早上 vs 下午
s = D.page(*g)
title(s, "早上 vs 下午")
yy = table(s, ["", "早上的工具", "下午的代理"],
           [["**它住在哪**", "你的終端機視窗裡", "自己的執行環境裡"],
            ["**什麼時候在**", "你開著它才在", "一直在"],
            ["**你怎麼找它**", "打開視窗", "從指定的通道叫它"],
            ["**記憶**", "這一輪對話", "有自己的設定與長期記憶"]],
           y=3.35, col_w=[4.2, 6.78, 6.78], size=19, row_h=0.95, head_h=0.72)
b, tf = tb(s, LEFT, yy + 0.6, 17.76, 1.3)
para(tf, "差別不在它變聰明，在它不需要你在旁邊了。", size=28, bold=True,
     color=INK, name=FONTB, first=True, space_after=10)
para(tf, "早上你是操作一個工具。下午你是部署一個代理。", size=19, color=MUTED,
     space_after=0)
footer(s, "中間隔的那道門，就是「工具」跟「代理」的差別")

# 44 五層架構
s = D.page(*g)
title(s, "Agent 五層架構")
b, tf = tb(s, 10.4, 1.80, 8.48, 0.6)
para(tf, "每一層，早上你都看過了", size=20, color=MUTED, first=True, space_after=0)
layers = [("① 入口通道", "你怎麼找到它", "早上是終端機視窗；現在你可以選別的"),
          ("② 核心迴圈", "Agent 的決策循環", "就是早上螢幕上一直在跑的那個東西"),
          ("③ 模型供應者", "哪個 LLM 在思考", "早上匯入的那組金鑰，換個地方填"),
          ("④ 技能與工具", "它會做什麼", "U2 寫的、U3 裝的 Skill，直接搬過來掛上"),
          ("⑤ 記憶與設定", "它記得什麼、被允許做什麼", "人格、規範、權限、能碰哪些資料夾")]
for i, (a, bb, cc) in enumerate(layers):
    y = 3.30 + i * 1.08
    rect(s, LEFT, y, 17.76, 0.94, fill=CARD2 if i in (1, 3) else CARD)
    b, tf = tb(s, LEFT + 0.45, y + 0.22, 3.4, 0.55)
    para(tf, a, size=22, bold=True, color=INK, name=FONTB, first=True, space_after=0)
    b, tf = tb(s, LEFT + 4.2, y + 0.26, 4.6, 0.5)
    para(tf, bb, size=16, color=MUTED, first=True, space_after=0)
    b, tf = tb(s, LEFT + 9.1, y + 0.25, 8.2, 0.55)
    para(tf, "← " + cc, size=16, color=INK2, first=True, space_after=0)
b, tf = tb(s, LEFT, 8.85, 17.76, 0.5)
para(tf, "下午沒有新概念要學。只是換一個地方組起來，而且這次它不會關掉。",
     size=20, bold=True, color=INK, name=FONTB, first=True, space_after=0)
footer(s, "同一組概念換載體，換的時候你不會慌")

# 45 設定檔（Hermes 真實欄位，依官方 cli-config.yaml.example）
s = D.page(*g)
title(s, "設定檔逐行解說")
rect(s, LEFT, 3.20, 9.6, 5.25, fill=RGBColor(0x2B, 0x2B, 0x2B))
b, tf = tb(s, LEFT + 0.45, 3.42, 8.8, 4.9)
CODE, CMT, HOT = RGBColor(0xE0, 0xD5, 0xC2), RGBColor(0x9A, 0x92, 0x86), RGBColor(0xF2, 0xA4, 0x8C)
cfg = [("# ~/.hermes/.env   ← 金鑰只放這裡", CMT),
       ("DEEPSEEK_API_KEY=<講師配發的金鑰>", HOT),
       ("", CODE),
       ("# ~/.hermes/config.yaml", CMT),
       ("model:", CODE),
       ("  provider: deepseek", CODE),
       ("  default: <講師指定的模型>", CODE),
       ("providers:", CODE),
       ("  deepseek:", CODE),
       ("    base_url: https://api.deepseek.com/v1", CODE),
       ("    key_env: DEEPSEEK_API_KEY", HOT),
       ("terminal:", CODE),
       ("  cwd: ./my-agent-files", CODE),
       ("agent:", CODE),
       ("  personalities:", CODE),
       ('    xiaozhu: "你叫小助，用繁體中文簡潔回答"', CODE),
       ("display:", CODE),
       ("  personality: xiaozhu", CODE)]
for j, (ln, col) in enumerate(cfg):
    para(tf, ln, size=12, color=col, name="Consolas",
         first=(j == 0), space_after=1, line=1.2)
marks = [("金鑰在哪一行？",
          [("不在 config.yaml。", True), ("只放 .env；設定檔只寫「去哪個變數拿」（key_env）。", False)]),
         ("哪一行是人格？",
          [("personalities 定義、display 選用；", False), ("也能打 /personality 當場切換。", False)]),
         ("哪一行決定它能不能刪你的檔案？",
          [("沒有這一行。", "acc"), ("cwd 只是它在哪工作，不是圍牆。危險指令它會先停下來問你——看清楚再按同意。", False)])]
for i, (a, chunks) in enumerate(marks):
    y = 3.20 + i * 1.80
    rect(s, 11.4, y, 7.48, 1.62, fill=CARD2 if i == 2 else CARD)
    b, tf = tb(s, 11.78, y + 0.16, 6.8, 0.6)
    para(tf, a, size=19, bold=True, color=INK, name=FONTB, first=True, space_after=0, line=1.2)
    b, tf = tb(s, 11.78, y + 0.72, 6.8, 0.85)
    rich(tf, chunks, size=14.5, color=INK2, first=True, space_after=0, line=1.3)
b, tf = tb(s, LEFT, 8.62, 17.76, 0.4)
para(tf, "※ 欄位依 Hermes 官方設定範例。provider 名稱與模型名，以講師跑 hermes model 精靈的實際結果為準，並補實機截圖。",
     size=13, color=FAINT, first=True, space_after=0)
footer(s, "紅線 ①：不可逆的事，不無條件交出去")

# 46 CER 卡
s = D.page(*g)
title(s, "CER 卡｜診斷卡")
b, tf = tb(s, 10.4, 1.80, 8.48, 0.6)
para(tf, "程式報錯或結果不符預期時，掏出這張", size=20, color=MUTED, first=True, space_after=0)
cards(s, [("Context\n情境", ["**執行了什麼指令？環境如何？**", "",
                          "作業系統、工具版本、\n我剛剛做了什麼"]),
          ("Error\n錯誤", ["**完整報錯訊息是什麼？**", "",
                        "整段複製貼上。\n不要只貼最後一行，\n不要自己改寫"]),
          ("Request\n請求", ["**我期待什麼？這是哪一類問題？**", "",
                          "我想要的結果是…\n請先解釋，再給修法"])],
      y=3.40, h=4.35, num_style=False, title_size=26, body_size=16)
r = rect(s, LEFT, 8.10, 17.76, 1.15, fill=ACC)
rtf = r.text_frame
rtf.vertical_anchor = MSO_ANCHOR.MIDDLE
para(rtf, "紅字是朋友。它是系統寫給 AI 的診斷書。", size=26, bold=True, color=WHITE,
     name=FONTB, align=PP_ALIGN.CENTER, first=True, space_after=0)
footer(s, "這張會印成實體小卡發下去——兩天都用得到", rules=False)

# 47 用 AI 幫你部署
s = D.page(*g)
title(s, "用早上的 AI\n部署下午的 Agent", size=38)
rect(s, LEFT, 3.55, 17.76, 2.55, fill=CARD2)
b, tf = tb(s, LEFT + 0.6, 3.95, 16.56, 1.9)
para(tf, "「我是初學者，用 Windows。", size=25, bold=True, color=INK, name=FONTB,
     first=True, space_after=8, line=1.4)
para(tf, "把這份部署文件帶我一步一步做，一次只給我一個指令。」",
     size=25, bold=True, color=INK, name=FONTB, space_after=0, line=1.4)
b, tf = tb(s, LEFT, 6.55, 17.76, 2.2)
para(tf, "這是刻意的教學設計。", size=24, bold=True, color=INK, name=FONTB,
     first=True, space_after=12)
para(tf, "用早上的工具，部署下午的代理——你會親身體會「AI 協作」不是口號。",
     size=20, color=INK2, space_after=10)
para(tf, "重點在最後那句「一次只給我一個指令」。不講，它會一次丟十行給你，你會漏掉第三行。",
     size=20, color=MUTED, space_after=0)
footer(s, "這不是偷懶，這就是今天教的協作方式")

# 48 讀 log
s = D.page(*g)
title(s, "讀 log 的三件事")
cards(s, [("它決定\n要用哪個工具", ["**這是大腦**", "",
                             "它在判斷「下一步該做什麼」。\n這一步錯，後面全錯。"]),
          ("它執行了什麼\n拿到什麼結果", ["**這是工具**", "",
                                "實際動手的那一下。\n結果不對，通常是權限或路徑問題。"]),
          ("它判斷\n做完了沒", ["**這是迴圈**", "",
                          "沒做完 → 再來一輪。\n判斷錯 → 它會停在半路，或做過頭。"])],
      y=3.40, h=4.35, num_style=True, title_size=24, body_size=16)
b, tf = tb(s, LEFT, 8.15, 17.76, 0.6)
para(tf, "這三行就是你早上畫的那張圖。同一件事，今天第三次看到了。",
     size=23, bold=True, color=INK, name=FONTB, first=True, space_after=0)
footer(s, "看得懂 log，你才有辦法驗收它")

# 49 好消息
s = D.page(*g)
title(s, "好消息：它不需要管理員權限")
goods = [("Windows 原生一鍵包", "自帶 Python 3.11、Node、ripgrep、ffmpeg、可攜 Git Bash\n——學校鎖權限的筆電也裝得起來"),
         ("互動式設定精靈", "跟著問答走，不用手寫設定檔"),
         ("金鑰用 cc-switch 設", "同一組講師金鑰，換個地方填。\n明天 Day2 還會用到同一個工具")]
for i, (a, bb) in enumerate(goods):
    y = 3.45 + i * 1.72
    rect(s, LEFT, y, 17.76, 1.45, fill=CARD if i % 2 == 0 else CARD2)
    b, tf = tb(s, LEFT + 0.5, y + 0.2, 0.9, 0.5)
    para(tf, "0" + str(i + 1), size=18, bold=True, color=MUTED, name=FONTN,
         first=True, space_after=0)
    b, tf = tb(s, LEFT + 1.7, y + 0.16, 6.4, 0.7)
    para(tf, a, size=24, bold=True, color=INK, name=FONTB, first=True, space_after=0)
    b, tf = tb(s, LEFT + 8.6, y + 0.22, 8.6, 1.1)
    for j, ln in enumerate(bb.split("\n")):
        para(tf, ln, size=16, color=INK2, first=(j == 0), space_after=3, line=1.45)
b, tf = tb(s, LEFT, 8.75, 17.76, 0.5)
para(tf, "裝不起來的人先舉手，不要自己卡。15 分鐘內起不來，助教會直接給你救援包。",
     size=19, color=MUTED, first=True, space_after=0)
footer(s, "卡在部署，不該犧牲後面的 MCP")

# 50 實作卡 U4
s = D.page(*g)
practice(s, "U4", "讓你的 Agent 活起來", 55,
         [("填入配發金鑰，完成設定檔", "10 min"),
          ("啟動，看到啟動成功訊息", "15 min"),
          ("接通對話，說「你好」得到回應", "10 min"),
          ("把早上的 Skill 搬過來掛上，觸發一次", "10 min"),
          ("下一個真實任務，觀察完整 log", "10 min")],
         ["設定檔存檔、金鑰未外流",
          "服務跑起來了",
          "能對話",
          "Skill 被載入並成功觸發",
          "你看得懂它的決策"],
         "① 15 分鐘起不來就切救援包　② 照 CER 卡問 AI　③ 舉手找助教")
pending(s, "G", "若採納驗收降級：基礎軌改為「本機跑通 + 終端機對話 + Skill 掛上並觸發」，訊息通道降為挑戰軌。", y=8.78)
footer(s, "它活起來的那一刻，你昨天寫的 Skill 就有地方住了", rules=False)

# 51 講師 Demo
s = D.page(*g)
title(s, "講師 Demo：一台真的常駐的 Agent")
demo = [("我現在把筆電闔上", "……它還在。"),
        ("我用手機問它一個問題", "……它回我了。"),
        ("它住在一台你關不掉的機器上", "一個月幾十塊錢的小主機就夠。")]
for i, (a, bb) in enumerate(demo):
    y = 3.50 + i * 1.65
    rect(s, LEFT, y, 17.76, 1.38, fill=CARD2 if i == 2 else CARD)
    b, tf = tb(s, LEFT + 0.55, y + 0.35, 8.0, 0.7)
    para(tf, a, size=26, bold=True, color=INK, name=FONTB, first=True, space_after=0)
    b, tf = tb(s, LEFT + 9.2, y + 0.42, 8.0, 0.6)
    para(tf, bb, size=20, color=INK2, first=True, space_after=0)
b, tf = tb(s, LEFT, 8.60, 17.76, 0.6)
para(tf, "你們今天做到本機跑通就夠了。接通道的步驟卡在講義最後一頁，回家自己玩。",
     size=19, color=MUTED, first=True, space_after=0)
footer(s, "這就是早上的工具跟下午的代理，中間那道門")

# ══════════════════════ CH07 連接 52-57 ══════════════════════
g = G("U5", 6)
# 52 扉頁
s = D.page()
section(s, "05", "連接",
        "Skill 教它怎麼做\nMCP 給它可以碰的東西",
        [("01", "食譜 vs 廚房\nSkill 與 MCP 的分工"),
         ("02", "MCP 就是 USB\n一種插孔，接所有裝置"),
         ("03", "權限要收斂\n只授權今天用得到的")])

# 53
s = D.page(*g)
bigquote(s, ["Skill 是教它怎麼做", "MCP 是給它可以碰的東西"], sizes=[46, 52],
         sub="Skill 是食譜，MCP 是廚房和食材")
footer(s, "只有食譜、沒有廚房，它做不出菜")

# 54 Skill vs MCP
s = D.page(*g)
title(s, "Skill vs MCP")
yy = table(s, ["", "Skill（早上做的）", "MCP（現在要接的）"],
           [["**本質**", "一份指示文件", "一個外部服務的連接介面"],
            ["**要不要你寫**", "是——你自己的方法論", "通常不用寫，直接接"],
            ["**例子**", "「筆記整理成講義的方法」", "檔案系統、瀏覽器、Google Drive"],
            ["**它給 Agent**", "知道「怎麼做」", "拿到「可以碰的東西」"]],
           y=3.35, col_w=[4.6, 6.58, 6.58], size=19, row_h=0.95, head_h=0.72)
b, tf = tb(s, LEFT, yy + 0.65, 17.76, 1.3)
para(tf, "兩個都有，它才能真的替你做完一件事。", size=26, bold=True, color=INK,
     name=FONTB, first=True, space_after=10)
para(tf, "只有 Skill，它知道方法但碰不到東西；只有 MCP，它碰得到東西但不知道你要什麼。",
     size=19, color=MUTED, space_after=0)
footer(s, "等一下你會看到它們合體")

# 55 常見 MCP
s = D.page(*g)
title(s, "常見 MCP 導覽")
mcps = [("檔案系統", "讀寫本機檔案", "存產出、讀素材", True),
        ("瀏覽器", "上網查、看網頁", "查資料", True),
        ("Google Drive\nCalendar", "讀寫雲端文件、行事曆", "行政與課表", False),
        ("搜尋", "即時網路搜尋", "找最新資訊", False)]
cw, gap = 4.14, 0.42
for i, (a, bb, cc, main) in enumerate(mcps):
    x = LEFT + i * (cw + gap)
    rect(s, x, 3.40, cw, 4.25, fill=CARD2 if main else CARD)
    b, tf = tb(s, x + 0.4, 3.72, cw - 0.8, 0.45)
    para(tf, "今天接這個" if main else "知道有就好", size=13, bold=True,
         color=INK if main else FAINT, name=FONTB, first=True, space_after=0)
    b, tf = tb(s, x + 0.4, 4.35, cw - 0.8, 1.1)
    for j, ln in enumerate(a.split("\n")):
        para(tf, ln, size=21 if main else 19, bold=True,
             color=INK if main else RGBColor(0x8A, 0x82, 0x76), name=FONTB,
             first=(j == 0), space_after=0, line=1.3)
    b, tf = tb(s, x + 0.4, 5.75, cw - 0.8, 1.7)
    para(tf, bb, size=16, color=INK2 if main else RGBColor(0x8A, 0x82, 0x76),
         first=True, space_after=10, line=1.4)
    para(tf, "課堂用途：" + cc, size=15, color=MUTED, space_after=0, line=1.4)
b, tf = tb(s, LEFT, 7.95, 17.76, 0.6)
para(tf, "就像 USB——不管什麼牌子的裝置，插孔都一樣。", size=22, bold=True,
     color=INK, name=FONTB, first=True, space_after=0)
footer(s, "一個標準介面，讓任何 AI 用同一種方式連上任何服務")

# 56 權限風險
s = D.page(*g)
title(s, "權限風險")
b, tf = tb(s, 10.4, 1.80, 8.48, 0.6)
para(tf, "第三次回扣紅線 ②——這次是實際操作", size=20, color=MUTED, first=True, space_after=0)
risks = [("給檔案系統權限\n= 它可以改你的檔案", "限定一個資料夾。\n不要把整個「文件」目錄給它。"),
         ("授權雲端帳號前\n先看清楚它要什麼", "「讀取」跟「完全管理」\n是完全不同的兩件事。"),
         ("課堂原則", "只授權今天用得到的。\n課後自己決定要不要留。")]
cw, gap = 5.72, 0.30
for i, (a, bb) in enumerate(risks):
    x = LEFT + i * (cw + gap)
    rect(s, x, 3.35, cw, 4.5, fill=CARD2)
    b, tf = tb(s, x + 0.45, 3.75, cw - 0.9, 1.6)
    for j, ln in enumerate(a.split("\n")):
        para(tf, ln, size=23, bold=True, color=INK, name=FONTB,
             first=(j == 0), space_after=3, line=1.35)
    b, tf = tb(s, x + 0.45, 5.75, cw - 0.9, 1.8)
    for j, ln in enumerate(bb.split("\n")):
        para(tf, ln, size=17, color=INK2, first=(j == 0), space_after=4, line=1.5)
b, tf = tb(s, LEFT, 8.25, 17.76, 0.6)
para(tf, "你給的權限，就是它的手。", size=28, bold=True, color=INK, name=FONTB,
     first=True, space_after=0)
footer(s, "OAuth 授權是最容易卡的地方，照步驟卡走")

# 57 實作卡 U5
s = D.page(*g)
practice(s, "U5", "接上第一個 MCP", 40,
         [("接一個 MCP（建議檔案系統或瀏覽器），跑通小任務", "15 min"),
          ("串起來：查資料 → 用你早上的 Skill 整理 → 存成檔案", "20 min"),
          ("截圖記錄", "5 min")],
         ["MCP 接上並授權完成",
          "完成一次跨工具任務",
          "截圖存檔——今天第三件作品"],
         "① OAuth 授權最容易卡，照步驟卡（素材 B10）走　② 照 CER 卡問 AI　③ 舉手找助教",
         note="挑戰軌：接兩個 MCP 並串成流程（查資料 → 整理 → 存到雲端硬碟）")
footer(s, "這一步你會第一次看到「大腦 + 方法 + 工具」三者合體")

# ══════════════════════ CH08 收斂 58-60 ══════════════════════
g = G("U6", 7)
# 58 走過的路
s = D.page(*g)
title(s, "今天你走過的路")
path = [("提示詞", "一次性"), ("Skill", "可複用的方法"),
        ("Agent", "不用你開著的執行者"), ("MCP", "碰得到真實世界的手")]
cw, gap = 3.95, 0.66
for i, (a, bb) in enumerate(path):
    x = LEFT + i * (cw + gap)
    rect(s, x, 3.75, cw, 2.5, fill=CARD if i < 3 else ACC_SOFT)
    b, tf = tb(s, x + 0.35, 4.28, cw - 0.7, 0.7, align=PP_ALIGN.CENTER)
    para(tf, a, size=27, bold=True, color=INK, name=FONTB,
         align=PP_ALIGN.CENTER, first=True, space_after=0)
    b, tf = tb(s, x + 0.35, 5.25, cw - 0.7, 0.6, align=PP_ALIGN.CENTER)
    para(tf, bb, size=16, color=MUTED, align=PP_ALIGN.CENTER, first=True, space_after=0)
    if i < 3:
        b, tf = tb(s, x + cw + 0.05, 4.65, gap - 0.1, 0.5, align=PP_ALIGN.CENTER)
        para(tf, "→", size=24, bold=True, color=MUTED, align=PP_ALIGN.CENTER,
             first=True, space_after=0)
rect(s, LEFT, 6.70, 17.76, 0.9, fill=ACC)
b, tf = tb(s, LEFT, 6.93, 17.76, 0.5, align=PP_ALIGN.CENTER)
para(tf, "貫穿全部的底線：三條紅線（不可逆的事不交出去 ／ 權限收斂 ／ 產出一定要驗收）",
     size=19, bold=True, color=WHITE, name=FONTB, align=PP_ALIGN.CENTER,
     first=True, space_after=0)
b, tf = tb(s, LEFT, 8.10, 17.76, 0.8)
para(tf, "你的方法，變成了 AI 的能力。", size=30, bold=True, color=INK,
     name=FONTB, first=True, space_after=0)
footer(s, "沉澱勝過重複")

# 59 盤點 + 規格單
s = D.page(*g)
title(s, "今日作品盤點　＋　個人助理規格單")
b, tf = tb(s, LEFT, 3.35, 8.3, 0.5)
para(tf, "今日作品盤點（自己確認）", size=23, bold=True, color=INK, name=FONTB,
     first=True, space_after=0)
b, tf = tb(s, LEFT, 4.15, 8.3, 4.2)
for j, ln in enumerate(["一份自己寫的 Skill 插件",
                        "一個裝好的現成 Skill 與它的產出",
                        "一個運作中的 Agent",
                        "Agent + MCP 完成的一次跨工具任務",
                        "個人助理規格單"]):
    para(tf, "□  " + ln, size=18, color=INK2, first=(j == 0), space_after=14, line=1.4)
rect(s, 10.33, 3.30, 8.55, 5.15, fill=CARD)
b, tf = tb(s, 10.83, 3.60, 7.55, 0.5)
para(tf, "個人助理規格單", size=23, bold=True, color=INK, name=FONTB, first=True, space_after=0)
fields = ["我的助理名字", "它負責的三件事", "它現在有的 Skill",
          "它接了哪些 MCP", "它做不到、但我想要的", "下一步我要加什麼"]
for i, f in enumerate(fields):
    y = 4.35 + i * 0.66
    b, tf = tb(s, 10.83, y, 3.5, 0.4)
    para(tf, f, size=16, color=INK2, first=True, space_after=0)
    hline(s, 14.5, y + 0.36, 3.88, color=RGBColor(0xB5, 0xA8, 0x92), pt=0.75)
footer(s, "填完帶回家——明天 U8 會把它放進專案")

# 60 Day2 預告
s = D.page(*g)
title(s, "今天做的是助理\n明天做的是產品", size=44)
b, tf = tb(s, LEFT, 4.35, 17.76, 0.8)
para(tf, "明天把你今天寫的 Skill，做成一個別人也能用的產品。",
     size=22, color=MUTED, first=True, space_after=0)
hw = [("寫一句話", "「我的 Skill 叫＿＿，\n想做成給＿＿用的東西。」"),
      ("今晚 fork ＋ clone", "先在 GitHub 按 Fork，\n再 clone 你自己的那份"),
      ("金鑰留著", "明天還會用到同一組。\n不要外流")]
cw, gap = 5.72, 0.30
for i, (a, bb) in enumerate(hw):
    x = LEFT + i * (cw + gap)
    rect(s, x, 5.55, cw, 2.9, fill=CARD2 if i == 0 else CARD)
    b, tf = tb(s, x + 0.45, 5.88, cw - 0.9, 0.5)
    para(tf, "回家作業 " + str(i + 1), size=14, bold=True, color=MUTED, name=FONTB,
         first=True, space_after=0)
    b, tf = tb(s, x + 0.45, 6.48, cw - 0.9, 0.7)
    para(tf, a, size=23, bold=True, color=INK, name=FONTB, first=True, space_after=0)
    b, tf = tb(s, x + 0.45, 7.30, cw - 0.9, 1.0)
    for j, ln in enumerate(bb.split("\n")):
        para(tf, ln, size=16, color=INK2, first=(j == 0), space_after=3, line=1.45)
footer(s, "明天見")

import os,sys
OUT = sys.argv[1] if len(sys.argv)>1 else "Day1_out.pptx"
D.save(OUT)
print("Day1 done:", D.n, "slides")
