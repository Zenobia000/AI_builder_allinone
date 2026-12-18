# 新增兩頁投影片草稿：為什麼學 coding agent／工具比較

> 2026-12-08｜由 plan 這邊的 session 撰寫文字，交給 deck_v2 的 session 做成投影片
> 對應學生文件：`01-mindset/deck/_archive/why-coding-agent.md`（完整說明與出處都在那裡）

## 建議位置

放在 **P28「動手前先想」之後、P29「開工」之前**，學生第一次打開 VS Code 前。符合 04_outline 0.6「器頁一定有素養頁在前」：這兩頁就是 P29 的「為什麼」。

另一個選擇：頁 B 放在 F 段 P53「Skill 帶得走」旁邊，呼應「工具會換，你不會過期」。但學生會在第一次打開工具時就想問這個問題，所以建議兩頁一起放在 P29 前。

時間：兩頁共 4 分鐘，可從 P29（6 分）或 B 段扣。

---

## 頁 A｜術｜D3｜2 分

**訊息式標題**：聊天 AI 給你答案；coding agent 跟你一起改檔案，而且每一步都留下紀錄

**頁面內容**：左右對比兩欄

| | 聊天 AI | Coding agent |
|---|---|---|
| 工作的地方 | 一個對話框 | 你電腦上的一個資料夾 |
| 改了什麼 | 重給一整段，自己比對 | 紅綠色標出改了哪幾行 |
| 改壞了 | 往上捲、複製貼上 | Git：回到任何一個版本 |
| 下次再做 | 重新解釋一次 | 做法存成 SKILL.md，下次自動讀 |

底線一句：**它本質上是一個會動手的文件編輯器。改的不只是程式：網頁、筆記、字幕、表格都可以。**

**視覺**：左欄聊天框示意圖；右欄 VS Code 截圖（檔案總管＋diff 紅綠＋原始檔控制面板）【待補截圖：課前實測 VS Code diff 畫面】。可用官方圖 https://code.visualstudio.com/assets/docs/sourcecontrol/overview/overview.png（CC BY 3.0 US，標出處）

**講者備註**：
- 學生會問「那 Cowork 呢？」：Cowork 桌面版也能讀寫你連結的資料夾，差別在版本控制。Claude Code 把 Git 當日常工作的一部分（commit、分支、PR），Cowork 官方說明沒有 Git 流程，定位是交出成品。**不要說 Cowork「不能」碰檔案或「不能」用 Git**，官方沒有這樣寫。
- Claude Code 自己的「倒轉」也不是版本控制，官方文件：長期歷史請用 Git。
- 連回素養：驗收是你的工作，而你只能驗收你看得到的東西（diff）。

**出處**：code.claude.com/docs/en/quickstart（Git）、/checkpointing；support.claude.com Cowork 說明

---

## 頁 B｜器｜D3｜2 分

**訊息式標題**：Claude Code、Codex、Copilot……本質一樣：工具會換，四個動作不會

**頁面內容**：
- 上：一排工具 logo 或名稱小卡（Claude Code／Codex／GitHub Copilot／Antigravity／Grok Build（原 Cursor）／Kiro／OpenCode），共通能力一行：**讀檔、改檔、跑指令、Git、讀 Skill：大家都會**
- 中：真正的差別三格：**用哪家的模型｜價格｜介面習慣**
- 下（強調框）：**本課程用 Claude Code**：① Skill 標準從這裡開始 ② VS Code 一個畫面看完 ③ 課程贊助額度 ④ 講師每天在用
- 最底一行小字：「但你學的不是 Claude Code，是拆解 → 對話 → 修改 → 存下來。換工具，帶得走。」

**視覺**：工具小卡一排（只用文字名稱，避免商標授權問題）＋強調框。可加小字：「光 2026 年：Cursor → Grok Build、Windsurf → Devin Desktop、Gemini CLI 個人版 → Antigravity CLI」

**講者備註**：
- 2026 年評比都說主流工具已收斂（The New Stack 2026-06-01、WWT 2026-06-26），日常工作差距很小，差在模型、價格、工作流程。
- 誠實講：Claude Code 沒有免費方案（Pro 20 美金起）；Codex、Copilot 有免費額度。課後想省錢可以用 Codex 或 Copilot，Skill 照樣帶得走（agentskills.io 支援清單）。
- 連回 Q3：工具會換，不會過期的是你的方法。可預告 P53。

**出處**：01-mindset/deck/_archive/why-coding-agent.md 表格與出處表
