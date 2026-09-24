# 雙方案規劃：方向一（DeepSeek 一條龍）vs 方向二（Claude Code 為核心）

> 建立日期：2026-09-24 ｜ ✅ **決策 J（2026-09-24）：方向二為主案，方向一保留為備案**（教案與簡報都保留、持續同步）
> 事實來源：DeepSeek Harness 原始碼（v0.1.7-rc.1，2026-09-23）、SDD repo 各分支實讀、官方使用者指南

---

## 一句話差異

| | Day1 | Day2 |
|---|---|---|
| **方向一：DeepSeek 一條龍** | DeepSeek Harness → Hermes | **DeepSeek Harness**（同一個工具，連下午的開發都在裡面做） |
| **方向二：Claude Code 為核心** | DeepSeek Harness → Hermes | **Claude Code**（cc-switch 接同一組 DeepSeek 金鑰） |

**Day1 兩版完全相同。** 差別只在 Day2 學生在哪個工作台上跑 SDD 流程。

---

## 兩版共用的部分（不管選哪個都不用改）

| 項目 | 內容 |
|------|------|
| **Day1 全部** | 教案、60 頁簡報、U1b 代理的邊界、三條紅線、3C／CER 卡 |
| **Skill 格式** | `<name>/SKILL.md`，Day1 放在 `my-ai-builder/.agents/skills/` |
| **課程主線** | Day1 把方法寫成 Skill（給 AI 用）→ Day2 把 Skill 做成產品（給別人用） |
| **SDD 指令** | `/grill-with-docs` → `/to-spec` → `/to-tickets`，卡住時 `/workflow`——**兩個工具都支援 `/名字` 呼叫** |
| **frontmatter 那一課** | `grilling` 叫不動、`grill-with-docs` 才是你打的——**dsh 與 Claude Code 讀的是同樣的兩個欄位** |
| **U7 拷問** | 三條規矩、七件事、人工版 15 題備援 |
| **產品三型態** | A 提示詞產生器／B 規則型／C 平台內建 AI；課程金鑰不進產品 |
| **紅線 ③** | `.githooks/pre-commit` 擋 `.env`——**git 層，跟工具無關**，簡報「被 hook 擋一次」兩版通用 |
| **課後工具（決策 I 的建議答案）** | **OpenCode ＋ 內建免費模型**：同時讀 `.claude/skills/` 與 `.agents/skills/`，兩版的 repo 都能直接打開 |
| **SDD repo 的兩件必改事項** | ① fork 並凍結版本 ② **把根目錄的 `CLAUDE.md` 換成課程合約**（見下方「共同問題」） |

---

## ⚠️ 兩版共同的問題：repo 根目錄的 `CLAUDE.md` 會跟學生的產品打架

`claude` 分支根目錄的 `CLAUDE.md` 是**教材 repo 自己的契約**，裡面寫著：

> 本 repo 的最高目標有兩個……讓學生照 `BUILD.md` 完成本課專屬的 SmartTrip FX。
> 第二冊固定題目 SmartTrip FX、固定 Python 3.11+ standard library CLI……
> **不要在本 repo 預先建立 `docs/agents/project.md`**……

學生拿這個 repo 做**自己的產品**時，AI 每次開工都會先讀到這份：「這個專案的目標是 SmartTrip FX、題目是固定的」。學生說「我要把我的筆記整理 Skill 做成網頁」，AI 手上的合約跟任務是矛盾的。

**而且 DeepSeek Harness 也會自動讀 `CLAUDE.md`**（它預設讀 `AGENTS.md` 與 `CLAUDE.md`），所以方向一一樣躲不掉。

**解法（兩版都要做）：** fork 裡刪掉根目錄的 `CLAUDE.md`，換成課程合約——模板在 `03_templates/claude_md_template.md`（已改寫成本課專用、兩版通用）。

---

## 差異對照

| 項目 | 方向一：DeepSeek 一條龍 | 方向二：Claude Code 為核心 |
|------|----------------------|--------------------------|
| **Day2 工作台** | DeepSeek Harness Web UI（Day1 同一個） | Claude Code CLI |
| **Day2 學生要新裝的東西** | **無**（Node.js 與 dsh Day1 已經有了） | Claude Code、cc-switch |
| **金鑰** | dsh 設定頁已存好，不用重設 | cc-switch 把同一組 DeepSeek 金鑰接進 Claude Code |
| **repo 分支（講師 fork 後）** | `workshop-2026-dsh`（由 `claude` 分支改造） | `workshop-2026-cc`（`claude` 分支原樣凍結） |
| **repo 裡的 skill 放在** | `.agents/skills/`（dsh 自動讀） | `.claude/skills/`（Claude Code 讀） |
| **帶進自己的 Skill** | `.agents/skills/` → `.agents/skills/`——**兩天同一個資料夾名** | `.agents/skills/` → `.claude/skills/`——換資料夾名 |
| **專案說明書** | `AGENTS.md`（課程合約） | `CLAUDE.md`（課程合約，同一份內容） |
| **紅線 ① 不可逆的事** | **審批政策 `ask`**：危險操作介面會先問你 | `hooks/guard-bash.py`：Bash 指令被攔截 |
| **紅線 ② 權限收斂** | **沙箱 `workspace-write`**：只能寫工作區資料夾——字面上就是「只給它一個資料夾」 | `settings.json` 的 `deny` 清單 |
| **紅線 ③ 產出驗收** | `.githooks/pre-commit`（相同） | `.githooks/pre-commit`（相同） |
| **「紅線變程式」怎麼教** | **紅線變成設定**：在介面上選權限預設，一眼看得懂 | **紅線變成程式**：打開 JSON 與 Python 檔看 |
| **Day2 下午怎麼做產品** | **在 dsh 裡直接做**：AI 讀得到你的 Skill，寫出 `app/`，瀏覽器打開就能看 | 原型平台（沿用原規劃），或在 Claude Code 裡直接做 |
| **部署** | GitHub Pages（免費，用已有的 GitHub 帳號） | 原型平台一鍵部署，或 GitHub Pages |
| **課後學生繼續用** | 同一個 dsh，換成**自己的金鑰**或**自訂端點接免費模型**；或 OpenCode | OpenCode（Claude Code 要付費） |
| **簡報** | `Day2_方向一_DeepSeek.pptx`（57 頁） | `Day2_方向二_ClaudeCode.pptx`（57 頁） |
| **主要風險** | **開發者預覽版**（前天才出 rc），當天出 bug 沒人能救 | Claude Code ＋ 第三方模型的相容性要實測；終端機門檻 |
| **最大優點** | 兩天一個工具、Web UI 最友善、Skill 連續性最直觀 | 最成熟、hooks 真的會擋、業界標準、簡報已做好 |

---

## 方向一：DeepSeek 一條龍

### 核心體驗

> 「昨天你在這裡寫了一個 Skill。今天打開同一個工具、換一個工作區，它跟 30 個專業 skill 並排出現在你的清單裡。你用它們把你的 Skill 逼成規格，然後在同一個視窗裡把產品做出來。」

### 已從原始碼確認可行的部分

| 需要的東西 | dsh 能不能做到 | 依據 |
|-----------|--------------|------|
| 開到指定專案資料夾 | ✅ 從該資料夾啟動 → Web UI 點「選擇工作區」 | 使用者指南 |
| 自動讀 repo 裡的 skill | ✅ `<專案>/.agents/skills/` 自動讀、自動監看 | skills 子系統文件 |
| `/grill-with-docs` 斜線呼叫 | ✅ 支援 `/名字`；`disable-model-invocation`、`user-invocable` 兩欄位與 Claude Code 相同 | skills 子系統文件 |
| 把 skill 從 `.claude/skills` 搬過去 | ✅ 30 個 skill **沒有任何一個寫死 `.claude/` 路徑** | 實際 grep |
| 讀專案說明書 | ✅ 自動讀 `AGENTS.md` 與 `CLAUDE.md` | agent-instructions 套件 |
| 權限收斂 | ✅ 沙箱 `read-only`／`workspace-write`／`danger-full-access` | permission-presets 設定 |
| 危險操作先問 | ✅ 審批政策 `ask`／`never` | user-approval 設定 |
| 寫程式、做網頁 | ✅ 讀寫檔案、執行指令、子代理、計畫 | 使用者指南、aiposthub 教學（實作了一個待辦清單網頁） |
| 換成其他模型 | ✅ 內建 anthropic／openai／Kimi／GLM；自訂 OpenAI 相容端點 | providers 使用者指南 |

### 講師要做的 repo 改造（一次性）

```bash
# 在講師 fork 裡，從 claude 分支開出方向一專用分支
git switch claude
git switch -c workshop-2026-dsh

# 1. skill 搬到 dsh 自動讀的位置
git mv .claude/skills .agents/skills

# 2. 換掉教材 repo 自己的 CLAUDE.md，改成課程合約
git rm CLAUDE.md
cp <本課 03_templates/claude_md_template.md 的內容> AGENTS.md
#   （填好後 git add AGENTS.md）

# 3. 產品程式碼的家
mkdir -p app && echo "# 你的產品放這裡" > app/README.md

# 4. Claude Code 專用的設定改名保留，當挑戰軌的「別的工具怎麼寫」對照教材
git mv .claude docs/reference-claude-code

git commit -m "chore: 改造為 DeepSeek Harness 工作坊版"
git push -u origin workshop-2026-dsh
```

### 必做的風險控管

| 風險 | 對策 |
|------|------|
| **當天 npm 上出新版，行為改變** | **所有講義與簡報的啟動指令都釘版本**：`npx @deepseek-ai/dsh@<講師驗證過的版本> web`。這一條是方向一的生命線 |
| dsh 當天整個起不來 | 備援：**OpenCode**——它也讀 `.agents/skills/`，同一個分支直接能用 |
| npx 在學校網路很慢 | dsh 有 Windows 桌面版（alpha）可以課前發安裝檔；或課前 Office Hour 先跑過一次 npx 把快取建好 |
| 預覽版文件少，學生問到講師答不出 | 講師課前把 Day2 流程完整跑兩次，把每個畫面截下來做步驟卡 |

### 方向一課前驗證清單

- [ ] 用**釘死的版本**，在乾淨的 Windows 上完整跑一次 Day1 ＋ Day2
- [ ] 設定頁填講師金鑰 → 能對話（截圖給 B4）
- [ ] 改造後的 `workshop-2026-dsh` 分支：選工作區 → 打 `/` 看得到 `grill-with-docs`
- [ ] 確認 `/grilling` **打不出來**（frontmatter 那一課要成立）
- [ ] 把一個 Day1 風格的 Skill `cp -r` 進 `.agents/skills/` → 不重啟就出現在清單
- [ ] 權限預設切到 `workspace-write` ＋ `ask`，叫它刪工作區外的檔案 → 被擋或被問（紅線示範截圖）
- [ ] `/grill-with-docs` → `/to-spec` → `/to-tickets` 全程錄影，記錄題數與耗時（決策 H）
- [ ] 在 dsh 裡照 `spec.md` 做出 `app/index.html`，雙擊能開
- [ ] GitHub Pages 上傳流程走一次，拿到網址

---

## 方向二：Claude Code 為核心

### 核心體驗

> 「昨天你在 DeepSeek Harness 寫了一個 Skill。今天換一個工具——業界最常用的那個——把資料夾複製過去，一個字都不用改，它就出現在清單裡。這證明你寫的是開放標準，不屬於任何一家。」

（這版的教學亮點正是**換工具**：呼應課程原則「同一組概念可以換載體，換的時候你不會慌」。）

### 講師要做的 repo 改造（一次性）

```bash
git switch claude
git switch -c workshop-2026-cc

# 唯一必改：換掉教材 repo 自己的 CLAUDE.md，改成課程合約
git rm CLAUDE.md
cp <本課 03_templates/claude_md_template.md 的內容> CLAUDE.md
#   （填好後 git add CLAUDE.md）

mkdir -p app && echo "# 你的產品放這裡" > app/README.md

git commit -m "chore: 課程合約取代教材 CLAUDE.md"
git push -u origin workshop-2026-cc
```

`.claude/` 其餘一律不動——`settings.json` 的 deny、`hooks/`、30 個 skill 都是現成的教材。

### 方向二課前驗證清單

- [ ] cc-switch 把 DeepSeek 金鑰接進 Claude Code → 能對話
- [ ] 打 `/` 看得到 `grill-with-docs`，`/grilling` 打不出來
- [ ] 把一個 Day1 風格的 Skill 從 `.agents/skills/` 複製到 `.claude/skills/` → 出現在清單
- [ ] 叫它讀 `.env` → 被 deny 擋；叫它 `rm -rf` → 被 `guard-bash.py` 攔（紅線示範截圖）
- [ ] `/grill-with-docs` → `/to-spec` → `/to-tickets` 全程錄影（決策 H）
- [ ] 主推原型平台定案，免費額度能做完 U10

---

## 簡報

三個檔都已做好（2026-09-24）：

| 檔案 | 頁數 | 說明 |
|------|------|------|
| `Day1_讓AI替我做事.pptx` | 60 | **兩版共用**。決策 C 已定案，#35 改為實際路徑 `.agents/skills/<名字>/SKILL.md`；回家作業改成「fork＋clone」；「金鑰留著」改成兩版通用的說法 |
| `Day2_方向一_DeepSeek.pptx` | 57 | 紅線用**權限設定**教；下午在 dsh 裡直接做 `app/`；GitHub Pages 部署 |
| `Day2_方向二_ClaudeCode.pptx` | 57 | 紅線用 **hooks 與 settings.json** 教；下午用原型平台 |

**Day2 兩版頁碼完全對齊**：24 頁完全相同、12 頁標題不同、21 頁標題相同但內容不同（路徑、指令、工具名）。
兩個檔由同一支 `_build/build_day2.py` 產生（參數 `dsh`／`cc`），**改共用的頁，兩版一起更新**。
逐頁對照見 `04_slides/slide_outline.md`。

**還要補的只剩實機截圖**：Day1 #35 三個步驟、#45 Hermes 設定檔；方向一 #11 選擇工作區、#16–#17 權限設定畫面。

---

## 怎麼選

> ✅ **已決定：方向二為主案。** 選擇理由之一：上課用學校電腦（有還原卡），工具由資訊中心預裝，方向一「Day2 不用重設金鑰」的優勢已不存在。
> 方向一保留為備案——例如 Claude Code 搭配 DeepSeek 實測不相容時，可整套切換。

**選方向一，如果：**
- 你最在乎的是**新手友善**與**Skill 連續性的體驗**——兩天一個工具，昨天的 Skill 今天就在那裡
- 你願意**課前完整預演兩次**，並接受「釘版本」這個紀律
- 你想讓學生課後**繼續用同一個工具**（換自己的金鑰或接免費模型）

**選方向二，如果：**
- 你想教**業界標準工具**，學生實習直接用得上
- 你要**現場示範 hooks 真的擋下來**（打開 Python 檔看它怎麼攔）
- 你不想把兩天都押在一個預覽版上
- 學生群裡有一定比例有程式基礎

**我的看法：** 上次我偏向方向二，這次查完原始碼後，**方向一比我原本評估的可行很多**——skill 目錄、斜線呼叫、frontmatter 欄位、權限模型全部對得上，而且權限預設把「三條紅線」講得比 JSON 更直觀。方向一剩下唯一真正的風險是**預覽版的穩定性**，而它可以靠「釘版本 ＋ 完整預演 ＋ OpenCode 備援」壓下來。

**所以決定的關鍵只有一個：你有沒有時間在開課前，用釘死的版本把方向一完整跑兩次。** 有 → 方向一；沒有 → 方向二。

**建議決定時間：錄 `/grill-with-docs` 示範影片之前。** 兩版的介面不同，錄影、截圖、步驟卡都要跟著選定的方向做。

---

## 文件對照

| 文件 | 方向一 | 方向二 | 共用 |
|------|--------|--------|------|
| Day1 教案 `01_day1_agent/day1_teaching_plan.md` | | | ✅ |
| Day2 教案 | `02_day2_vibe_coding/day2_方向一_DeepSeek.md` | `02_day2_vibe_coding/day2_方向二_ClaudeCode.md` | |
| 課程合約模板 `03_templates/claude_md_template.md` | 存成 `AGENTS.md` | 存成 `CLAUDE.md` | ✅ 內容相同 |
| Skill 包 `03_templates/day2_skill_pack.md` | | | ✅（路徑差異有標註） |
| Day1 簡報 | | | ✅ |
| Day2 簡報 | `Day2_方向一_DeepSeek.pptx` | `Day2_方向二_ClaudeCode.pptx` | 同一支腳本產生 |
