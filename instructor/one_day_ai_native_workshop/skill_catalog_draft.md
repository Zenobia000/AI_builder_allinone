# Skill 大全：給新手的熱門 Skill 清單（草稿）

> 最後查核：2026-12-07（星數、安裝數都是當天的數字）。工具更新很快，**開課前一週要再查一次**。
> 這份會放進寶典的 `04-skills/catalog.md`。完整研究和出處見 `research/04_skills-catalog.md`。

---

## 先看這三件事

**1. Skill、MCP、Plugin 差在哪？**

| 名稱 | 比喻 | 做什麼 |
|---|---|---|
| Skill | 工作說明書 | 教 AI「怎麼做」一件事，例如怎麼設計好看的網頁 |
| MCP | 轉接頭 | 讓 AI 連到外面的服務，例如 Notion、Figma、瀏覽器 |
| Plugin | 整包禮盒 | 一次裝好 skill、MCP 和指令 |

**2. 怎麼判斷能不能裝：三級信任**

| 等級 | 怎麼認 | 怎麼做 |
|---|---|---|
| ★★★ 官方 | 來自 `anthropics/`、`@claude-plugins-official`，或服務本身的官方帳號（figma、canva-sdks、makenotion、vercel-labs、heygen-com、remotion-dev） | 直接裝 |
| ★★ 有名的作者 | 星星多、最近還在更新、作者是業界知名的人 | 先請 AI 讀 README，說明它會做什麼，再裝 |
| ★ 來路不明 | 星星少、沒人認識、從清單網站隨手撈到 | 不要裝。真的需要，就請 AI 先逐行檢查 |

**五個紅旗**，看到一個就先停下來：

1. **名字一樣，主人不一樣**：先看網址 `/` 前面的帳號，`obra/superpowers` 和 `xxx/superpowers` 是不同的東西。
2. 一裝就要你貼密碼、API key、token，卻沒說為什麼要。
3. 要你執行看不懂的指令，例如 `curl ... | bash`、`sudo`，或下載 `.exe`。
4. 名字或說明裡寫著 danger、bypass、自動發文、爬蟲。
5. 很久沒更新、已封存（archived），或下載數很高但星星和 issue 很少。

**3. 怎麼裝：三種方法**

**方法一｜官方 marketplace，一行搞定（最推薦）**

```
/plugin install frontend-design@claude-plugins-official
```

打 `/plugin` 可以搜尋。裝完打 `/`，有看到它就是成功了。

**方法二｜叫 AI 幫你裝（任何 GitHub 上的 skill 都適用）**

```
請幫我從 <GitHub 網址> 安裝這個 skill。
1. 先讀 README，告訴我它會做什麼、需不需要 API key 或其他軟體
2. 裝到 ~/.claude/skills/<名稱>/
3. 裝完告訴我怎麼叫它
```

**方法三｜`npx skills`（跨工具通用，需要 Node.js）**

```
npx skills add <帳號>/<repo> --copy
```

---

## 依用途分類

「新手」欄：3 = 裝了就能用，2 = 要多做一點設定，1 = 進階。

### A. 做網站

| Skill | 一句話 | 信任 | 新手 | 怎麼裝 |
|---|---|---|---|---|
| **frontend-design** | 寫程式前先決定美感方向，避免做出「一看就是 AI 做的」網頁 | ★★★ Anthropic | 3 | `/plugin install frontend-design@claude-plugins-official` |
| web-design-guidelines | 照一份網頁設計準則檢查你的頁面 | ★★★ Vercel | 3 | `npx skills add vercel-labs/agent-skills --skill web-design-guidelines` |
| webapp-testing | 用瀏覽器自動點點看你的網頁有沒有壞 | ★★★ Anthropic | 2 | 在 anthropics/skills 裡 |
| superdesign | 把 AI 做出的醜介面拉到可以上線的水準 | ★★★ 已進官方 marketplace | 2 | `/plugin install superdesign@claude-plugins-official` |
| ui-ux-pro-max | 大型 UI/UX 設計知識庫：配色、字體、風格 | ★★ 社群（160k★） | 2 | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill |
| huashu-design（花叔） | 一句話做出網頁、App 原型、小紅書圖文，內建 92 種風格 | ★★ 中文社群（31.8k★） | 2 | https://github.com/alchaincyf/huashu-design |

### B. 剪影片

| Skill | 一句話 | 信任 | 新手 | 怎麼裝 |
|---|---|---|---|---|
| **HyperFrames** | 用 HTML 寫畫面，渲染成影片；也能剪你自己的素材 | ★★★ HeyGen（已進官方 marketplace） | 2（要 Node 22+、FFmpeg） | `/plugin install hyperframes@claude-plugins-official` |
| Remotion skills | 用 React 寫程式做影片，可以加字幕和動畫 | ★★★ Remotion | 1（注意授權：個人與 3 人以下公司免費） | `npx skills add remotion-dev/skills` |
| video-use | 跟 AI 聊天就能剪片：逐字稿 → AI 決定剪哪裡 → 輸出 | ★★★ browser-use（32k★） | 1（要 ElevenLabs key） | https://github.com/browser-use/video-use |
| ai-stream-clipper | 長影片自動剪精華，**有寫支援 Windows**，不需要 API key | ★★ 社群（MIT） | 2 | https://github.com/arcticloud/ai-stream-clipper |
| baoyu-youtube-transcript（寶玉） | 抓 YouTube 字幕和逐字稿，適合「先整理故事大綱」 | ★★ 中文社群（28.3k★） | 2 | https://github.com/JimLiu/baoyu-skills |
| canva | 做縮圖、改尺寸、做社群貼文 | ★★★ Canva | 2 | `/plugin install canva@claude-plugins-official` |

### C. 文件與簡報

| Skill | 一句話 | 信任 | 新手 | 怎麼裝 |
|---|---|---|---|---|
| **docx / pptx / xlsx / pdf** | 讓 AI 直接產出 Word、PPT、Excel、PDF | ★★★ Anthropic | 3 | `/plugin marketplace add anthropics/skills` → `/plugin install document-skills@anthropic-agent-skills` |
| guizang-ppt-skill（歸藏） | 做雜誌風、瑞士風的網頁簡報 | ★★ 中文社群（31k★，AGPL） | 3 | https://github.com/op7418/guizang-ppt-skill |
| frontend-slides | 用前端技術做好看的網頁簡報 | ★★ 社群（34k★） | 2 | https://github.com/zarazhangrui/frontend-slides |
| baoyu-slide-deck / infographic / cover-image | 做簡報、資訊圖、封面 | ★★ 中文社群 | 2 | https://github.com/JimLiu/baoyu-skills |
| canvas-design / theme-factory / brand-guidelines | 做海報、套主題、套品牌規範 | ★★★ Anthropic | 3 | 在 anthropics/skills 裡 |
| doc-coauthoring | 一步一步引導你和 AI 共寫文件 | ★★★ Anthropic | 3 | 在 anthropics/skills 裡 |

### D. 研究與學習

| Skill | 一句話 | 信任 | 新手 | 怎麼裝 |
|---|---|---|---|---|
| **grill-me** | AI 一題一題反問你，逼你把想法講清楚 | ★★ Matt Pocock（已進官方 marketplace） | 3 | `/plugin install mattpocock-skills@claude-plugins-official` |
| teach | 讓 AI 用教學的方式帶你學一個主題 | ★★ 同上 | 3 | 同上 |
| learning-output-style | 學習模式：在關鍵的地方讓你自己動手 | ★★★ Anthropic | 3 | `/plugin install learning-output-style@claude-plugins-official` |
| explanatory-output-style | AI 邊做邊解釋為什麼這樣做 | ★★★ Anthropic | 3 | `/plugin install explanatory-output-style@claude-plugins-official` |
| discernment-nudge | 回答完多問你 2–3 題，提醒你查證 | ★★★ Anthropic | 3 | 在 anthropics/skills 裡 |
| Humanizer-zh（歸藏） | 去掉文章裡的 AI 腔 | ★★ 中文社群（24.5k★） | 3 | https://github.com/op7418/Humanizer-zh |
| obsidian-skills | 讓 AI 會用 Obsidian 筆記格式 | ★★★ Obsidian | 2 | https://github.com/obsidianmd/obsidian-skills |

### E. 工作效率與資料分析

| Skill | 一句話 | 信任 | 新手 | 怎麼裝 |
|---|---|---|---|---|
| knowledge-work-plugins（data、productivity、marketing） | 資料分析、畫圖、儀表板、任務管理、行銷文案 | ★★★ Anthropic | 2 | https://github.com/anthropics/knowledge-work-plugins |
| notion | 搜尋、建立、更新 Notion 頁面 | ★★★ Notion | 2 | `/plugin install notion@claude-plugins-official` |
| marketingskills | 文案、SEO、轉換率、成長行銷 | ★★ 社群（64.9k★） | 2 | https://github.com/coreyhaines31/marketingskills |
| baoyu-url-to-markdown / baoyu-translate | 把網頁轉成 Markdown、翻譯 | ★★ 中文社群 | 3 | https://github.com/JimLiu/baoyu-skills |

### F. 自己做 Skill，以及進階工程

| Skill | 一句話 | 信任 | 新手 | 怎麼裝 |
|---|---|---|---|---|
| **skill-creator** | 幫你寫自己的 skill，還能測試效果。**沉澱成果的核心工具** | ★★★ Anthropic | 3 | `/plugin install skill-creator@claude-plugins-official` |
| superpowers | 一整套開發方法：腦力激盪 → 計畫 → TDD → code review | ★★ obra（334k★，已進官方 marketplace） | 1 | `/plugin install superpowers@claude-plugins-official` |
| mattpocock-skills | 需求對齊、寫規格、拆票、TDD | ★★ Matt Pocock | 2 | `/plugin install mattpocock-skills@claude-plugins-official` |
| agent-skills-starter | 38 個工程 skill + 防呆 hooks（講師自己的） | ★★ 桑尼資料科學 | 2 | https://github.com/Zenobia000/agent-skills-starter |

### G. MCP：新手可以安全試的連接器

| 連接器 | 怎麼加 | 備註 |
|---|---|---|
| Playwright（瀏覽器） | `/plugin install playwright@claude-plugins-official` | 讓 AI 自己開瀏覽器看網頁 |
| Notion | `claude mcp add --transport http notion https://mcp.notion.com/mcp`，再打 `/mcp` 登入 | |
| Figma | `/plugin install figma@claude-plugins-official` | |
| GitHub | `/plugin install github@claude-plugins-official` | |
| Gmail / Google 日曆 / Drive | 要用 claude.ai 訂閱帳號登入才能用 | 課堂用 API 額度時不能用 |

### H. 去哪裡找更多

| 地方 | 說明 |
|---|---|
| https://claude.com/marketplace/plugins | 官方 marketplace，有安裝數和「Anthropic verified」標章 |
| https://skills.sh/ | Vercel 的 skill 排行榜 |
| https://github.com/hesreallyhim/awesome-claude-code | 最完整的資源清單 |
| https://github.com/VoltAgent/awesome-agent-skills | 收了 1000 多個 skill |

清單網站只是「目錄」，不是「保證」。從這裡找到的東西，一樣要照三級信任判斷。

---

## 講師備註（不放進學生版）

舊清單已失效或改名、要同步修正的：

- `ahujasid/blender-mcp` → `ahujasid/mcp-for-blender`
- `AIDC-AI/Pixelle-Video` → `ATH-MaaS/Pixelle-Video`
- `comfyanonymous/ComfyUI` → `Comfy-Org/ComfyUI`
- `kepano/obsidian-skills` → `obsidianmd/obsidian-skills`
- `K-Dense-AI/claude-scientific-skills` → `scientific-agent-skills`
- `gyoridavid/short-video-maker` 已封存，從推薦清單拿掉
- `anthropics/claude-code` 的舊 marketplace 已棄用，教材不要再出現 `/plugin marketplace add anthropics/claude-code`
- Gemini CLI 消費者免費方案 2026-06-18 已停止，兩日課程教材有提到要改

沒驗證到的：

- Threads、小紅書上台灣學生實際在傳哪些 skill，需要講師自己收集
- Canva、Figma 的 MCP 在 API 額度登入下能不能完成 OAuth
