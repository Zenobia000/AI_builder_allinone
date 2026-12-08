# 實作二：把國外訪談剪成 Short：剪接交給 AI，決定剪什麼是你的事

> 對應課程：第 D 段（下午 13:10–15:10，中間休息 10 分鐘）｜需要時間：約 120 分鐘｜難度：★★☆

業界做短影音，剪接大概只花 20% 的時間，另外 80% 花在「決定剪什麼」。今天 AI 幫你做剪接那 20%，那 80% 的判斷要靠你自己。

這一章回答早上的第二個疑問：**AI 都會做了，那人還要會什麼？**

---

## 任務卡

| 項目 | 內容 |
|---|---|
| 素材 | Yoshua Bengio（圖靈獎得主）和 MILA 學生的腦力激盪，約 20 分鐘的英文訪談 |
| 出處 | VPRO《The Mind of the Universe》，放在 Wikimedia Commons，授權 CC BY-SA |
| 你要做出 | 一支 **60 秒、直式（1080×1920）、繁體中文字幕** 的 Short |
| 規則 | 只能用他說過的原句，不能剪接成他沒講過的意思 |
| 最後交出 | 1 支影片 `short.mp4` + 1 份 `.claude/skills/interview-to-short/SKILL.md` |

這一章的其他檔案：

| 檔案 | 用途 |
|---|---|
| [license-check.md](license-check.md) | 為什麼這支影片能剪、TED 為什麼不能剪 |
| [story-card.md](story-card.md) | 60 秒 Short 拆解卡，排故事時放在旁邊 |
| [worksheet.md](worksheet.md) | 上課填的學習單 |
| [starter/](starter/) | 素材說明和下載位置 |
| [example-skill/interview-to-short/SKILL.md](example-skill/interview-to-short/SKILL.md) | 參考用的 SKILL.md 範例，先自己寫再看 |
| [homework-own-video.md](homework-own-video.md) | 課後作業：用自己找的影片再做一次 |

---

## 你會學到

1. **先看授權再動手**：哪些影片可以剪、哪些不行，以及為什麼。
2. **讓 AI 幫你讀完 20 分鐘的訪談**，但「選哪個觀點」由你決定。
3. **用 Hook／脈絡／核心／Payoff 排一支 60 秒的故事**。
4. **看結果、退件、再修**：影片哪裡怪，你要說得出來。
5. **把今天的做法存成 SKILL.md**，下次換一支影片也能照做。

## 開始前要有

- [ ] 照 [00-setup](../00-setup/) 裝好 VS Code、Claude Code 擴充套件、ffmpeg（處理影片的免費工具）。
- [ ] 在終端機（輸入文字指令的視窗）打 `ffmpeg -version`，有跑出版本號。
- [ ] 建好工作資料夾 `C:\shorts`。**不要放桌面、不要放 OneDrive、路徑裡不要有中文**，ffmpeg 很容易在這些地方出錯。
- [ ] 從老師給的連結下載 `bengio_1080.mp4` 和 `bengio.srt`，放進 `C:\shorts`（見 [starter/README.md](starter/README.md)）。
- [ ] 把 [starter/.claude/](starter/.claude/) 整個資料夾也複製到 `C:\shorts`，讓 Claude 固定用 Sonnet 模型。
- [ ] 硬碟至少留 5GB。

> **為什麼不用自己轉逐字稿？** 把語音轉成文字（例如用 Whisper）在每個人的筆電上狀況都不一樣，最容易卡住。所以老師已經先轉好英文字幕 `bengio.srt`，你只需要 ffmpeg。

---

## 步驟（每步附可複製的提示詞）

在 VS Code 用「檔案 → 開啟資料夾」打開 `C:\shorts`，再打開 Claude Code。提示詞裡 `< >` 的地方換成你自己的內容。

### 步驟 0：先檢查授權（3 分鐘）

打開 [license-check.md](license-check.md) 看第 1 節，然後填 [worksheet.md](worksheet.md) 的 Part 0。

這支影片能剪，是因為它是 CC BY-SA。你剪出來的 Short 也要用 CC BY-SA 釋出，並且附上出處。

### 步驟 1：先拆流程，不要急著動手（5 分鐘）

```
我要把 bengio_1080.mp4 做成 60 秒中文字幕直式 Short，英文字幕是 bengio.srt。
先不要動手，幫我列出完整步驟和需要的工具，並檢查我電腦上的 ffmpeg 能不能用。
```

拿 AI 列的步驟和 [story-card.md](story-card.md) 比一比，填 worksheet 的 Part 1。

### 步驟 2：讀懂素材（約 20 分鐘）

```
這是一段訪談逐字稿（bengio.srt）。用繁體中文列出 5 個主題，每個主題附上時間碼和一句最有力的原句。
```

把 5 個主題貼到 worksheet 的 Part 2。

### 步驟 3：只選一個觀點（重點）

```
我的觀眾是台灣大學生。從這 5 個主題中挑 1 個最能讓他們「停下來」的觀點，說明為什麼。
```

AI 的建議只是參考。**你可以不同意**，選你自己覺得有意思的那一個。在 worksheet 寫下「我選第幾個、為什麼」。

### 步驟 4：排 60 秒的故事（重點）

```
用「Hook(0-3s) / 脈絡 / 核心 / Payoff」幫我排 60 秒腳本。
規則：只能用原句，不能改寫他的意思；標出每段的起訖時間碼；總長 55–65 秒。
```

四段各是什麼，看 [story-card.md](story-card.md)。小提醒：最吸引人的那句話，常常出現在訪談的後半段，所以一定要先讀完整份逐字稿，不要從片頭開始剪。

### 步驟 5：讓 AI 先問你，由你選 Hook

```
不要直接給我答案。先問我 2 個問題，幫我自己選出 hook。
```

這一步是刻意設計的。回答 AI 問題的過程，就是你自己想清楚的過程。把最後的腳本填進 worksheet 的 Part 3。

---

> **休息 10 分鐘**

---

### 步驟 6：剪出片段（約 10 分鐘）

```
依照剛剛確定的腳本時間碼，從 bengio_1080.mp4 剪出片段並串接成 clip.mp4。
剪接點前後各留 0.1 秒，加 30ms 淡入淡出，避免接點有爆音。
請先告訴我你要跑的指令和它在做什麼，我同意後再執行。
```

Claude 會寫 ffmpeg 指令。你不用背指令，但要看得懂它說「這行在做什麼」。跑完自己打開 `clip.mp4` 看一遍。

### 步驟 7：轉成直式（約 5 分鐘）

原影片是橫的，Short 要直的。**不要直接從中間裁切**，人臉很可能會被切掉。用這個做法：

```
把 clip.mp4 改成 1080x1920 的直式影片，存成 vertical.mp4。
不要從中間裁切。背景用原畫面放大再加模糊，原畫面完整放在正中間。
```

打開 `vertical.mp4` 檢查：人臉有沒有完整？畫面有沒有變形？

### 步驟 8：做中文字幕（約 10 分鐘）

```
把 clip 這段的英文字幕翻成台灣用語的繁體中文，存成 zh.srt。
規則：每行不超過 14 個字；口語、好讀；專有名詞保留英文；時間軸要對齊 clip.mp4（從 0 秒開始算）。
```

打開 `zh.srt` 檢查：有沒有哪一行太長？有沒有翻錯意思？有問題就直接跟 Claude 說哪一句要改。

### 步驟 9：把字幕燒進影片，加出處卡（約 10 分鐘）

「燒字幕」的意思是把字幕直接印在畫面上，上傳到哪裡都會看得到。

```
用 Microsoft JhengHei（微軟正黑體）把 zh.srt 燒進 vertical.mp4，輸出 short.mp4。
字幕放在畫面下方三分之一，加黑邊。
指令請先切換到 C:\shorts，再用相對路徑 subtitles=zh.srt，不要寫 C:\ 開頭的完整路徑。
最後 2 秒加一張出處卡，內容用 license-check.md 裡的出處卡範本。
```

為什麼要用相對路徑？Windows 路徑裡的 `C:` 有冒號，而冒號在 ffmpeg 的字幕設定裡有特別意思，常常會報錯。如果真的出錯，把錯誤訊息整段貼給 Claude 就好。

### 步驟 10：自己驗收，退件再修（約 10 分鐘）

用手機或電腦看 `short.mp4`，照 worksheet 的 Part 5 檢查：

- 關掉聲音，只看字幕也看得懂嗎？
- 前 3 秒會讓你想繼續看嗎？
- 有沒有扭曲他的原意？
- 有出處卡嗎？
- 字幕有沒有被切到畫面外？
- 長度在 55–65 秒之間嗎？

發現問題，用這個格式跟 Claude 說（早上做網站時用過）：

```
哪裡：<第幾秒／哪一句字幕>
看到什麼：<現在的樣子>
應該要：<你希望的樣子>
```

把你下的修正指令記在 worksheet 的 Part 4。

### 步驟 11：沉澱成 Skill（約 10 分鐘）

```
把我們剛剛的流程整理成一個 SKILL.md，存在 .claude/skills/interview-to-short/SKILL.md。
用五個問句的格式，包含：步驟、用到的指令、我們踩過的坑、出處卡格式。
我沒說過的地方標【待補】，不要自己編。
```

寫完再打開 [example-skill/interview-to-short/SKILL.md](example-skill/interview-to-short/SKILL.md) 比一比，看看你漏了什麼、你多了什麼。

最後，把早上做網站的 `landing-page/SKILL.md` 和這份並排看：兩個任務完全不同，但都是「拆解 → 對話 → 迭代 → 沉澱」這四步。

---

## 完成標準

- [ ] `C:\shorts\short.mp4` 存在，長度 55–65 秒，尺寸 1080×1920。
- [ ] 人臉完整，沒有被裁掉。
- [ ] 中文字幕每行不超過 14 字，靜音也看得懂。
- [ ] 每一句都是 Bengio 的原話，沒有被剪成別的意思。
- [ ] 最後有出處卡（作品名稱、VPRO、Wikimedia Commons、CC BY-SA、你改了什麼）。
- [ ] `C:\shorts\.claude\skills\interview-to-short\SKILL.md` 存在，沒有確定的地方標了【待補】。
- [ ] worksheet Part 0 到 Part 6 都填了。

## 卡住了怎麼辦

| 狀況 | 怎麼辦 |
|---|---|
| 打 `ffmpeg` 說找不到指令 | 剛裝完的話，把終端機和 VS Code **整個關掉再開**。還是不行就看 [00-setup](../00-setup/) |
| 打 `python` 跳出 Microsoft Store | 今天用不到 Python，可以先不管。課後要用再看 00-setup |
| 字幕燒不進去，錯誤訊息裡有 `subtitles` 或路徑 | 確認指令是在 `C:\shorts` 裡執行，用 `subtitles=zh.srt` 相對路徑 |
| 字幕變成方塊或亂碼 | 跟 Claude 說「字型改用 Microsoft JhengHei」，並確認 `zh.srt` 是 UTF-8 編碼 |
| 人臉被切掉 | 回到步驟 7，用「模糊背景＋原畫面置中」，不要用置中裁切 |
| 一行字幕太長，跑出畫面 | 跟 Claude 說「每行不超過 14 字，太長就拆成兩句、時間軸一起拆」 |
| 選不出一個觀點 | 回到 [story-card.md](story-card.md) 第 ② 步：只留一個，不要貪心 |
| 影片太長或太短 | 請 Claude 列出每段的秒數加總，再決定刪哪一句 |
| 防毒軟體擋住 ffmpeg | 舉手找助教 |
| Claude 說額度用完或一直報 429 錯誤 | 舉手找老師，不要自己換帳號 |
| ffmpeg 完全不能用 | 老師有備案：預先剪好的片段。你先完成「腳本 + 中文 zh.srt」，回家再燒字幕 |

## 課後延伸

1. **自選題**：用你自己找的 CC 影片再做一次，見 [homework-own-video.md](homework-own-video.md)。
2. **讓 Skill 變好用**：拿你的 SKILL.md 去剪第二支影片，每次踩到新的坑就補進去。
3. **看看別人的 Skill**：網路上有現成的「影片轉 Short」skill。怎麼判斷能不能信、怎麼安裝，見 [04-skills](../04-skills/)。
