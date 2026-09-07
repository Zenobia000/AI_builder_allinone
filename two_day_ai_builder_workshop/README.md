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
│   └── materials_checklist.md   ← 素材準備清單（大方向）
├── 01_day1_agent/
│   └── day1_teaching_plan.md    ← Day1 逐節教案（講述稿 + 實作步驟 + 驗收標準）
├── 02_day2_vibe_coding/
│   └── day2_teaching_plan.md    ← Day2 逐節教案
└── 03_templates/
    ├── skill_template.md        ← Skill 檔模板（Day1 U2）
    ├── claude_md_template.md    ← CLAUDE.md / AGENTS.md 模板（Day2 U8）
    ├── day2_skill_pack.md       ← mattpocock/skills 導入 + 人工版拷問清單（Day2 U8/U7/U9）
    ├── frontend_design_skills.md ← 前端設計 skill 資源包（Day2 U10/U11）
    ├── prd_template.md          ← PRD 模板（Day2 U7）
    ├── user_flow_template.md    ← User Flow 模板（Day2 U9）
    ├── spec_template.md         ← 規格書模板（Day2 U9）
    └── project_scaffold.md      ← 專案骨架說明（Day2 U8）
```

**先看這裡：** `00_overview/course_syllabus.md` 是全課程的地圖。

---

## 兩天的主線

```
Day1  提示詞 → Skill 插件 → Agent → MCP    讓 AI 替我做事
        上午：DeepSeeker harness（講師 API，學生零成本）
        下午：Hermes Agent（部署一個會待命的代理）
Day2  上午（產文件）：IDE + 導入 skill → /grill-me 拷問 → PRD → 規格
        Cursor / Antigravity + mattpocock/skills
      下午（產程式碼）：規格 → 原型 → 開發美化 → 上線 → 發表
        Cursor + Claude Code + Replit / Lovable
```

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
4. `docs/PRD.md`（被 `/grill-me` 拷問出來的）
5. `docs/user_flow.md`
6. `docs/spec.md`
7. 部署上線的原型（公開網址）

---

## 待講師確認（會影響教案細節）

- [ ] **DeepSeeker harness 細節**：安裝方式、API 匯入位置、**插件目錄路徑**、載入方式 — 決定 Day1 上午的步驟卡（素材 B4）
- [ ] **harness 與 Hermes 的 Skill 格式是否共用** — 決定 U4 能不能直接複製檔案
- [ ] **Hermes Agent 實際部署方式**（本機 Docker？雲端一鍵？）— 決定 Day1 U4 的 80 分鐘夠不夠
- [ ] **Day2 主推平台**：Replit 或 Lovable 擇一，另一備援
- [ ] **`npx skills@latest add mattpocock/skills` 在課程網路實測**，並確認 Cursor / Antigravity 導入方式是否一致
- [ ] **`/grill-me` 實測它問幾題、花多久** — U7 只給 20 分鐘，要用實測校準
- [ ] 前端設計 skill 清單逐項驗證（見 `03_templates/frontend_design_skills.md`）
- [ ] **API 金鑰配發方式與用量上限**
- [ ] 每班人數與助教數（設計以 30 人 / 5 位助教為基準）
