# Agent Skills 與 MCP 熱門清單（給大學生的 Claude Code 版）

> 查核日期：**2026-12-07**。
> - 標「已驗證」的項目，是我當天透過 GitHub API 或 `gh api` 實際打開 repo，或讀過官方頁面。星數就是當天的數字。
> - skills.sh 的安裝數取自 https://skills.sh/ 排行榜當天的頁面。
> - 新手適合度：**3＝裝了就能用，2＝要多做一點設定，1＝進階或不建議新手碰**。

---

## 0. 先講三個會影響課程設計的發現

1. **用 API 金鑰登入的話，Chrome 整合和 claude.ai 連接器都不能用（已驗證）。** 課程如果是發 `ANTHROPIC_API_KEY`（Console 額度）給學生，下面兩項會失效：
   - **Claude in Chrome**：官方文件寫明 "If you authenticate with an API key … Claude Code keeps Chrome integration off, even when you pass `--chrome`"，而且需要 Pro/Max/Ultra/Team/Enterprise 方案。https://code.claude.com/docs/en/chrome
   - **claude.ai 連接器**（Gmail、Google Calendar、Drive 等）：只有在用 claude.ai 訂閱帳號登入時才會載入，`ANTHROPIC_API_KEY` 生效時不會出現。另外 Gmail、Google Calendar、Microsoft 365 不支援在 Claude Code 本機做 OAuth。https://code.claude.com/docs/en/mcp
   - **替代做法**：瀏覽器改用 `playwright` 或 `chrome-devtools-mcp`。Notion、Figma 可以用 `claude mcp add` 在本機走 OAuth。Google 系列在課堂上建議只示範，不要讓學生實作。
2. **Anthropic 官方 marketplace `claude-plugins-official` 現在有 316 個 plugin（已驗證）。** 從 marketplace.json 算出來的，裡面已經包含 superpowers、mattpocock-skills、frontend-design、skill-creator、figma、canva、notion、hyperframes、superdesign 等。學生第一次開互動式 Claude Code 時，這個 marketplace 會自動加入，**很多東西一行 `/plugin install xxx@claude-plugins-official` 就能裝好**，不需要再去網路上找。
3. **剪影片的 skill 大多需要先裝 Node 和 FFmpeg，有的還要另外申請 API key。** 例如 video-use 需要 ElevenLabs API key（轉逐字稿用），HyperFrames 需要 Node.js 22.19 以上加 FFmpeg。學生在 Windows 上現場安裝很容易失敗，**課前一定要先備好環境**。

---

## 1. 依課程段落分類

### A. 做網站

| 名稱 | 一句話說明 | 官方/社群 | Repo / 來源 | 熱度 | 新手 |
|---|---|---|---|---|---|
| **frontend-design** | 寫程式前先決定一個明確的美感方向，避免做出「一看就是 AI 做的」網頁 | Anthropic 官方 | https://github.com/anthropics/skills （也在 `claude-plugins-official`） | repo 205k★；skills.sh 1.2M 安裝 | 3 |
| **web-design-guidelines** | 照一份網頁介面設計準則檢查你的頁面 | Vercel 官方 | https://github.com/vercel-labs/agent-skills | repo 35.6k★；skills.sh 952.8K | 3 |
| **deploy-to-vercel** | 讓 AI 幫你把網站部署到 Vercel | Vercel 官方 | 同上（`skills/deploy-to-vercel`） | 同上 | 2 |
| **superdesign** | 專門把 AI 產出的醜介面拉到能上線的水準，搭配一個無限畫布 | 社群公司（已進官方 marketplace） | https://github.com/superdesigndev/superdesign-skill | 1.1k★ | 2 |
| **ui-ux-pro-max** | 一大套 UI/UX 設計知識庫，包含配色、字體和風格 | 社群 | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill | 160k★ | 2 |
| **huashu-design（花叔）** | 一句話產出網頁、App 原型、小紅書圖文、PPTX，內建 92 種風格樣張 | 中文社群，MIT | https://github.com/alchaincyf/huashu-design | 31.8k★ | 2 |
| **webapp-testing** | 用 Playwright 打開你做的網頁，自動點點看有沒有壞 | Anthropic 官方 | https://github.com/anthropics/skills | — | 2 |
| **web-artifacts-builder** | 做多元件的互動網頁小作品 | Anthropic 官方 | 同上 | — | 2 |
| **figma**（plugin + MCP） | 讀 Figma 設計稿，轉成程式碼 | Figma 官方 | https://github.com/figma/mcp-server-guide | 2.5k★ | 2 |

### B. 剪影片（例如把國外訪談剪成 Short）

| 名稱 | 一句話說明 | 官方/社群 | Repo | 熱度 | 新手 |
|---|---|---|---|---|---|
| **HyperFrames**（hyperframes、hyperframes-cli、media-use 等） | 用 HTML 寫畫面，渲染成 MP4；也能剪你自己的素材 | HeyGen 官方，Apache-2.0（已進官方 marketplace） | https://github.com/heygen-com/hyperframes | 96.9k★；skills.sh 前 10 名裡占 4 席（hyperframes-cli 1.9M） | 2（要 Node 22.19+ 和 FFmpeg） |
| **video-use** | 跟 AI 聊天就能剪片：轉逐字稿 → AI 決定剪哪裡 → 用 ffmpeg 輸出 | browser-use 官方，MIT | https://github.com/browser-use/video-use | 32k★ | 1（要 ElevenLabs key、ffmpeg） |
| **Remotion skills**（remotion-best-practices、remotion-captions 等 14 個） | 用 React 寫程式做影片，可以加字幕和動畫 | Remotion 官方 | https://github.com/remotion-dev/skills | 8.9k★；remotion-best-practices 1.0M | 1（Remotion 授權：個人、3 人以下公司、非營利可免費使用） |
| **baoyu-youtube-transcript（寶玉）** | 抓 YouTube 字幕和逐字稿，**適合拿來做「先整理故事大綱」那一步** | 中文社群，MIT | https://github.com/JimLiu/baoyu-skills | 28.3k★ | 2 |
| **yt-dlp**（工具，不是 skill） | 下載影片和字幕 | 開源 | https://github.com/yt-dlp/yt-dlp | 213.6k★ | 2 |
| **canva**（plugin + MCP） | 做縮圖、改尺寸、做社群貼文，共 15 個 skill（含 canva-thumbnail-maker） | Canva 官方 | https://github.com/canva-sdks/canva-skills | 191★（但是官方出品） | 2 |

> 剪影片教學建議：老師先準備好「標準題目」的影片檔和字幕檔（授權沒問題的素材），學生從「拿到逐字稿 → 和 AI 一起拆故事大綱 → 選片段 → 輸出」開始做，跳過下載和轉逐字稿這兩個容易卡住的環節。

### C. 文件與簡報

| 名稱 | 一句話說明 | 官方/社群 | Repo | 熱度 | 新手 |
|---|---|---|---|---|---|
| **docx / pptx / xlsx / pdf**（`document-skills`） | 讓 AI 直接做 Word、PPT、Excel、PDF | Anthropic 官方 | https://github.com/anthropics/skills | 205k★ | 3 |
| **guizang-ppt-skill（歸藏）** | 做雜誌風或瑞士風的 HTML 簡報 | 中文社群，**AGPL-3.0** | https://github.com/op7418/guizang-ppt-skill | 31k★ | 3 |
| **frontend-slides** | 用前端技術做好看的網頁簡報 | 社群，MIT | https://github.com/zarazhangrui/frontend-slides | 34k★ | 2 |
| **baoyu-slide-deck / baoyu-infographic / baoyu-cover-image** | 做簡報、資訊圖、封面 | 中文社群，MIT | https://github.com/JimLiu/baoyu-skills | 28.3k★ | 2 |
| **canvas-design / theme-factory / brand-guidelines** | 做海報類視覺、套主題、套品牌規範 | Anthropic 官方 | https://github.com/anthropics/skills | — | 3 |
| **doc-coauthoring** | 引導你一步一步和 AI 共寫文件 | Anthropic 官方 | 同上 | — | 3 |

### D. 研究與學習

| 名稱 | 一句話說明 | 官方/社群 | Repo | 熱度 | 新手 |
|---|---|---|---|---|---|
| **grill-me** | 讓 AI 一題一題反問你，逼你把想法講清楚 | 社群名人（Matt Pocock），MIT | https://github.com/mattpocock/skills （`skills/productivity`） | 341.7k★；skills.sh 1.7M | 3 |
| **teach** | 讓 AI 用教學的方式帶你學一個主題 | 同上 | 同上 | skills.sh 1.0M | 3 |
| **learning-output-style** | 學習模式：在關鍵決策點讓你自己動手寫 | Anthropic 官方 plugin | `claude-plugins-official` | — | 3 |
| **explanatory-output-style** | 讓 AI 邊做邊解釋它為什麼這樣做 | Anthropic 官方 plugin | 同上 | — | 3 |
| **academy-guide** | 推薦 Claude Academy 的課程和教學 | Anthropic 官方（新的） | https://github.com/anthropics/skills | — | 3 |
| **discernment-nudge** | 回答完多問你 2 到 3 題，提醒你查證、看推理、找缺漏 | Anthropic 官方（新的） | 同上 | — | 3 |
| **learn-with-coursera** | 依你想學的東西排出 Coursera 學習路徑 | Coursera 官方 | `claude-plugins-official` | — | 3 |
| **nuwa-skill（女媧／花叔）** | 把某個人的思考方式和決策習慣整理成 skill | 中文社群，MIT | https://github.com/alchaincyf/nuwa-skill | 39.9k★ | 2 |
| **Humanizer-zh（歸藏）／humanizer** | 去掉文章裡的 AI 腔 | 社群，MIT | https://github.com/op7418/Humanizer-zh ／ https://github.com/blader/humanizer | 24.5k★ ／ 77.9k★ | 3 |
| **khazix-skills（數字生命卡茲克）** | 定目標、寫作等中文工作 skill 合集 | 中文社群，MIT | https://github.com/KKKKhazix/khazix-skills | 22.8k★ | 2 |
| **scientific-agent-skills** | 科學研究、論文、資料分析用的大型 skill 庫 | 社群公司 | https://github.com/K-Dense-AI/scientific-agent-skills | 59.8k★ | 1 |
| **obsidian-skills** | 讓 AI 會用 Obsidian 筆記的格式 | Obsidian 官方 | https://github.com/obsidianmd/obsidian-skills | 57k★ | 2 |

### E. 工作效率（含資料分析）

| 名稱 | 一句話說明 | 官方/社群 | Repo | 熱度 | 新手 |
|---|---|---|---|---|---|
| **knowledge-work-plugins / data** | 探索資料、畫圖、做儀表板、寫 SQL、做統計分析 | Anthropic 官方 | https://github.com/anthropics/knowledge-work-plugins | 37.7k★ | 2 |
| **knowledge-work-plugins / productivity、marketing、design** | 任務管理、行銷文案、設計評論 | Anthropic 官方 | 同上 | 同上 | 2 |
| **xlsx** | 處理 Excel：公式、圖表、清理資料 | Anthropic 官方 | https://github.com/anthropics/skills | — | 3 |
| **notion**（plugin = skill + MCP） | 搜尋、建立、更新 Notion 頁面和資料庫 | Notion 官方 | https://github.com/makenotion/claude-code-notion-plugin | 517★（官方出品） | 2 |
| **marketingskills** | 轉換率優化、文案、SEO、成長行銷 | 社群 | https://github.com/coreyhaines31/marketingskills | 64.9k★ | 2 |
| **baoyu-url-to-markdown / baoyu-translate** | 把網頁轉成 Markdown、翻譯 | 中文社群，MIT | https://github.com/JimLiu/baoyu-skills | 28.3k★ | 3 |

### F. 進階工程（給想走工程路線的學生，課後自學）

| 名稱 | 一句話說明 | 官方/社群 | Repo | 熱度 | 新手 |
|---|---|---|---|---|---|
| **skill-creator** | 教你寫自己的 skill，還能測試 skill 的效果，**這是「把成果沉澱下來」的核心工具** | Anthropic 官方 | https://github.com/anthropics/skills （也在官方 marketplace） | — | 3 |
| **superpowers** | 一套完整開發方法：腦力激盪 → 寫計畫 → TDD → code review | 社群名人（obra），MIT（已進官方 marketplace） | https://github.com/obra/superpowers | 334.2k★ | 1 |
| **mattpocock-skills**（grill-with-docs、to-spec、to-tickets、tdd、diagnosing-bugs 等） | 「給真正工程師的 skill」，講究需求對齊和 TDD | 社群名人，MIT（已進官方 marketplace） | https://github.com/mattpocock/skills | 341.7k★；整個 repo 在 skills.sh 合計 7.8M | 2 |
| **code-review / feature-dev / commit-commands / security-guidance** | 審 PR、開發新功能的流程、寫 commit、提醒安全問題 | Anthropic 官方 plugin | https://github.com/anthropics/claude-plugins-official | 49.4k★ | 2 |
| **mcp-builder / mcp-server-dev** | 自己寫 MCP server | Anthropic 官方 | anthropics/skills ／ 官方 marketplace | — | 1 |
| **agent-skills-starter**（講師自己的） | 38 個工程 skill，加上防呆 hooks 和 git 安全閘 | 講師，4★ | https://github.com/Zenobia000/agent-skills-starter | 4★／8 fork | 2 |
| **agent-browser** | 給 AI agent 用的瀏覽器自動化 CLI | Vercel 官方 | https://github.com/vercel-labs/agent-browser | 55.8k★；skills.sh 1.9M | 2 |

### G. 平台與清單站（給學生「去哪裡找」）

| 名稱 | 說明 | URL |
|---|---|---|
| Claude Marketplace（網頁版） | 有安裝數，部分標示 **Anthropic verified** | https://claude.com/marketplace/plugins |
| skills.sh | Vercel 的 skill 排行榜，可以用 `npx skills` 安裝 | https://skills.sh/ |
| Agent Skills 規格 | SKILL.md 的開放標準 | https://github.com/agentskills/agentskills （28k★） |
| awesome-claude-code | 整理得最完整的資源清單 | https://github.com/hesreallyhim/awesome-claude-code （59.6k★） |
| awesome-agent-skills | 收了 1000 多個 skill | https://github.com/VoltAgent/awesome-agent-skills （37.9k★） |
| awesome-claude-skills | 清單 | https://github.com/ComposioHQ/awesome-claude-skills （81.2k★） |
| 中文合集 | 自稱 452+ 個 | https://github.com/laolaoshiren/claude-code-skills-zh （935★） |

### H. MCP：用白話講

> **Skill 是「工作說明書」，教 AI 怎麼做事。MCP 是「轉接頭」，讓 AI 能連到外面的服務（Notion、Figma、瀏覽器）。**
> Plugin 是「整包禮盒」，可以同時裝 skill 和 MCP。

| 連接器 | 新手怎麼加（Claude Code） | 用 API key 登入能不能用 | 狀態 |
|---|---|---|---|
| **Notion** | `claude mcp add --transport http notion https://mcp.notion.com/mcp` → 在 Claude Code 裡打 `/mcp` 登入；或改裝 `notion` plugin | 可以（本機 OAuth） | 已驗證（官方文件範例） |
| **Figma** | `claude plugin install figma@claude-plugins-official`，或 `claude mcp add --transport http figma https://mcp.figma.com/mcp` | 推測可以 | 已驗證指令（Figma README） |
| **Canva** | `/plugin install canva@claude-plugins-official`（MCP 位址 `https://mcp.canva.com/mcp`） | 未驗證 | 已驗證設定檔 |
| **GitHub** | `/plugin install github@claude-plugins-official`，或 `claude mcp add --transport http github https://api.githubcopilot.com/mcp/ --header "Authorization: Bearer <PAT>"` | 可以 | 已驗證（官方文件） |
| **瀏覽器（Playwright）** | `claude mcp add playwright npx @playwright/mcp@latest`，或 `/plugin install playwright@claude-plugins-official` | **可以，課堂建議用這個** | 已驗證 |
| **瀏覽器（Chrome DevTools）** | `/plugin install chrome-devtools-mcp@claude-plugins-official` | 可以 | 已驗證 |
| **Claude in Chrome** | `claude --chrome` 或 `/chrome`，另外要裝擴充功能 | **不行**，需要 claude.ai 訂閱 | 已驗證 |
| **Gmail / Calendar / Drive** | 到 claude.ai/customize/connectors 連好之後，Claude Code 會自動帶入 | **不行**，需要 claude.ai 訂閱 | 已驗證（Gmail、Calendar 不支援本機 OAuth；Drive 是否同樣受限未驗證） |
| **Google 官方 Workspace MCP** | 要建 Google Cloud 專案、啟用 `gmailmcp.googleapis.com` 等服務、設定 OAuth client | 理論上可以，但設定太硬 | 已驗證（GA）；**新手不建議** |
| **Filesystem** | 官方參考 server 還在（https://github.com/modelcontextprotocol/servers/tree/main/src/filesystem），但 Claude Code 本來就能讀寫檔案，**不需要另外裝** | — | 已驗證 |

---

## 2. 給新手最簡單的安裝方法

### 方法一（最推薦）：官方 marketplace，一行搞定

Claude Code 第一次開互動式 session 時，會自動加入 `claude-plugins-official`。

```text
/plugin install frontend-design@claude-plugins-official
/plugin install skill-creator@claude-plugins-official
/plugin install superpowers@claude-plugins-official
/plugin install mattpocock-skills@claude-plugins-official
/plugin install hyperframes@claude-plugins-official
```

- 不想進 session 的話，可以在終端機用 `claude plugin install <name>@claude-plugins-official`（預設是 user scope）。
- 找不到官方 marketplace 時，先執行 `/plugin marketplace add anthropics/claude-plugins-official`。
- 只打 `/plugin` 會打開 **Discover** 分頁，可以搜尋。
- 裝完後打 `/`，看到 `/<plugin>:<skill>` 就代表成功。

### 方法二：Anthropic 的 skills 倉庫（文件和設計類）

```text
/plugin marketplace add anthropics/skills
/plugin install document-skills@anthropic-agent-skills
/plugin install example-skills@anthropic-agent-skills
```

### 方法三：別人的 GitHub 倉庫，直接叫 AI 幫你裝（課堂主推的說法）

建議給學生的提示詞範本（歸藏的 README 本身就是用這種寫法）：

```text
請幫我從 https://github.com/op7418/guizang-ppt-skill 安裝這個 skill。
1. 先讀 README，告訴我它會做什麼、需不需要額外的 API key 或安裝其他軟體
2. 裝到 ~/.claude/skills/<skill名稱>/（要有 SKILL.md）
3. 裝完列出資料夾內容給我看，然後告訴我怎麼叫它
```

- 第 1 步（先讀 README、先說明）就是在教學生「看懂再裝」。
- 裝好但沒出現的話，執行 `/reload-skills`。

### Skill 放在哪裡（官方文件已驗證）

| 位置 | 生效範圍 |
|---|---|
| `~/.claude/skills/<name>/SKILL.md` | 這台電腦的所有專案 |
| `.claude/skills/<name>/SKILL.md` | 這個專案，可以 commit 給同學一起用 |
| plugin 內 | 只要啟用該 plugin 就生效，叫法是 `/plugin-name:skill-name` |

個人和專案的 skill 同名時，個人那份優先。

### 方法四：`npx skills`（跨工具通用）

```bash
npx skills add vercel-labs/agent-skills --skill web-design-guidelines -a claude-code
npx skills add heygen-com/hyperframes        # 選 Core Skills
npx skills add remotion-dev/skills
npx skills find <關鍵字>                       # 搜尋
```

- 預設裝進專案的 `.claude/skills/`，加 `-g` 改裝到 `~/.claude/skills/`。
- 預設用 symlink。**Windows 上建議加 `--copy`**（這是我的推論，用來避開 symlink 權限問題；README 只說「symlink 不支援時用 copy」）。
- 這個 CLI 會收集匿名使用資料，可以用 `DISABLE_TELEMETRY=1` 關掉。

---

## 3. 信任規則：三級，不硬核

| 等級 | 怎麼認 | 例子 | 怎麼做 |
|---|---|---|---|
| **一級：官方** | 來自 `anthropics/` 或 `@claude-plugins-official`，或是服務本身的官方帳號（figma、canva-sdks、makenotion、vercel-labs、heygen-com、remotion-dev） | frontend-design、skill-creator、notion | 直接裝 |
| **二級：有名的組織或作者** | 星星多、最近還在更新、作者是業界有名的人 | mattpocock、obra/superpowers、寶玉、歸藏、花叔 | 先讓 AI 讀 README 說明它會做什麼，再裝 |
| **三級：來路不明** | 星星少、沒人認識、從清單站隨手撈到的 | — | 不要直接裝；真的需要就請 AI 先逐行檢查有沒有執行指令、會不會連網路 |

官方文件原話：「plugin 可以用你的使用者權限在電腦上執行任意程式」。https://code.claude.com/docs/en/plugins/security.md

### 五個紅旗

1. **名字一樣，主人不一樣。** 例如 skills.sh 上就同時有 `101-skills/superpowers`、`magentosh/superpowers`，跟有名的 `obra/superpowers` 不是同一個。安裝前先看 `/` 前面那個帳號名稱。
2. **一裝就要你貼密碼、API key 或 token**，而且 README 沒說清楚為什麼要。
3. **要你執行看不懂的指令**，例如 `curl ... | bash`、要 `sudo`，或下載 `.exe`。
4. **名字或說明裡寫著 danger、bypass、自動發文、爬蟲。** 例如寶玉的 `baoyu-danger-x-to-markdown` 就是作者自己標了 danger，用之前要知道風險。
5. **很久沒更新、已封存（archived），或下載數很高但星星和 issue 很少。** 熱門不代表安全。

---

## 4. 講師舊清單中已經失效或改名的項目

| 舊項目 | 現況（2026-12-07 用 gh api 查） | 建議 |
|---|---|---|
| `ahujasid/blender-mcp` | **已改名** → `ahujasid/mcp-for-blender`（37.7k★） | 更新連結（舊清單已經有註記） |
| `AIDC-AI/Pixelle-Video` | **已搬家** → `ATH-MaaS/Pixelle-Video` | 更新連結 |
| `comfyanonymous/ComfyUI` | **已搬家** → `Comfy-Org/ComfyUI`（150k★） | 更新連結 |
| `gyoridavid/short-video-maker` | **已封存（archived）** | 從推薦清單拿掉 |
| `browserbase/open-operator` | 已封存（舊清單已經有註記） | 維持劃掉 |
| `K-Dense-AI/claude-scientific-skills` | **已改名** → `scientific-agent-skills` | 更新連結 |
| `kepano/obsidian-skills` | **已搬家** → `obsidianmd/obsidian-skills` | 更新連結 |
| `superdesigndev/superdesign-skill` | 還在，**而且已進官方 marketplace**（`superdesign@claude-plugins-official`） | 安裝方式改用官方 marketplace |
| `npx skills add mattpocock/skills`（day2 舊規劃） | 還能用，但 **README 現在主推 `claude plugin install mattpocock-skills@claude-plugins-official`** | 改用 plugin 裝法 |
| `/grill-me` | mattpocock repo 裡**有**（`skills/productivity/grill-me`）。講師 SDD repo 改成 `grilling`、不能由使用者直接叫，這是 fork 自己的設定 | 兩邊說法分開講 |
| anthropics/skills 內容 | 多了 `academy-guide`、`discernment-nudge`、`claude-api` 三個新 plugin，現在共 19 個 skill | 寫進寶典 |
| `claude-code-plugins` marketplace（`anthropics/claude-code`） | **已棄用**，`ralph-wiggum` 改名為 `ralph-loop` | 教材裡不要出現 `/plugin marketplace add anthropics/claude-code` |
| frontend_design_skills.md 列的清單站（agentpedia.codes、claudeskills.info、ruoqijin.com、snyk、top-agent-skills.com） | **這次沒有查** | 開課前再點一次 |
| 其他 case-studies 的 repo（FunClip、autoclip、VideoLingo、auto-editor、pyJianYingDraft、capcut-mate、davinci-resolve-mcp、MoneyPrinterTurbo、NarratoAI、stagehand、TRELLIS.2、meshy-mcp-server、threejs-game-skills、claude-cookbooks、claude-quickstarts、browser-use/web-ui） | 都還活著，沒有封存 | 維持 |

---

## 5. 還沒驗證、開課前要實測的事

- 課程贊助的額度是「API key」還是「Team 席位（claude.ai 登入）」？這會決定 Chrome 和 Google 連接器能不能用（見第 0 節）。
- Canva 和 Figma 的 MCP 在 API key 登入時能不能在本機完成 OAuth：**未驗證**。
- Google Drive 連接器在 Claude Code 是否跟 Gmail、Calendar 一樣不支援本機 OAuth：**未驗證**。
- Threads、小紅書、X 上的「熱門中文 skill」排名：我沒有可靠的資料來源，**只列了 GitHub 星數驗證得到的**：寶玉、歸藏、花叔（huashu-design、nuwa-skill）、卡茲克。
- `gh skill install`（GitHub CLI 的 skill 子指令）：只在 Remotion 的 README 看到，**沒有獨立驗證**。
- 全部安裝指令都要在學校網路和 Windows 上各跑一次，記錄每個裝了多久、在哪裡失敗。

---

### Sources
- https://github.com/anthropics/skills ／ https://raw.githubusercontent.com/anthropics/skills/main/.claude-plugin/marketplace.json
- https://github.com/anthropics/claude-plugins-official （marketplace.json，316 個 plugin）
- https://code.claude.com/docs/en/skills
- https://code.claude.com/docs/en/discover-plugins
- https://code.claude.com/docs/en/plugins/anthropic-marketplaces.md
- https://code.claude.com/docs/en/plugins/security.md
- https://code.claude.com/docs/en/mcp
- https://code.claude.com/docs/en/chrome
- https://developers.google.com/workspace/guides/configure-mcp-servers
- https://skills.sh/ ／ https://github.com/vercel-labs/skills
- https://github.com/mattpocock/skills ／ https://github.com/obra/superpowers ／ https://github.com/remotion-dev/skills ／ https://github.com/heygen-com/hyperframes ／ https://github.com/browser-use/video-use ／ https://github.com/op7418/guizang-ppt-skill ／ https://github.com/JimLiu/baoyu-skills ／ https://github.com/figma/mcp-server-guide ／ https://github.com/canva-sdks/canva-skills ／ https://github.com/makenotion/claude-code-notion-plugin ／ https://github.com/microsoft/playwright-mcp ／ https://github.com/anthropics/knowledge-work-plugins
- 講師既有資料：
  - `D:/documents/創業/桑尼資料科學課程/AIbuilder/two_day_ai_builder_workshop/03_templates/frontend_design_skills.md`
  - `D:/documents/創業/桑尼資料科學課程/AIbuilder/two_day_ai_builder_workshop/03_templates/day2_skill_pack.md`
  - https://github.com/Zenobia000/ai-application-patterns
  - https://github.com/Zenobia000/agent-skills-starter