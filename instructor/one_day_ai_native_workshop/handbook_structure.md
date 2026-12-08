# 學生寶典 repo 架構提案（AI_builder_allinone）

> 目的：課後學生拿到一個 repo，依課程順序就能自己複習、重做、延伸。
> 原則：資料夾順序 = 上課順序；每個資料夾的 README 是「精簡摘要」，根目錄 README 是「一頁總結」（《模組化簡報》的三層交付）。

## 1. 目前的問題

這個 repo 現在放的是**講師用**的東西：兩日課程的教案、研究、助教救援表、待決事項。直接公開給學生會有兩個問題：

1. 學生找不到自己要的東西，入口不清楚。
2. 講師的內部決策和備案（例如「待講師確認」「翻車備援」）不適合給學生看。

## 2. 建議架構

資料夾用英文，避免學生在 Windows 上用 ffmpeg 時遇到中文路徑問題；README 內文用中文。

```
AI_builder_allinone/
├── README.md                    # One-page summary: 4 moves, 3 questions, where to start
├── 00-setup/                    # Before class
│   ├── README.md                #   order + prompts that let Claude install Git/ffmpeg, self-check, Netlify signup
│   ├── vscode.md                #   VS Code install (Windows/Mac), plain language
│   ├── claude-code.md           #   Claude Code extension + course Console login + first chat
│   └── codex.md                 #   optional: Codex extension
├── 01-mindset/                  # Section A + B
│   ├── README.md                #   what AI is, 5-year timeline, what industry wants
│   ├── why-coding-agent.md      #   why a coding agent (vs chat AI); Claude Code vs Codex
│   ├── quotes.md                #   quote bank with sources (verbatim vs paraphrase)
│   └── four-moves.md            #   decompose -> converse -> iterate -> crystallize
├── 02-website/                  # Section C
│   ├── README.md                #   task card + step-by-step prompts
│   ├── starter/                 #   open this folder in VS Code
│   │   ├── .claude/settings.json  # model: sonnet
│   │   ├── brief.md
│   │   ├── content/copy.md
│   │   ├── assets/
│   │   └── checklist.md
│   ├── example-skill/landing-page/SKILL.md
│   └── homework-portfolio.md    #   reuse your skill for a job-hunting portfolio
├── 03-video-short/              # Section D
│   ├── README.md                #   task card + prompts
│   ├── license-check.md         #   TED vs Commons vs YouTube CC; Taiwan copyright notes
│   ├── story-card.md            #   60s short decomposition card
│   ├── worksheet.md
│   ├── starter/                 #   bengio.srt (+ download link for mp4)
│   ├── example-skill/interview-to-short/SKILL.md
│   └── homework-own-video.md
├── 04-skills/                   # Section E
│   ├── README.md                #   what a skill is, 5 questions, how to write your own
│   ├── install-guide.md         #   4 ways to install; "ask Claude to install it" prompt
│   ├── trust-levels.md          #   3 trust levels + 5 red flags
│   ├── mcp-101.md               #   skill vs MCP vs plugin, beginner-safe connectors
│   └── catalog.md               #   THE GIFT: curated popular skills by category
├── 05-next/                     # After class
│   ├── README.md                #   what to learn next, free courses, communities
│   └── ai-use-disclosure.md     #   how to disclose AI use in school work
└── slides/                      # PDF of the deck
```

講師用的東西（兩日課程教材、研究、教案、救援表）建議**移出這個 repo**，兩個選擇：

| 選項 | 做法 | 優點 | 缺點 |
|---|---|---|---|
| **A（建議）** | 開一個私有 repo，例如 `AI_builder_instructor`，把 `two_day_ai_builder_workshop/` 和 `one_day_ai_native_workshop/` 搬過去 | 學生版乾淨，講師內部決策不外流 | 多維護一個 repo |
| B | 留在同一個 repo，放進 `_instructor/` | 一個 repo 管全部 | 公開後學生看得到所有內部資料 |

## 3. 每個資料夾 README 的固定格式

讓學生每一章都用同樣的方式讀，這也是「模組化」：

```
# <章名>：<一句訊息式標題>

> 對應課程：第 X 段｜需要時間：XX 分鐘｜難度：★☆☆

## 你會學到
## 開始前要有
## 步驟（每步附可複製的提示詞）
## 完成標準
## 卡住了怎麼辦
## 課後延伸
```

## 4. 建置順序

1. 先決定講師教材搬去哪裡（選項 A 或 B）。
2. 建好骨架和根目錄 README（一頁總結）。
3. `04-skills/catalog.md` 先完成，它是送給學生的禮物，也最不依賴其他決策（草稿：`skill_catalog_draft.md`）。
4. `02-website/starter/` 和 `03-video-short/starter/` 素材，要等課前實測後再定稿。
