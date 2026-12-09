
# 研究結果：(A) 網站實作題設計 ＋ (B) 課堂 Claude 環境與 API 額度設定

> 查證日期：2026-12-07。標 **[已驗證]** 的是我這次實際打開過的頁面；標 **[未驗證]** 的只來自搜尋摘要、第三方網站，或是我自己的推估。

---

## 先講結論

1. **學生用的介面：VS Code 擴充套件為主，CLI 為輔。不要用 Claude Desktop 的 Code 分頁。** Desktop 的 Code 分頁要付費訂閱，也不讀 API key。如果老師是用 API 額度贊助，Desktop 這條路走不通。
2. **發額度的方式建議用「Console 邀請成員（Claude Code 角色）」**。學生用瀏覽器登入就好，老師不用發 key，課後把成員移除，key 就會失效。
3. **模型一定要指定 Sonnet。** 在 API 帳號下，Claude Code 的預設模型是 **Opus 5.5**，單價是 Sonnet 5.5 的 2 倍。
4. **網站部署首推 Netlify Drop（拖曳上傳）。** 但教室共用同一個對外 IP，匿名上傳可能撞到「每個 IP 3 個」的上限，所以要請學生先註冊帳號再上傳。
5. **網站統一題目：虛構在地小店的一頁式網站**，大家同步做。自由練習：個人求職作品集。

---

# (A) 網站實作題設計

## A1. 候選題目

| 題目 | 業界真實感 | 優點 | 風險 |
|---|---|---|---|
| **1. 在地小店一頁式網站**（虛構咖啡店或選物店） | 高。接案、行銷、品牌職缺最常碰到的需求 | 老師可以發一份統一的 brief 和素材包，全班產出能對照比較；很適合示範「需求 → brief → 設計 → 迭代」 | 學生跟題目的情感連結比較弱 |
| **2. 個人求職作品集／履歷網站** | 很高。畢業馬上用得到 | 帶得走、動機強 | 每個人內容不同，課堂沒辦法同步；學生常常拿不出內容；有個資風險 |
| **3. 社團招生／活動報名頁** | 中 | 很貼近學生生活 | 比較像學校作業，跟「業界接軌」的定位比較遠 |

**建議：統一題目用 1（老師示範，學生跟做），自由練習用 2（學生把同一套流程和自己沉澱的 SKILL.md 套到自己的作品集上）。** 這樣剛好對應「老師先帶標準題目，學生再實作」的設計。第 2 題要提醒學生不要放電話、住址、學號。

## A2. 示範順序（每一步都給學生「可以直接複製」的提示詞）

| 步驟 | 要教的觀念 | 課堂動作／範例提示詞 | 時間 |
|---|---|---|---|
| 0. 拆解流程 | 先想清楚再動手 | 先在白板上拆：目標客群、頁面區塊、行動呼籲（CTA）、素材 | 5 分 |
| 1. One-shot | 讓大家看到「一句話」的極限 | `幫我做一個咖啡店網站` → 產出通常很樣板，拿來做反面教材 | 5 分 |
| 2. 用 brief 下指令 | 給 AI 情境、限制、素材 | `請讀 brief.md 和 assets/ 資料夾，先提出版面規劃和配色字體方案，等我確認後再寫 index.html`（先規劃再動手，也可以用 Plan mode） | 15 分 |
| 3. 加上官方 skill | 「裝 skill = 請了一位專家」 | `/plugin install frontend-design@claude-plugins-official`，接著 `用 frontend-design skill 重新設計首頁` | 10 分 |
| 4. 看截圖迭代 | 用眼睛驗收，具體回饋 | 打開瀏覽器看結果，截圖後存成檔案，提示詞寫「看 screenshot.png，手機版 hero 文字太擠，菜單改成卡片式」。在 VS Code 面板可以直接拖曳圖片，或用 `@檔名` 引用 | 20 分 |
| 5. 部署上線 | 從作業變成作品 | Netlify Drop（見 A4） | 10 分 |
| 6. 沉澱成 SKILL.md | 這一段是整堂課的核心 | `把我們剛剛的流程（brief 欄位、確認規劃、設計原則、截圖迭代檢查表）整理成 ~/.claude/skills/landing-page/SKILL.md`；也可以裝 `skill-creator@claude-plugins-official` 來協助 | 10 分 |

已驗證的事實：
- `frontend-design` 和 `skill-creator` 都在 Anthropic 官方 marketplace `claude-plugins-official`，頁面上標示「Anthropic verified」；frontend-design 頁面顯示安裝數 1,134,112。**[已驗證]** https://claude.com/plugins/frontend-design 、https://claude.com/plugins/skill-creator
- frontend-design 的 SKILL.md 重點：先講清楚產業、受眾、目的；避免「數字＋漸層」這類樣板 hero；最多 1～2 種字體；動畫要克制；文案用白話和主動語態；要做響應式和無障礙檢查。可以直接當成「怎麼判斷一個好 skill」的教材。**[已驗證]** https://raw.githubusercontent.com/anthropics/skills/main/skills/frontend-design/SKILL.md
- 第一次開互動式終端機時，Claude Code 會自動加入官方 marketplace。在 VS Code 輸入 `/plugins` 也可以安裝。**[已驗證]** https://code.claude.com/docs/en/discover-plugins
- 個人 skill 的路徑是 `~/.claude/skills/<name>/SKILL.md`，專案 skill 是 `.claude/skills/<name>/SKILL.md`。新增後在同一個 session 內就會生效，不用重開。frontmatter 只建議寫 `description`。**[已驗證]** https://code.claude.com/docs/en/skills
- 你想教的「把 skill 來源丟給 AI，請它幫你裝」可行：裝 plugin 用 `/plugin install <名稱>@<marketplace>`，或用 `/plugin install X --marketplace owner/repo`（需要 v2.1.275 以上）。如果只是單一 SKILL.md，請 Claude 放到 `~/.claude/skills/` 就可以。**[已驗證]** 同上兩頁

## A3. 課前要準備的素材（放進 handbook repo 的 `exercises/01-website/`）

```
exercises/01-website/
├── .claude/settings.json      # {"model": "sonnet"} — keep everyone on Sonnet
├── brief.md                   # standard brief (template + filled example)
├── content/copy.md            # sample copy: story, menu, hours, FAQ (fictional)
├── assets/                    # 6–8 images, pre-compressed (<500KB each), ASCII filenames
├── references.md              # 2–3 reference sites + "what to borrow"
└── checklist.md               # acceptance checklist for screenshot iteration
```

- **brief.md 欄位**：品牌名稱和一句話定位、目標客群、這頁要達成的一個目標（例如「訂位」或「加 LINE」）、必要區塊、語氣三個形容詞、禁止事項、素材清單、驗收標準（手機版、載入速度）。
- **文案**：用虛構店家，例如「巷口烘豆所」。範例裡不要出現真實店名、商標或地址。
- **圖片**：建議老師自己拍，或用 AI 生成。如果用圖庫，要先確認授權條款。**[未驗證]** 這次沒有查各圖庫目前的條款。
- **參考網站**：由老師挑 2～3 個並寫下「要學它哪一點」。我這次沒有驗證具體的網站或圖庫網址，所以不列出來。
- **checklist.md**：手機寬度 375px 不能橫向捲動、CTA 在第一屏就看得到、對比度、圖片有 alt、字體不超過 2 種。

## A4. 部署方式比較（2026-12 狀態）

| 方式 | 需要帳號？ | 匿名網址保留多久 | 對非資工學生的難度 | 評語 |
|---|---|---|---|---|
| **Netlify Drop**（app.netlify.com/drop） | 不用帳號也能上線 | **1 小時內要認領** | 最低（瀏覽器拖曳） | **首選** |
| Cloudflare Drop（cloudflare.com/drop） | 不用帳號也能開始 | 預覽網址維持 1 小時 | 低 | 備案 |
| Vercel Drop（vercel.com/drop） | 不用帳號也能開始 | 由伺服器決定，頁面會倒數 | 低 | 備案；每次拖曳都會建立新專案 |
| Vercel CLI `vercel deploy --temporary` | 不用 | 同上 | 中（要 Node.js／npx） | 不建議當天用 |
| GitHub Pages | 要 GitHub 帳號，Free 方案必須是 public repo | 永久 | 中高（要 git） | 適合當回家作業，可以跟 handbook repo 串起來 |

已驗證的依據：
- Netlify：Drop 是「no account required」；CLI 匿名部署 `netlify deploy --allow-anonymous` 要「claim within one hour」；登入後拖曳也可以自動 build。**[已驗證]** https://docs.netlify.com/deploy/create-deploys/
- Netlify 2026-07 改版：「Keep dropping」可以更新同一個網址；只有需要 build 的框架專案才會要求登入。**[已驗證]** https://www.netlify.com/changelog/2026-07-27-netlify-drop-refresh/
- Cloudflare Drop 不需要帳號，預覽「stays live for 1 hour」；只支援靜態檔案。**[已驗證]** https://developers.cloudflare.com/changelog/post/2026-07-08-cloudflare-drag-and-drop/
- Vercel：temporary 部署一定會過期，匿名拖曳單一檔案上限 100 MB、總量上限 1 GB。**[已驗證]** https://vercel.com/docs/deployments/deploy-without-logging-in 、https://vercel.com/docs/cli/deploy
- GitHub Pages：Free 方案必須是 public repo；入口檔是 `index.html`；推送後最多 10 分鐘生效。**[已驗證]** https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site

**Netlify Drop 課堂步驟：**
1. **課前**請學生用 Google 或 GitHub 帳號註冊 Netlify，避開下面說的 IP 上限問題。
2. 請 Claude 確認：`確認 index.html 在資料夾最上層、所有路徑都是相對路徑、圖片檔名沒有中文和空白`。
3. 打開 app.netlify.com/drop，把**整個網站資料夾**拖進去，不是拖它的上一層資料夾。
4. 拿到網址後，用手機打開驗收；有需要就改網站名稱。
5. 之後要更新，就再拖一次到同一個專案（「Keep dropping」）。

**常見坑：**
- **教室共用 IP**：Netlify 自己的部落格說，2022 年起匿名網站限制每個 IP 3 個，認領時間也從 24 小時縮成 1 小時。全班從同一個校園 IP 出去，第 4 個人之後可能會失敗。**[未驗證：只看到搜尋摘要]** https://www.netlify.com/blog/thirteen-years-of-netlify-drop 。對策是課前就註冊帳號。
- 忘記在 1 小時內認領，網站會被刪掉。
- 拖錯資料夾層級，結果網頁顯示 404。
- 路徑寫成 `C:\...` 絕對路徑，或檔名大小寫不一致（Windows 上看得到圖，上線後就破圖）。
- 中文或含空白的檔名。
- 圖片沒壓縮，手機開起來很慢。

## A5. 網站單元時間分配（約 100 分鐘）

| 段落 | 時間 |
|---|---|
| 老師示範步驟 0～3 | 30 分 |
| 學生照統一 brief 跟做（步驟 2～4） | 40 分 |
| 部署＋互相用手機看 | 15 分 |
| 沉澱 SKILL.md＋說明回家作業（用自己的 skill 做作品集） | 15 分 |

---

# (B) 課堂 Claude 環境設定（老師贊助 API 額度）

## B1. 三種介面比較（Windows）

| 介面 | 可以用 Console／API key？ | 要付費訂閱？ | 給非資工學生用 |
|---|---|---|---|
| **Claude Code CLI**（原生 Windows） | 可以。`ANTHROPIC_API_KEY`、`apiKeyHelper`、Console 登入都支援 | 不用 | 可以，但終端機的門檻比較高 |
| **VS Code 擴充套件** | 可以。官方寫「a Claude Console account works, and no API key is required」；也支援 `ANTHROPIC_API_KEY`（要讓 VS Code 繼承到環境變數） | 不用 | **推薦**：有圖形介面、diff 檢視，可以拖曳圖片 |
| **Claude Desktop 的 Code 分頁** | **不行**。官方寫 Desktop「do not call apiKeyHelper or read these environment variables: they use OAuth」 | **要**。「Claude Code requires a Pro, Max, Ultra, Team, or Enterprise subscription」 | 用 API 贊助時不適用 |

出處 **[已驗證]**：
- https://code.claude.com/docs/en/authentication （驗證優先順序：雲端供應商 > `ANTHROPIC_AUTH_TOKEN` > `ANTHROPIC_API_KEY` > `apiKeyHelper` > … > 訂閱 OAuth；以及 Desktop 不讀 env 那句）
- https://code.claude.com/docs/en/vs-code （VS Code 1.94.0 以上；擴充套件內含 CLI，但不會把 `claude` 加進 PATH；「Anthropic Console (no API key)」按鈕需要 v2.1.324 以上）
- https://code.claude.com/docs/en/desktop-quickstart

補充：Console 工作區文件裡出現「Claude Code or Claude Desktop usage when a member signs in with a Claude Console account」這句話，暗示 Desktop 也許能用 Console 登入，但 Desktop quickstart 明寫需要訂閱。**[未驗證、說法互相衝突]** 課堂上不要賭這條路。

## B2. Windows 安裝（官方指令）**[已驗證]** https://code.claude.com/docs/en/setup

- PowerShell：`irm https://claude.ai/install.ps1 | iex`
- CMD：`curl -fsSL https://claude.ai/install.cmd -o install.cmd && install.cmd && del install.cmd`
- WinGet：`winget install Anthropic.ClaudeCode`（不會自動更新）
- 安裝完要**開一個新的終端機**再執行 `claude --version`；有問題就跑 `claude doctor`。
- 系統需求：Windows 10 1809 以上、4 GB 以上記憶體，不需要系統管理員權限。台灣在支援地區名單內 **[已驗證]** https://www.anthropic.com/supported-countries
- **Git for Windows：官方定位是可選但建議安裝。** 沒裝的話，Claude Code 會改用 PowerShell 工具執行指令；有裝才有 Bash 工具。**我的建議是課前就請學生裝好**，因為之後放 GitHub Pages、clone handbook 都會用到。
- 常見錯誤：在 PowerShell 裡跑 CMD 指令會出現「`&&` is not a valid statement separator」；反過來在 CMD 跑 PowerShell 指令會出現「'irm' is not recognized」；PATH 沒更新的話，重開終端機就好。

## B3. 發額度的兩種做法

### 做法 1（推薦）：把學生邀請成 Console 組織成員
1. 在 Console 加值（API 沒有免費額度，最低購買 US$5）。**[已驗證]** https://platform.claude.com/docs/en/about-claude/pricing
2. 到 platform.claude.com/settings/members 選「Invite to organization」，大量邀請學生，**角色選「Claude Code」**（只能建立 Claude Code 用的 key）。**[已驗證]** https://code.claude.com/docs/en/authentication
3. 學生接受邀請後，在 CLI 用 `/login` 或在 VS Code 選 Console 登入。第一次登入時，系統會自動建立「Claude Code」工作區，並幫每個人產生一把 key。**[已驗證]** https://platform.claude.com/docs/en/manage-claude/workspaces
4. 設定上限：
   - 工作區月度花費上限：到 platform.claude.com/spending/spend-limits，在 Workspace limits 選工作區，再按 Set limit。也可以設 email 通知。**[已驗證]** 同上。
   - 速率上限：到 platform.claude.com/spending/rate-limits，選工作區，再按 Edit。**[已驗證]**
   - **個人上限**：文件寫 Claude Code 工作區「is the only workspace that supports per-user monthly spend limits」**[已驗證：這句原文存在]**，但我沒找到 Console 介面上在哪裡設；另一份文件也寫 Spend Limits API 只開放給 Enterprise。**[未驗證：介面位置]** 課前要自己實測。
5. 課後把成員移除，他們的 Claude Code key 就會失效。**[已驗證]**
6. 每個人的花費可以在 platform.claude.com/claude-code 的儀表板看。**[已驗證]** https://code.claude.com/docs/en/costs

優點：不用發 key、不怕 key 外洩、可以看每個人的用量。缺點：學生要在課前收信並接受邀請。

### 做法 2（備案）：老師自己發 key
1. 建立工作區，例如「AIBuilder-1207」（每個組織預設最多 1,000 個工作區），設定花費上限和速率上限，在裡面產生 key。**[已驗證]**
2. 想要「每人各自一個上限」，就一人一個工作區，各自設上限。**[推論，沒有實測]**
3. 學生端（PowerShell）：`setx ANTHROPIC_API_KEY "sk-ant-..."`，然後**重開** VS Code 和終端機。第一次啟動時 Claude Code 會問要不要使用這把 key，要選同意。**[已驗證：env 的優先順序和需要確認這兩點]**；`setx` 的做法是我的建議。
4. 課後撤銷所有 key。
5. 風險：學生把 key 貼進 GitHub repo 或聊天群組。handbook 裡要用 `.gitignore` 範例＋明文警告。

## B4. 模型選擇與成本

價格（每百萬 tokens，**[已驗證]** https://platform.claude.com/docs/en/about-claude/pricing ）：

| 模型 | 輸入 | 輸出 | 快取讀取 |
|---|---|---|---|
| Opus 5.5 | $4 | $20 | $0.20 |
| **Sonnet 5.5** | $2 | $10 | $0.10 |
| Haiku 5.5（≤100k） | $0.10 | $0.50 | $0.01 |

- **API 帳號預設是 Opus 5.5。** 「Pro, Max, Ultra, Team, Enterprise, and Anthropic API: defaults to Opus 5.5」**[已驗證]** https://code.claude.com/docs/en/model-config
  - 對策：在練習 repo 的 `.claude/settings.json` 寫 `{"model": "sonnet"}`；或請學生在 session 裡下 `/model sonnet`。
  - 想強制鎖定模型，要用 managed settings 的 `availableModels` 加上 `enforceAvailableModels`，但這要寫到每台電腦的系統層設定，課堂上不實際。**[已驗證：設定存在]**
- 官方參考數字：企業開發者平均每個活躍日大約 $13，90% 的人低於 $30。**[已驗證]** https://code.claude.com/docs/en/costs 。這是全職工程師、多半用 Opus 的數字，學生的用量會低很多。
- **我的推估 [未驗證，純估算]**：一天 6 小時、實際動手大約 2.5 小時、兩個實作。假設約 150 次 API 請求，每次約 40k 快取讀取、3k 快取寫入、1.5k 輸出：
  - Sonnet 5.5：每次請求約 $0.027，**每位學生一天約 US$3～8**。
  - 開 Opus 5.5：大約加倍，US$8～16。
  - 建議每人上限 US$15，到 US$10 時發通知。40 人的話，準備 US$400～600。
- **組織層級的限制 [已驗證]** https://platform.claude.com/docs/en/api/rate-limits
  - Start 級每月花費上限 **US$500**；新組織可能落在更低的 Evaluation 級。
  - 有 **ramp limit**：用量突然暴增，就算沒超過 ITPM 也可能回 429。全班 9 點同時開工就是這種情況。
  - 快取讀取的 tokens 不算進 ITPM。Start 級的 Sonnet 5.5 是 4,000 RPM、2M ITPM、400k OTPM。
  - 對策：**課前一週**先跑一次小規模試用，必要時在 Rate limits 頁面按「Request tier increase」；開課時分批開始。
  - 官方也提醒：「live training sessions with large groups」可能需要比較高的 TPM。**[已驗證]** https://code.claude.com/docs/en/costs

## B5. 課前檢查清單

**T-14 天（老師）**
- [ ] Console 組織加值；確認自己在哪個 tier；評估要不要申請升級
- [ ] 決定用做法 1 還是做法 2；用 2～3 個測試帳號從頭跑一遍（邀請 → 登入 → 用量出現在儀表板 → 設定上限 → 觸發上限時看到的錯誤畫面）
- [ ] 實測個人上限在介面上的位置；找不到就改用工作區總上限加上通知
- [ ] handbook repo 準備好練習資料夾，含 `.claude/settings.json` 設定 sonnet

**T-7 天（寄給學生的安裝信）**
- [ ] 安裝 VS Code 和 Claude Code 擴充套件；另外裝 Git for Windows
- [ ] （進階）PowerShell 執行 `irm https://claude.ai/install.ps1 | iex`，再跑 `claude --version`
- [ ] 接受 Console 邀請（做法 1）
- [ ] 註冊 Netlify 帳號（用 Google 或 GitHub 登入）
- [ ] 回報截圖：VS Code 的 Claude 面板已登入，`/status` 顯示 Console

**T-1 天**
- [ ] 統計沒回報的同學，準備現場支援；助教人手一份常見錯誤對照表
- [ ] 確認教室網路沒有擋 claude.ai、api.anthropic.com、netlify.com

**當天**
- [ ] 開場先請大家跑 `/status` 和 `/model`，確認是 Console 帳號、模型是 Sonnet
- [ ] 分批開始，避免撞到 ramp limit；老師盯著 Console 的 Usage 頁面
- [ ] 課後移除成員或撤銷 key

---

## 出處

**已驗證（這次有打開）**
- https://code.claude.com/docs/en/setup
- https://code.claude.com/docs/en/authentication
- https://code.claude.com/docs/en/vs-code
- https://code.claude.com/docs/en/desktop-quickstart
- https://code.claude.com/docs/en/desktop
- https://code.claude.com/docs/en/costs
- https://code.claude.com/docs/en/model-config
- https://code.claude.com/docs/en/skills
- https://code.claude.com/docs/en/discover-plugins
- https://platform.claude.com/docs/en/about-claude/pricing
- https://platform.claude.com/docs/en/build-with-claude/workspaces （會導向 /manage-claude/workspaces）
- https://platform.claude.com/docs/en/api/rate-limits
- https://platform.claude.com/docs/en/manage-claude/spend-limits-api.md
- https://support.claude.com/en/articles/9796807
- https://www.anthropic.com/supported-countries
- https://github.com/anthropics/skills
- https://raw.githubusercontent.com/anthropics/skills/main/skills/frontend-design/SKILL.md
- https://claude.com/plugins/frontend-design
- https://claude.com/plugins/skill-creator
- https://docs.netlify.com/deploy/create-deploys/
- https://www.netlify.com/changelog/2026-07-27-netlify-drop-refresh/
- https://developers.cloudflare.com/changelog/post/2026-07-08-cloudflare-drag-and-drop/
- https://vercel.com/docs/deployments/deploy-without-logging-in
- https://vercel.com/docs/cli/deploy
- https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site

**未驗證（只有搜尋摘要或第三方來源）**
- Netlify 匿名網站「每個 IP 3 個」的上限：https://www.netlify.com/blog/thirteen-years-of-netlify-drop
- 第三方 plugin 目錄網站（例如 skills.sh、claudemarketplaces.com）：只拿來交叉比對安裝指令
- 每位學生 US$3～8 的成本：自己推算的，不是官方數字