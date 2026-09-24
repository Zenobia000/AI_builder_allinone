# 專案骨架說明

> Day2 U8 使用。**不用自製模板包**——骨架就是講師 fork 並改造過的 SDD repo。
> 兩版方案的分支不同，對照見 `00_overview/two_track_plan.md`。

## 方向一：`workshop-2026-dsh` 分支（DeepSeek Harness）

```
SDD-agent-coding-beginner/
├── AGENTS.md                    # 課程合約（03_templates/claude_md_template.md）
├── README.md
├── .agents/
│   └── skills/                  # 30 個 SDD skill ＋ 學生自己的 Skill
│       ├── grill-with-docs/
│       ├── to-spec/
│       ├── to-tickets/
│       ├── workflow/
│       ├── …
│       └── <學生的skill>/       ← U8-b 複製進來
├── .githooks/                   # 擋金鑰進版控（紅線 ③）
├── docs/
│   ├── PRD.md                   # U7 產出
│   ├── user_flow.md             # U9 產出
│   ├── spec.md                  # U9 產出
│   └── reference-claude-code/   # 原 .claude/，挑戰軌對照教材
└── app/                         # 產品程式碼
```

紅線 ①② 不在檔案裡，在 **dsh 的會話權限設定**：沙箱 `workspace-write`、審批 `ask`。

## 方向二：`workshop-2026-cc` 分支（Claude Code）

```
SDD-agent-coding-beginner/
├── CLAUDE.md                    # 課程合約（同一份內容）
├── README.md
├── .claude/
│   ├── skills/                  # 30 個 SDD skill ＋ 學生自己的 Skill
│   │   └── <學生的skill>/       ← U8-b 從 .agents/skills/ 複製進來
│   ├── settings.json            # deny 清單（紅線 ②）
│   ├── hooks/guard-bash.py      # 攔不可逆指令（紅線 ①）
│   ├── hooks/guard-write.py
│   ├── agents/  commands/  rules/
├── .githooks/                   # 擋金鑰進版控（紅線 ③）
├── docs/
│   ├── PRD.md
│   ├── user_flow.md
│   └── spec.md
└── app/                         # 產品程式碼
```

---

## 兩個核心觀念（U8 講述重點，兩版相同）

**1. 合約 vs 工單**

| | 檔案 | 內容 | 多久變一次 |
|---|------|------|-----------|
| 合約 | `AGENTS.md`／`CLAUDE.md` | 規矩：技術、風格、禁止事項 | 很少變 |
| 工單 | `docs/spec.md` | 這次要做什麼 | 每個專案都不同 |

**2. 金鑰安全三原則**
- 真的金鑰只放 `.env`，而且 `.env` 在 `.gitignore` 裡
- 就算手滑 `git add .env`，`.githooks/pre-commit` 也會擋下來
- **產品裡不放任何金鑰**——它會公開部署

---

## 學員取得步驟（Day1 回家作業）

```bash
# 1. 在 GitHub 網頁上，打開講師給的 repo 網址 → 右上角 Fork
#    （保持預設勾選「只複製預設分支」即可——講師已把預設分支設成課程用的那個）

# 2. clone 你自己的 fork
git clone https://github.com/<你的帳號>/SDD-agent-coding-beginner.git
```

> **為什麼要 fork，不能直接 clone 講師的？**
> 直接 clone 講師的 repo，Day2 下午 `git push` 會失敗——你沒有寫入權限，作品集推不上 GitHub。
> Fork 之後這份 repo 是你的，推上去就是你的作品集。

## Day2 U8 驗收

請 AI 讀完合約與 `docs/`，**用它自己的話複述這個專案要做什麼**。
AI 複述得對 = 文件夠清楚；複述錯 = 現在就修。
