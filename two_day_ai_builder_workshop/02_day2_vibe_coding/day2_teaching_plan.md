# Day 2 教案｜把你的 Skill 變成產品（兩版）

> ✅ **方向二為主案，方向一保留為備案**（2026-09-24 決定）。對照見 `00_overview/two_track_plan.md`

| 版本 | 檔案 | Day2 工作台 | 簡報 |
|------|------|-----------|------|
| 方向一：DeepSeek 一條龍（**備案**） | [`day2_方向一_DeepSeek.md`](day2_方向一_DeepSeek.md) | DeepSeek Harness（跟 Day1 同一個） | `04_slides/Day2_方向一_DeepSeek.pptx` |
| **方向二：Claude Code 為核心（主案）** | [`day2_方向二_ClaudeCode.md`](day2_方向二_ClaudeCode.md) | Claude Code ＋ cc-switch | `04_slides/Day2_方向二_ClaudeCode.pptx` |

## 兩版相同的部分

- 時間表（U8 → U7 → U9-1 →〔午休〕→ U9-2 → U10 → U11 → U12）
- 課程主線：Day1 把方法寫成 Skill → **Day2 把 Skill 做成產品**
- SDD 指令：`/grill-with-docs` → `/to-spec` → `/to-tickets`，卡住時 `/workflow`
- U7 拷問的三條規矩、七件事、人工版 15 題備援
- 產品三型態（A 提示詞產生器／B 規則型／C 平台內建 AI），課程金鑰不進產品
- 紅線 ③ `.githooks/pre-commit`、發表格式、作品集檢查

## 兩版不同的地方（摘要）

| | 方向一 | 方向二 |
|---|---|---|
| 學生 Day2 要新裝的東西 | 無 | Claude Code、cc-switch |
| repo 分支 | `workshop-2026-dsh` | `workshop-2026-cc` |
| skill 位置 | `.agents/skills/`（兩天同一個名字） | `.claude/skills/` |
| 紅線 ①② | dsh 權限設定（審批 `ask`、沙箱 `workspace-write`） | `hooks/guard-bash.py`、`settings.json` deny |
| 下午做產品 | 在 dsh 裡直接做 `app/`，GitHub Pages 部署 | 原型平台（沿用原規劃） |
