# Day 2 教案｜方向一：DeepSeek 一條龍

> 🔸 **備案（2026-09-24 決定方向二為主案，本版保留）。** 對照見 `00_overview/two_track_plan.md`；另一版是 `day2_方向二_ClaudeCode.md`。
> Day1 兩版完全相同。本版 Day2 **繼續用 DeepSeek Harness**——從規格到產品，全部在同一個工具裡完成。
>
> 09:00 - 16:00 ｜ 6 小時 ｜ 講述 95 min / 實作 195 min / 發表 40 min
> 對應簡報：`04_slides/Day2_方向一_DeepSeek.pptx`（57 頁）。下方「規劃頁」＝實際頁碼。

**今日主線：** 換一個工作區 → 你的 Skill 已經在那裡 → 被拷問 → 規格 → **在同一個視窗裡做出產品** → 上線 → 發表
**今日終點：** 你昨天寫給 AI 用的 Skill，今天變成一個別人也能用的產品，有公開網址。

---

## 本日結構（講師必讀）

### 兩天是一條線，而且是同一個工具

```
Day1  DeepSeek Harness：把你的方法 → 寫成 Skill        （給 AI 用）
Day2  DeepSeek Harness：把你的 Skill → 做成產品         （給別人用）
```

> 「昨天你在這個工具裡寫了一個 Skill。今天打開同一個工具、換一個工作區，
> 它會跟 30 個專業 skill 並排出現在你的清單裡。你用它們把你的 Skill 逼成規格，
> 然後在同一個視窗裡把產品做出來。」

**本版的最大優點：學生今天沒有任何新工具要學。** 昨天花的學習成本，今天全部回收。

### 工具與 repo

| 項目 | 內容 |
|------|------|
| **工作台** | DeepSeek Harness Web UI（Day1 同一個） |
| **啟動** | `npx @deepseek-ai/dsh@<講師驗證過的版本> web` ——**一定要釘版本**（見附錄 B） |
| **金鑰** | Day1 已存在設定頁，**不用重設** |
| **專案 repo** | 學生**自己 fork** 的 `SDD-agent-coding-beginner`，預設分支 `workshop-2026-dsh`（講師改造版，見附錄 B） |
| **SDD 指令** | `/grill-with-docs` → `/to-spec` → `/to-tickets`，卡住時 `/workflow` |
| **產品放哪** | repo 裡的 `app/` |
| **部署** | GitHub Pages（網頁操作，不用指令） |
| **備援** | ① OpenCode（也讀 `.agents/skills/`，同一個分支直接能用）② `sdd-lite` 分支（零程式） |

### 為什麼 Day1 的 Skill 今天會自動出現

DeepSeek Harness 讀 skill 的位置之一是 **`<專案>/.agents/skills/`**。

| | 資料夾 |
|---|---|
| Day1 你的 Skill | `my-ai-builder/.agents/skills/<你的skill>/` |
| Day2 repo 的 30 個 skill | `SDD-agent-coding-beginner/.agents/skills/` |

**兩天用的是同一個資料夾名。** 把你的 Skill 複製進 repo 的 `.agents/skills/`，不用重啟就會出現——dsh 會自動監看這個資料夾。

### ⚠️ 設計限制：課程金鑰不能進產品

（兩版相同，完整說明見 `day2_方向二_ClaudeCode.md` 同名段落）

| 型態 | 做法 | 需要金鑰？ | 適合 |
|------|------|-----------|------|
| **A｜提示詞產生器** | 網頁收集輸入 → 套進你的 Skill 指示 → 一鍵複製 | ❌ | **基礎軌首選** |
| **B｜規則型工具** | Skill 的方法寫成固定規則 | ❌ | Skill 偏邏輯的人 |
| **C｜平台內建 AI** | 用原型平台自己帳號的 AI | ✅ 自己的 | 挑戰軌 |

> **本版特別推薦 A 型：** A 型就是一個靜態網頁（`app/index.html`），在 dsh 裡做得出來、雙擊就能打開、GitHub Pages 免費部署——全程不離開今天的工具，也不需要任何額外帳號。

---

## 09:00 - 09:10 暖身（規劃頁 #1–#4）

與方向二相同：昨天你做了什麼 → 今日路線 → **你的 Skill 可以幫誰？**（唸回家作業，講師當場追問）

---

# 上午半場：把 Skill 逼成規格

---

## 09:10 - 10:10 ｜U8 換一個工作區 ★ 必修核心（規劃頁 #5–#24）

### CH01 地基（#5–#12）· 09:10–09:40

**#6 同一個工具，換一個工作區**
| | 昨天 | 今天 |
|---|---|---|
| 工作區 | `my-ai-builder/` | `SDD-agent-coding-beginner/` |
| 裡面有什麼 | 你的一個 Skill | 30 個專業 skill ＋ 規範 ＋ 防線 ＋ 你的 Skill |
| 做錯了 | 你自己發現 | **權限設定與 git hook 會擋下來** |

**#7 三行指令，把工作區準備好** ★
```bash
cd SDD-agent-coding-beginner           # 課前已經 clone 好自己的 fork
git switch -c workshop/<你的名字>
git config core.hooksPath .githooks

npx @deepseek-ai/dsh@<版本> web         # 在這個資料夾裡啟動
```
> ⚠️ 昨天的 dsh 如果還開著，先在那個終端機按 `Ctrl + C` 關掉，不然埠號 3080 會衝突。

**#8 拉下來之後你會看到這些**
```
SDD-agent-coding-beginner/
├── AGENTS.md          ← AI 的專案說明書（課程合約）
├── .agents/skills/    ← 30 個 skill，今天的主角
├── .githooks/         ← 擋金鑰進版控
├── docs/              ← 今天要生出 PRD、user_flow、spec
└── app/               ← 你的產品放這裡
```

**#9 第一個坑：`main` 分支是空的**（講師已把 fork 的預設分支設成 `workshop-2026-dsh`，課堂上不會踩到；但要講，因為課後自己 clone 上游會遇到）

**#10 第二個坑：`core.hooksPath` 沒生效等於沒裝**
```bash
git config core.hooksPath    # 必須印出 .githooks
```

**#11 選擇工作區**（dsh 操作）
瀏覽器 → **選擇工作區** → 加入 `SDD-agent-coding-beginner` 這個資料夾 → 選中它。
> 選中工作區之前，對話框是不能打字的。這是 dsh 的設計：**它一定要知道自己在哪個資料夾工作。**

兩條軌：主線就是這個；終端機或 dsh 真的起不來 → `sdd-lite`（見附錄 C）。

#### 實作 U8-a（18 min）— 規劃頁 #12

| 步驟 | 時間 |
|------|------|
| 開自己的分支 | 3 min |
| `git config core.hooksPath .githooks` ＋ 驗證印出 `.githooks` | 3 min |
| 在 repo 資料夾啟動 dsh（釘版本）→ 選擇工作區 | 8 min |
| 在新工作區說「你好」——金鑰昨天就存好了 | 4 min |

**驗收：** 提示字元顯示 `workshop/<名字>`／`core.hooksPath` 印出 `.githooks`／dsh 工作區是這個 repo／AI 有回應

> 比方向二快：**不用裝新工具、不用設金鑰。** 省下的時間留給下一段。

### CH02 規範（#13–#24）· 09:40–10:10

> **本段核心：昨天在白板上寫的三條紅線，今天你看它怎麼變成電腦會自己執行的設定。**

**#14 專案裡四個關鍵位置** — `AGENTS.md`／`.agents/skills/`／`.githooks/`／`docs/` ＋ `app/`

**#15 `AGENTS.md`｜課程合約**
> 使用者當下的明確指示最高。專案文件不得擴大或改寫使用者指定的範圍。
> **AGENTS.md 是長期合約，docs/ 是這次的工單。**
（dsh 每次開工都會自動讀這份。）

**#16 權限預設之一：沙箱 `workspace-write`** ★ → 紅線 ②
- `read-only`：只能看，不能改任何東西
- **`workspace-write`：只能改工作區這個資料夾裡的東西**
- `danger-full-access`：整台電腦都能動
> 「昨天白板上寫『檔案系統只給它一個資料夾』。**今天你在選單上選 `workspace-write`，就是這句話本身。**」

**#17 權限預設之二：審批 `ask`** ★ → 紅線 ①
- **`ask`：需要審批的操作，介面會先問你**
- `never`：不問，直接做
> 「不可逆的事不無條件交出去——就是選 `ask`，然後**看清楚再按同意**。」

**#18 `.githooks/pre-commit`｜金鑰進不了版控** ★ → 紅線 ③
（與方向二相同。注意那句註解：「文件規則只能提醒；Git hook 同時約束人與任何 agent。」）

**#19 昨天的三條紅線，今天變成設定** ★★ — **這一頁停 3 分鐘。**
| 紅線 | 今天的設定 |
|------|-----------|
| ① 不可逆的事不無條件交出去 | 審批 `ask` |
| ② 權限收斂 | 沙箱 `workspace-write` |
| ③ 產出一定要驗收 | `.githooks/pre-commit` |
> 「提示詞是建議，**設定才是防線**。」

**#20 `.agents/skills/`｜30 個技能，今天只用四個** — 已經在 repo 裡，不需要下載。

**#21 有些你叫它才來，有些你叫不動** ★
| skill | frontmatter | 結果 |
|-------|-------------|------|
| `grilling` | `user-invocable: false` | 打 `/` 找不到 |
| `grill-with-docs` | `disable-model-invocation: true` | **這才是你打的** |
> dsh 讀的是**跟 Claude Code 一模一樣的兩個欄位**——這是開放標準的證據。

**#22 打一個斜線，你會看到這些** — `/grill-with-docs`、`/to-spec`、`/to-tickets`、`/workflow`

**#23 把你昨天的 Skill 帶進來** ★
```bash
cp -r ../my-ai-builder/.agents/skills/<你的skill名> .agents/skills/
```
打 `/` → 在清單裡看到你自己的 Skill。**不用重啟**，dsh 會自動發現。
> 「從 `.agents/skills` 複製到 `.agents/skills`——**連資料夾名都一樣**。你的 Skill 從昨天開始就住在一個開放標準的位置。」

#### 實作 U8-b（17 min）— 規劃頁 #24

| 步驟 | 時間 |
|------|------|
| 在 dsh 的會話權限選單，切到 `workspace-write` ＋ `ask` | 4 min |
| 打 `/`，確認看得到 `grill-with-docs` | 3 min |
| **把 Day1 的 Skill 複製進 `.agents/skills/`，打 `/` 看到它** | 5 min |
| 請 AI 讀完 `AGENTS.md`，用自己的話複述這個專案 | 5 min |

**驗收：** 權限設定正確／斜線指令出得來／**自己的 Skill 出現在清單裡**／AI 複述得對

> ⚠️ 最常見失敗：① 工作區選錯資料夾 ② Day1 的 Skill 不是 `<name>/SKILL.md` 結構 ③ 還在 `main` 分支

---

## 10:10 - 10:20 休息

---

## 10:20 - 11:20 ｜U7 被拷問 → PRD ★ 必修核心（規劃頁 #25–#35）

**與方向二完全相同**（講稿見 `day2_方向二_ClaudeCode.md` 的 U7 段），只有一處路徑不同：

- #28 輸入範例、#34 產品型態：沿用
- 所有 `.claude/skills/<你的skill>` 改讀 **`.agents/skills/<你的skill>`**

**實作 U7（38 min）：** `/grill-with-docs`（貼上「我的 Skill 叫…，想做成給…用的…」）→ 認真回答每一題（20 min）→ `/to-spec` 產 `docs/PRD.md` → 人工修改 ＋ 兩人互審

**驗收：** PRD 六段齊全／「不做什麼」至少三條／**寫明產品型態（建議 A）**／對方能複述

> 🟡 **待決策 H：** 拷問 20 分鐘是否夠，課前用 dsh 實測後校準。

---

## 11:20 - 12:00 ｜U9-1 流程與模組切分（規劃頁 #36–#41）

**與方向二相同。** 處理那一格寫：
> 「照 `.agents/skills/<你的skill>/SKILL.md` 的方法處理。」

**本版的 `/to-tickets` 特別重要**：下午是在 dsh 裡**一張票一張票做出來**，票切得好不好，直接決定下午順不順。

---

## 12:00 - 13:00 午休

> 講師掃一遍全班 PRD：**選了 C 型的人要特別確認**——本版下午是在 dsh 裡直接做，C 型需要外部平台，建議改 A 或 B，或轉挑戰軌。

---

# 下午半場：在同一個工具裡把產品做出來

**開場一句話（13:00）：**
> 「上午你用 dsh 把 Skill 逼成規格。下午你用**同一個 dsh**，一張票一張票把它做出來。」

---

## 13:00 - 13:10 ｜U9-2 讓 AI 反過來審你（規劃頁 #42）

與方向二相同：
> 「你要照這份規格實作。在開始之前，列出所有你不確定、需要我決定的地方，一次列 5 個最重要的。**不要自己猜。**」

---

## 13:10 - 14:20 ｜U10 在 dsh 裡做出原型（規劃頁 #43–#47）

**#44 為什麼先做原型** — 與方向二相同。

**#45 在同一個視窗裡做出來** ★（本版最大的不同）
在 dsh 會話裡打：
```
照 docs/spec.md，在 app/ 資料夾做出這個產品。
核心邏輯照 .agents/skills/<你的skill>/SKILL.md 的方法。
先只做 TICKET-001，做完告訴我怎麼打開來看。
```
然後：**在檔案總管裡雙擊 `app/index.html`，瀏覽器就打開了。**

> **這一刻就是 vibe coding：** 你講一句話，網頁出現在你眼前。
> 而且 AI 做的時候，**讀得到你昨天寫的 Skill**——它不是在猜你要什麼，是照你的方法做。

**迭代原則：** 一張票做完、驗收過，再做下一張。一次只改一件事。卡超過 10 分鐘照 CER 卡問 AI。

**#46 誠實檢查清單** — 與方向二相同（每個按鈕都按過？亂輸入會怎樣？重整資料還在？手機看得到？）

### 實作 U10（55 min）— 規劃頁 #47

| 步驟 | 時間 |
|------|------|
| 請 dsh 做 TICKET-001，雙擊打開驗收 | 15 min |
| 一張票一張票往下做，每張都驗收 | 25 min |
| 走完整條主線，確認真的能用 | 10 min |
| 把「跟規格不一樣的地方」記回 `spec.md` | 5 min |

**驗收：** `app/index.html` 雙擊能開／主線走得完／誠實檢查四項都過

**⚠️ 14:00 還沒有能開的畫面** → 助教介入，砍到只剩 TICKET-001。**有東西上線 > 功能完整。**

**挑戰軌：** 用 repo 裡的 `/implement` 照票實作（會走 TDD 與 code review，較重）。

---

## 14:20 - 14:30 休息

---

## 14:30 - 15:20 ｜U11 美化與部署（規劃頁 #48–#52）

**#48 很醜怎麼辦**、**#49 美化提示詞骨架** — 與方向二相同。
> 最後那句必寫：「**不要改任何功能邏輯，只改樣式。**」

**#50 推上去，然後被 hook 擋一次** ★ — 與方向二相同。
```bash
git add .
git commit -m "完成主線"
git push                  # 推到你自己的 fork —— 這就是你的作品集
```
示範手滑 `git add .env` → `🔴 擋下`。

**#51 部署到 GitHub Pages** ★（網頁操作，不用指令）
1. GitHub 右上角 **+** → **New repository** → 名稱例如 `note-digest` → **Public** → Create
2. **Add file → Upload files** → 把 `app/` 資料夾**裡面的**檔案拖進去 → Commit
3. **Settings → Pages** → Branch 選 `main`、資料夾 `/ (root)` → Save
4. 等 1–2 分鐘，網址會是 `https://<你的帳號>.github.io/note-digest/`

> 為什麼另開一個 repo：Pages 只能從根目錄或 `/docs` 部署，而你的 `docs/` 已經放了 PRD。另開一個最單純，也不用碰 GitHub Actions。

### 實作 U11（35 min）— 規劃頁 #52

| 步驟 | 時間 |
|------|------|
| 功能修整 ＋（想美化的人）給參考風格 | 12 min |
| commit ＋ push 到自己的 fork（順便被 hook 擋一次） | 8 min |
| GitHub Pages 部署，拿到公開網址 | 10 min |
| 手機打開、網址寫進 README、貼到班級共享表單 | 5 min |

**驗收：** 任何人點開都能用的網址／手機開得起來／**產品裡沒有任何課程金鑰**

**⚠️ 15:05 一到，全部去部署。** Pages 卡住 → 直接把 `index.html` 丟給助教的筆電投影，一樣能發表。

**挑戰軌：** 在自己的 fork 設 GitHub Actions，每次 push 自動部署 `app/`。

---

## 15:20 - 16:00 ｜U12 發表與作品集（規劃頁 #53–#57）

**與方向二相同**，只有作品集樹狀圖的路徑不同：

```
你的 fork（workshop/<你的名字>）
├── AGENTS.md
├── .agents/skills/<你的skill>/   ✅ Day1 寫的，Day2 用上了——而且兩天都在同一個工具裡
├── docs/PRD.md                   ✅
├── docs/user_flow.md             ✅
├── docs/spec.md                  ✅
├── app/                          ✅ 你的產品
└── README.md                     ✅ 含公開網址
```

**#55 明天開始你用什麼**（本版的答案特別好講）
- **繼續用同一個 dsh**：設定頁換成**你自己的 DeepSeek 金鑰**（很便宜），或用「自訂模型 API」接其他 OpenAI 相容的免費端點
- **或換 OpenCode ＋ 內建免費模型**：它也讀 `.agents/skills/`，打開同一個資料夾就能繼續
- 🟡 金鑰要不要延長——仍待與設計課程的老師確認（`README.md` D-1）

---

## 附錄 A：時間表速查

| 時間 | 單元 | 規劃頁 | 產出 |
|------|------|--------|------|
| 09:00 - 09:10 | 暖身 | #1–#4 | — |
| 09:10 - 10:10 | **U8** 換一個工作區 ＋ 帶進 Skill | #5–#24 | 工作區就緒、自己的 Skill 在清單裡 |
| 10:10 - 10:20 | 休息 | | |
| 10:20 - 11:20 | **U7** 被拷問 → PRD | #25–#35 | `docs/PRD.md` |
| 11:20 - 12:00 | **U9-1** 流程與模組 | #36–#41 | `docs/user_flow.md`、`spec.md` 草稿 |
| 12:00 - 13:00 | 午休 | | |
| 13:00 - 13:10 | **U9-2** 讓 AI 反審你 | #42 | `docs/spec.md` |
| 13:10 - 14:20 | **U10** 在 dsh 裡做出原型 | #43–#47 | `app/index.html` |
| 14:20 - 14:30 | 休息 | | |
| 14:30 - 15:20 | **U11** 美化與部署 | #48–#52 | 公開網址 |
| 15:20 - 16:00 | **U12** 發表與作品集 | #53–#57 | Demo ＋ repo |

---

## 附錄 B：講師課前準備

### 1. 改造 repo ★ 最先做

```bash
# 1. 在 GitHub 網頁上 fork Zenobia000/SDD-agent-coding-beginner 到課程帳號
#    （取消勾選「只複製預設分支」，因為要拿 claude 分支）
git clone https://github.com/<課程帳號>/SDD-agent-coding-beginner.git
cd SDD-agent-coding-beginner
git switch claude
git switch -c workshop-2026-dsh

# 2. skill 搬到 dsh 自動讀的位置（已確認 30 個 skill 都沒有寫死 .claude/ 路徑）
git mv .claude/skills .agents/skills

# 3. 換掉教材 repo 自己的 CLAUDE.md（它寫著「本 repo 目標是 SmartTrip FX」，會跟學生的產品打架；
#    而且 dsh 也會自動讀 CLAUDE.md）
git rm CLAUDE.md
#   把 03_templates/claude_md_template.md 填好，存成根目錄的 AGENTS.md
git add AGENTS.md

# 4. 產品的家
mkdir -p app && echo "# 你的產品放這裡" > app/README.md && git add app

# 5. Claude Code 專用設定移去當對照教材（挑戰軌：「同一個概念，別的工具怎麼寫」）
git mv .claude docs/reference-claude-code

git commit -m "chore: 改造為 DeepSeek Harness 工作坊版"
git push -u origin workshop-2026-dsh
```

然後在 GitHub 上：
- **把 fork 的預設分支設成 `workshop-2026-dsh`**（Settings → Default branch）——學生 fork 時預設只複製這一個分支，`main` 空殼的坑直接消失
- **保留原作者的 MIT 授權與 copyright notice**，課堂上講一句是誰寫的

### 2. 釘版本 ★ 方向一的生命線

dsh 目前是**開發者預覽版**（2026-09-23 發布 0.1.7-rc.1），更新很頻繁。`npx @deepseek-ai/dsh web` 不寫版本會抓**當天最新版**——開課當天剛好出新版、行為改變，全班一起卡。

- 課前選定一個版本，**完整跑兩次 Day1 ＋ Day2**
- **所有講義、步驟卡、簡報的啟動指令都寫成 `npx @deepseek-ai/dsh@<那個版本> web`**
- 開課前一週不要再換版本

### 3. 實跑驗證

- [ ] 設定頁填講師金鑰 → 能對話（截圖給素材 B4）
- [ ] **新會話的預設權限是什麼？**（dsh 的安全預設是唯讀；若 web 版預設也是唯讀，學生要先切到 `workspace-write` 才能寫檔——**這會影響 Day1 U1 的 Demo**）
- [ ] 選工作區 → 打 `/` 看得到 `grill-with-docs`，`/grilling` 打不出來
- [ ] `cp -r` 一個 Day1 風格的 Skill 進 `.agents/skills/` → 不重啟就出現
- [ ] 權限切 `workspace-write` ＋ `ask`，叫它改工作區外的檔案 → 被擋或被問（#16–#17 截圖）
- [ ] `/grill-with-docs` → `/to-spec` → `/to-tickets` 全程錄影，記錄題數與耗時（決策 H）
- [ ] 照 `spec.md` 請它做 `app/index.html`，雙擊能開（#45 示範素材）
- [ ] GitHub Pages 上傳流程走一次（#51 截圖）
- [ ] OpenCode 打開同一個分支，確認讀得到 `.agents/skills/`（備援）
- [ ] 三種產品型態各做一個最小範例

### 4. 課前發給學生

- Day1 已裝好 Node.js 與 dsh，Day2 **不用再裝任何東西**
- Day1 回家作業：**在 GitHub 網頁上 fork 講師的 repo，然後 clone 你自己的 fork**
  > 為什麼要 fork 而不是直接 clone：直接 clone 講師的 repo，最後 `git push` 會失敗——你沒有寫入權限，作品集推不上去。

---

## 附錄 C：備援

### dsh 當天起不來 → OpenCode

OpenCode 也讀 `<專案>/.agents/skills/`，**同一個 `workshop-2026-dsh` 分支不用改就能用**，而且有內建免費模型。講師課前在一台備用筆電上裝好、驗證過。

### 終端機或 Node.js 真的裝不起來 → `sdd-lite`

與方向二相同（見 `day2_方向二_ClaudeCode.md` 附錄 C）：GitHub 網頁直接讀 `DEFINE.md`，把 Day1 的 `SKILL.md` 內容貼進任何聊天 AI 當作核心邏輯說明。
