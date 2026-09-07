# 專案骨架說明

> Day2 U8 使用。講師請把這個結構做成可直接下載的 `starter-kit.zip` 或 GitHub 樣板 repo。

```
my-ai-builder/
├── CLAUDE.md               # AI 的專案說明書（長期合約）
├── AGENTS.md               # 同上，給 Codex 等工具用（可 symlink 或複製）
├── README.md               # 給人看的：這是什麼、怎麼跑、公開網址
├── .gitignore              # 至少要有：.env、node_modules、金鑰檔
├── .env.example            # 金鑰欄位範例（真的金鑰放 .env，不進版控）
├── .claude/
│   ├── settings.json       # 權限設定：它能碰什麼、不能碰什麼
│   ├── skills/
│   │   └── .gitkeep        # Day1 寫的 Skill 放這裡
│   └── commands/
│       └── .gitkeep        # 自訂斜線指令
├── docs/
│   ├── PRD.md              # U7 產出
│   ├── user_flow.md        # U9 產出
│   └── spec.md             # U9 產出
└── src/                    # 程式碼（AI 寫，你審）
```

---

## 兩個核心觀念（U8 講述重點）

**1. 合約 vs 工單**

| | 檔案 | 內容 | 多久變一次 |
|---|------|------|-----------|
| 合約 | `CLAUDE.md` | 規矩：技術、風格、禁止事項 | 很少變 |
| 工單 | `docs/spec.md` | 這次要做什麼 | 每個專案都不同 |

**2. 金鑰安全三原則**
- 真的金鑰只放 `.env`
- `.env` 一定要寫進 `.gitignore`
- 課程結束後，把課程配發的金鑰換掉

---

## 學員初始化步驟（U8 實作用）

```bash
# 1. 取得樣板
git clone <樣板 repo 網址> my-ai-builder
cd my-ai-builder

# 2. 改成自己的
rm -rf .git && git init

# 3. 把 Day1 的 Skill 複製進來
#    把 U7 的 PRD 放進 docs/

# 4. 驗收：請 AI 讀完 CLAUDE.md 與 docs/PRD.md，
#    用它自己的話複述這個專案要做什麼
```

**最後一步是驗收：** AI 複述得對 = 你的文件夠清楚。複述錯 = 現在就修。
