# 怎麼裝別人做好的 Skill：三種方法

> 對應課程：E 段「現場跟做：叫 AI 幫你裝」｜需要時間：10 分鐘｜難度：★☆☆

**裝之前先看 [trust-levels.md](trust-levels.md)。** 一分鐘就看完，可以幫你避開大部分的坑。

下面的指令都是打在 Claude Code 的對話框裡。開頭是 `/` 的叫做「斜線指令」，是給 Claude Code 本身的命令，不是給 AI 的聊天內容。

【待講師確認】請實測：在 VS Code 擴充套件的對話框打 `/plugin`，會不會出現和終端機版一樣的搜尋畫面。

---

## 先選方法

| 你要裝的東西 | 用哪個方法 |
|---|---|
| 在官方 marketplace 找得到（[catalog.md](catalog.md) 裡寫 `@claude-plugins-official` 的） | 方法一 |
| 只有一個 GitHub 網址 | 方法二 |
| 說明頁寫 `npx skills add ...` | 方法三 |

---

## 方法一：官方 marketplace，一行搞定（最推薦）

**marketplace** 就是 Skill 和 Plugin 的商店。Anthropic 有一個官方的，叫 `claude-plugins-official`，你第一次開 Claude Code 時就會自動加進來，裡面已經有三百多個 plugin。

格式是：

```
/plugin install <名稱>@claude-plugins-official
```

例如今天上課用的兩個：

```
/plugin install frontend-design@claude-plugins-official
/plugin install skill-creator@claude-plugins-official
```

不知道名稱的話，只打 `/plugin`，會打開搜尋頁面，可以用關鍵字找。

如果出現「找不到 marketplace」之類的錯誤，先打這一行，再重裝一次：

```
/plugin marketplace add anthropics/claude-plugins-official
```

Anthropic 自己的文件和設計類 Skill（Word、PPT、Excel、PDF）放在另一個 marketplace，要多一步：

```
/plugin marketplace add anthropics/skills
/plugin install document-skills@anthropic-agent-skills
```

---

## 方法二：叫 AI 幫你裝（任何 GitHub 上的 Skill 都適用）

很多 Skill 只有一個 GitHub 網址。你不用自己研究怎麼下載、放哪裡，直接請 AI 幫你裝。

**重點是第 1 步：先讀 README、先跟你說明，你看懂了再讓它裝。** README 是每個 GitHub 專案的說明書。

複製下面這段，把網址換掉：

```
請幫我從 <GitHub 網址> 安裝這個 skill。
1. 先讀 README，用白話告訴我：它會做什麼、需不需要 API key、需不需要另外安裝其他軟體。
   說明完先停下來，等我說「可以裝」再繼續。
2. 裝到 ~/.claude/skills/<名稱>/（裡面要有 SKILL.md）
3. 裝完列出資料夾內容給我看，然後告訴我怎麼叫它
```

例如想裝歸藏的簡報 Skill：

```
請幫我從 https://github.com/op7418/guizang-ppt-skill 安裝這個 skill。
1. 先讀 README，用白話告訴我：它會做什麼、需不需要 API key、需不需要另外安裝其他軟體。
   說明完先停下來，等我說「可以裝」再繼續。
2. 裝到 ~/.claude/skills/<名稱>/（裡面要有 SKILL.md）
3. 裝完列出資料夾內容給我看，然後告訴我怎麼叫它
```

AI 說明的時候，如果聽到下面任何一個，先停下來，對照 [trust-levels.md](trust-levels.md) 的五個紅旗：

- 要你貼 API key、密碼或 token
- 要執行 `curl ... | bash`、`sudo`，或下載 `.exe`
- 要另外裝一大堆軟體

想裝在**這個專案**而不是整台電腦，把第 2 步改成 `.claude/skills/<名稱>/`。兩個位置差在哪，見 [README.md](README.md)。

---

## 方法三：`npx skills`（跨工具通用）

這是 Vercel 做的安裝工具，可以把 Skill 裝給 Claude Code 和其他 AI 工具用。**要先裝 Node.js**（一個讓電腦能跑 JavaScript 程式的軟體）。

這個方法要在**終端機**執行。終端機就是用打字下指令的視窗，在 VS Code 裡按 `` Ctrl + ` `` 就能打開。

```
npx skills add <帳號>/<repo> --copy
```

例如：

```
npx skills add vercel-labs/agent-skills --skill web-design-guidelines --copy
```

幾個說明：

- 預設會裝進**目前這個專案**的 `.claude/skills/`。加上 `-g` 改成裝到整台電腦（`~/.claude/skills/`）。
- 在 Windows 上建議加 `--copy`，直接複製檔案，避開捷徑（symlink）的權限問題。
- 想搜尋：`npx skills find <關鍵字>`
- 這個工具會收集匿名使用資料。不想被收集的話，在 PowerShell 先打 `$env:DISABLE_TELEMETRY=1` 再執行。

不想碰終端機？也可以把 `npx skills add ...` 那一行貼給 Claude，請它幫你執行。

---

## 怎麼確認裝好了

1. **打 `/` 看清單。**
   - 用方法一裝的 plugin，會長得像 `/<plugin 名稱>:<skill 名稱>`，冒號前面是 plugin，後面是裡面的 skill。
   - 用方法二、三裝的，會長得像 `/<skill 名稱>`，也就是資料夾的名字。
2. **沒看到的話，打 `/reload-skills`**，再打一次 `/`。
3. **還是沒有**，貼上：

```
請列出 ~/.claude/skills/ 和 .claude/skills/ 底下有哪些資料夾，
每個資料夾裡有沒有 SKILL.md。
```

常見原因：`SKILL.md` 被多包了一層資料夾，或檔名大小寫不對。

4. **最後用一次。** 開一個新對話，請它做一件符合這個 Skill 用途的事，看它有沒有用上。

---

## 卡住了怎麼辦

| 狀況 | 試試看 |
|---|---|
| `/plugin install` 說找不到 | 先 `/plugin marketplace add anthropics/claude-plugins-official`，再裝一次。名稱拼錯也會這樣，用 `/plugin` 搜尋確認 |
| `npx` 說不是內部或外部命令 | 沒裝 Node.js，或裝完沒重開。關掉 VS Code 再開 |
| 方法二 AI 說它要裝一堆東西 | 先停。照 [trust-levels.md](trust-levels.md) 判斷值不值得 |
| 裝好了但打 `/` 沒看到 | `/reload-skills` |
