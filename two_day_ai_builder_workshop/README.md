# AI Builder 兩日工作坊

> 從「會用 AI」到「會指揮 AI 產出成果」
> 12 小時（2 天 × 6 小時）｜ 授課對象：大學部學生 + 教職員 ｜ 零程式基礎可上

---

## 檔案索引

```
two_day_ai_builder_workshop/
├── 00_overview/
│   ├── course_objectives.md     ← 開課目標與宗旨、授課對象、學習目標、成果清單
│   ├── course_syllabus.md       ← 課程大綱與時間安排（兩天逐節時間表）
│   ├── materials_checklist.md   ← 素材準備清單（大方向）
│   └── school_env_checklist.md  ← 上課環境確認清單（與學校／資訊中心確認，含可轉寄的回覆表）
├── 01_day1_agent/
│   └── day1_teaching_plan.md    ← Day1 逐節教案（講述稿 + 實作步驟 + 驗收標準）
├── 02_day2_vibe_coding/
│   ├── day2_teaching_plan.md    ← Day2 兩版索引
│   ├── day2_方向一_DeepSeek.md  ← 方向一：DeepSeek 一條龍
│   └── day2_方向二_ClaudeCode.md ← 方向二：Claude Code 為核心
├── 03_templates/
│   ├── skill_template.md        ← Skill 檔模板（Day1 U2）
│   ├── claude_md_template.md    ← CLAUDE.md / AGENTS.md 模板（Day2 U8）
│   ├── day2_skill_pack.md       ← SDD repo 四個指令 + 帶進自己的 Skill + 人工版拷問清單（Day2）
│   ├── frontend_design_skills.md ← 前端設計 skill 資源包（Day2 U10/U11）
│   ├── prd_template.md          ← PRD 模板（Day2 U7）
│   ├── user_flow_template.md    ← User Flow 模板（Day2 U9）
│   ├── spec_template.md         ← 規格書模板（Day2 U9）
│   └── project_scaffold.md      ← 專案骨架說明（Day2 U8）
├── 04_slides/                   ← 主舞台簡報設計與投影片建置
└── 05_practice_navigation_kit/  ← 獨立實作導航卡教材包 + 兩日 Demo Golden Path
```

**先看這裡：** `00_overview/course_syllabus.md` 是全課程的地圖。

**要上課實作：** `05_practice_navigation_kit/README.md` 是學員／助教教材入口；火力展示、提示題與翻車備援見同資料夾的 `showcase_demo_plan.md`、`live_demo_prompt_book.md` 與 `rescue_matrix.md`。

---

## 兩天的主線

```
Day1  提示詞 → Skill 插件 → Agent → MCP    讓 AI 替我做事
        上午：DeepSeek Harness（講師 API，學生零成本）
        下午：Hermes Agent（部署一個會待命的代理）
Day2  把 Day1 的 Skill 做成產品（SDD 規格驅動）
      上午：拉 repo → 帶進自己的 Skill → /grill-with-docs 拷問 → PRD → 規格
      下午：規格 → 原型 → 美化 → 上線 → 發表
      ✅ 方向二為主案，方向一保留為備案：
        方向一  （備案）DeepSeek 一條龍 — Day2 繼續用 DeepSeek Harness，下午在裡面直接做產品
        方向二  （主案）Claude Code 為核心 — cc-switch 接同一組金鑰，下午用原型平台
```

> **兩版對照與怎麼選：`00_overview/two_track_plan.md`**（Day1 兩版完全相同）

**零花費設計：** 講師的 API 貫穿兩天，學員不需訂閱、不需信用卡。

## 必修核心（不能砍的四塊）

1. **提示詞設計 → Skill 插件**（Day1 U2，在 harness 上完成）
2. **部署自己的 Hermes Agent**（Day1 U4）
3. **問題定義 → PRD**（Day2 U7）
4. **開發介面、專案設定架構與 Skill 導入**（Day2 U8，上午第一堂）

> **Day2 單元順序：U8 → U7 → U9-1 →（午休）→ U9-2 → U10 → U11 → U12**
> 上午要用 IDE 和 skill 產文件，所以工具先教。U8/U9/U9-2/U10 內容全部保留。

## 學員帶走的七件成果

1. 自己寫的 Skill 插件
2. 裝好的現成 Skill 插件與產出
3. 運作中的 Hermes Agent（含 MCP）
4. `docs/PRD.md`（以自己的 Skill 為起點、被 `/grill-with-docs` 拷問出來的）
5. `docs/user_flow.md`
6. `docs/spec.md`
7. 部署上線的原型（公開網址）

---

## 🔴 待課程設計者決策（不是細節，是缺口）

### D-1｜課後學員用什麼？—— 目前教案沒有答案

**問題：** 講師 API 金鑰課後回收（`course_objectives.md` 第 7 節、Day1 教案都寫了「課後回收」）。
學員第二天回家打開電腦 —— **沒有金鑰、沒有訂閱，這門課就結束了。**

**直接衝擊的指標：** 成效指標表裡的「**課後一個月仍在使用（任一工具）≥ 40%**」。
以目前設計，這個數字**不可能達成**，因為學員手上沒有可用的工具。

**需要決策的三件事：**

| # | 決策 | 選項 |
|---|------|------|
| 1 | 金鑰要不要延長？ | ① 課後回收（現況）② 延長 30 天當「練習期」③ 改發每人獨立、低額度、可撤銷的金鑰 |
| 2 | 要不要教學員自己弄一組？ | 若要，U12 需要 5-8 分鐘教「申請 + 設用量上限」——**這也是一堂安全課**（避免學生課後被帳單嚇到） |
| 3 | 推薦哪條免費路線？ | ① Gemini CLI / Antigravity 免費額度（學生帳號）② 自己申請 DeepSeek key（極便宜）③ Claude / ChatGPT 免費層 —— **要實測「免費層能不能做完 Day2 的流程」** |

**建議：** Day2 U12 加一頁「**明天開始你用什麼**」（已寫進 `04_slides/slide_outline.md` Day2 #52）。
但**內容要等這三題決策完才能定稿**。

> 📌 **這一題請與設計課程的老師討論後回填。** 決策結果會同時影響：
> `course_objectives.md` 的成效指標、`materials_checklist.md` 的 A4 金鑰發放流程、Day2 U12 教案與投影片。

---

## 待講師確認（會影響教案細節）

- [x] ~~DeepSeek Harness Skill 目錄與格式~~ — ✅ 已從原始碼確認：`.agents/skills/<name>/SKILL.md`，自動偵測（見 Day1 教案附錄）
- [x] ~~harness／Hermes／Claude Code 的 Skill 格式是否共用~~ — ✅ 三者同為 `<name>/SKILL.md`，Day1 的 Skill 複製資料夾即可帶進 Day2
- [ ] **DeepSeek Harness 的金鑰在 Web UI 哪裡填** — 素材 B4 截圖
- [ ] **Fork 並凍結 SDD repo** — 見 Day2 教案附錄 B
- [ ] **Hermes Agent 實際部署方式**（本機 Docker？雲端一鍵？）— 決定 Day1 U4 的 80 分鐘夠不夠
- [ ] **Day2 主推平台**：Replit 或 Lovable 擇一，另一備援
- [ ] **`/grill-with-docs` 實測它問幾題、花多久並錄影** — U7 只給 20 分鐘，要用實測校準（決策 H）
- [ ] **cc-switch 把 DeepSeek 金鑰接進 Claude Code** 實測能對話
- [ ] 前端設計 skill 清單逐項驗證（見 `03_templates/frontend_design_skills.md`）
- [ ] **API 金鑰配發方式與用量上限**
- [ ] 每班人數與助教數（設計以 30 人 / 5 位助教為基準）
