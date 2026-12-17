# 影片實作設計：用 Claude Code 把外國訪談剪成 60 秒中文字幕 Short

## 先講結論

1. **素材從 Wikimedia Commons 下載，不要從 YouTube。** Commons 每個檔案頁都寫明授權，能直接下載原始檔，也不會碰到 YouTube 服務條款禁止下載的問題，Windows 上也不用另外裝 yt-dlp 和 Deno。
2. **標準題用 Yoshua Bengio: Extra footage 2（下表 A3，VPRO《The Mind of the Universe》，30 分鐘，CC BY-SA）。** 原本建議的 A（和 MILA 學生討論）官方字幕檔是空的；A3 有官方英文字幕，學生不用自己轉逐字稿。學生下載整支，不另外切段。
3. **TED 不能用。** TED 官方寫明 CC BY-NC-ND 4.0，禁止剪接、截短、做片段。
4. **工具只裝三樣：ffmpeg、Python、faster-whisper。** Claude 負責排故事大綱、翻譯中文字幕、寫 ffmpeg 指令。現成的 Shorts skill 留到課後再介紹；課堂上讓學生聊著聊著自己做出來，最後再整理成自己的 SKILL.md。這跟「拆解流程、迭代、沉澱」的教學方式一致。

---

## 1. 合法素材

### 1.1 各種來源能不能剪

| 來源 | 授權 | 能剪成 Short 嗎 | 查證狀態 |
|---|---|---|---|
| **TED Talks** | CC BY-NC-ND 4.0。官方明文禁止 edit、remix，也禁止「sharing truncated versions or clips」，連未經授權的翻譯、配音都不行 | ❌ 不行 | 已開官方頁確認：[TED Talks Usage Policy](https://www.ted.com/about/programs-initiatives/ted-talks/ted-talks-usage-policy) |
| **YouTube「創用 CC」篩選** | CC BY。搜尋結果頁 → 篩選器 → 創用 CC。官方說明頁的授權連結指向 4.0 版 | ✅ 可以，要標出處。但篩選結果偶爾會錯，要到每支影片的說明欄再確認一次 | 已開官方頁：[YouTube License types](https://support.google.com/youtube/answer/2797468?hl=en) |
| YouTube 的 CC 從 3.0 改為 4.0 | Commons 的模板頁寫「2025-08-01 起改為 4.0，不溯及既往」 | 不影響能不能用 | ⚠️ 未驗證，只看到 Commons 模板頁，沒找到 YouTube 官方公告：[Template:YouTube CC-BY 4.0](https://commons.wikimedia.org/wiki/Template:YouTube_CC-BY_4.0) |
| **YouTube 服務條款** | 禁止「存取、重製、下載…任何內容」，除非取得服務的明確授權，或 YouTube 和著作權人的事先書面許可 | ⚠️ 即使影片是 CC BY，用 yt-dlp 下載仍屬條款灰色地帶，所以課堂上改從 Commons 下載 | 已開：[YouTube 服務條款](https://www.youtube.com/static?template=terms) |
| **Wikimedia Commons** | 每個檔案頁都有授權欄（CC BY、CC BY-SA、公有領域） | ✅ 最推薦。可下載原始檔，部分檔案附英文字幕（TimedText） | 已開多個檔案頁，見 1.2 |
| **VPRO《The Mind of the Universe》** | 官網頁尾寫「Remix, re-use and edit under CC-BY-SA」，徽章是 CC BY-SA 4.0；Commons 上的版本標 CC BY-SA 3.0 NL。官網說訪談可下載，附自動產生的字幕 | ✅ 可以，衍生作品也必須用 CC BY-SA 釋出 | 已開：[themindoftheuniverse.org/about](https://themindoftheuniverse.org/about) |
| **MIT OCW / Harvard CS50** | CC BY-NC-SA 4.0 | ✅ 非營利課堂可改作，要姓名標示和相同方式分享。OCW 有部分第三方素材除外 | 已開：[CS50 License](https://cs50.harvard.edu/x/2025/license/)。OCW 只看了搜尋摘要：[OCW terms](https://ocw.mit.edu/terms) |
| **NASA 等美國聯邦政府影片** | 一般不受美國著作權保護 | ✅ 可以，但徽標不能用，影片裡的第三方音樂、畫面要另外查 | 只看了搜尋摘要：[NASA Images and Media Guidelines](https://www.nasa.gov/nasa-brand-center/images-and-media/) |
| **Internet Archive** | 依上傳者標示，可用 `licenseurl:http*by*` 搜尋 | ✅ 可以，逐檔確認 | 只看了搜尋摘要：[archive.org 搜尋說明](https://help.archive.org/help/search-a-basic-guide/) |
| **Creative Commons 自家 Podcast《Open Minds》** | 每集 CC BY 4.0 | ✅ 可用，但只有聲音，要搭配畫面（音波圖或字卡） | 只看了搜尋摘要：[Apple Podcasts 頁](https://podcasts.apple.com/podcast/id1554356942) |

### 1.2 推薦的候選影片

下面每一筆我都開過 Commons 檔案頁，確認過授權、長度和來源。

| # | 影片 | 長度 | 授權 | 適合做什麼 | 注意 |
|---|---|---|---|---|---|
| A（原本的標準題，沒有字幕） | [Yoshua Bengio Extra Footage 1: Brainstorm with students（VPRO）](https://commons.wikimedia.org/wiki/File:Yoshua_Bengio_Extra_Footage_1-_Brainstorm_with_students-VPRO-The_Mind_of_the_Universe.ogv) | 20:08 | CC BY-SA 3.0 NL | 圖靈獎得主在 MILA 跟學生討論 backpropagation 怎麼推廣，跟「學界 vs 業界」主題直接相關 | 原檔是 1080p ogv，約 1GB。老師要先轉成 mp4 再發給學生，見第 4 節 |
| A2（備案） | [Yoshua Bengio Extra Footage 3](https://commons.wikimedia.org/wiki/File:Yoshua_Bengio-_Extra_Footage_3-VPRO-The_Mind_of_the_Universe.ogv) | 10:30 | CC BY-SA 3.0 NL | 解釋他用的方程式，也聊他喜歡的歌，有反差感，好下 hook | 395MB |
| **A3（現在的標準題）** | [Yoshua Bengio Extra footage 2](https://commons.wikimedia.org/wiki/File:Yoshua_Bengio-_Extra_footage_2-VPRO-The_Mind_of_the_Universe.ogv) | 30:21 | CC BY-SA 3.0 NL | deep learning 和 AI 的未來 | 只有它有官方英文字幕；學生從官網下載整支 mp4 和 SRT |
| **B（學生自選或暖身題）** | [Wikimedia CEO Maryana Iskander Interview（Wikimania 2025）](https://commons.wikimedia.org/wiki/File:Wikimedia_CEO_Maryana_Iskander_Interview_by_Delwar.webm) | 3:04 | **CC BY 4.0** | 2025 年的新素材，提到「human at the center of the technology」 | 短、轉錄快，也適合當備案 |
| C（話題性高） | [We caught up with AMD's CEO Lisa Su to talk about AI!（極客灣 Geekerwan）](https://commons.wikimedia.org/wiki/File:We_caught_up_with_AMD's_CEO_Lisa_Su_to_talk_about_AI!.webm) | 10:06 | CC BY 3.0（來源：[YouTube](https://www.youtube.com/watch?v=UA_oGpM7Mtc)） | 台灣學生對蘇姿丰有共鳴 | ⚠️ Commons 頁寫「License review needed」，授權還沒經管理員複核。⚠️ 片中講什麼語言、有沒有 AMD 活動畫面，我都沒確認。建議只當老師示範，不要列為標準題 |
| D | [Pascale Fung on building robots with empathy（VPRO，港科大）](https://commons.wikimedia.org/wiki/File:Pascale_Fung_on_building_robots_with_empathy-VPRO-The_Mind_of_the_Universe.ogv) | 43:41 | CC BY-SA 3.0 NL | 亞洲女性 AI 研究者，主題是同理心機器人 | 太長，要先挑區間 |
| E | [Yoshua Bengio: Machine Learning Projects Against COVID-19（IBM Research）](https://commons.wikimedia.org/wiki/File:Yoshua_Bengio-_Machine_Learning_Projects_Against_COVID-19.webm) | 45:51 | CC BY 3.0 | 有英文 CC 字幕 | ⚠️ 授權未複核，影片太長 |

> 坦白說：條件全部符合（CC BY 不帶 SA、5–20 分鐘、AI 或職涯主題、英文訪談）而且授權已複核的，我沒找到。最接近的是 A（帶 SA）和 C（還沒複核）。如果一定要 CC BY 且是 2025–2026 年的素材，B 最穩，只是它只有 3 分鐘。

**CC BY-SA 素材的片尾出處卡範本**（Short 最後 2 秒，或寫在上傳說明欄）：
```
Source: "Yoshua Bengio: Extra footage 2", VPRO – The Mind of the Universe,
themindoftheuniverse.org, CC BY-SA 3.0 NL. Edited (cut, cropped, Chinese subtitles) by <學生名>. This Short: CC BY-SA.
```

### 1.3 台灣法規（已開全國法規資料庫，現行條文為 111 年 6 月 15 日修正版）

- **第 46 條**：學校和授課老師「為學校授課目的之必要範圍內，得重製、公開演出或公開上映已公開發表之著作」。如果有合理技術措施，擋住沒有學籍或沒選課的人，也可以公開傳輸。
- **第 63 條第 2 項**：「依第四十六條…規定得利用他人著作者，得改作該著作。」所以在課堂內剪輯、加字幕（改作）有法源。
- **第 64 條**：要明示出處。**第 65 條**：判斷合理使用的四個基準，包括是否為非營利教育目的、利用的質與量占全部的比例等。
- **課堂上要講清楚的界線**：第 46 條只保障「學校授課」範圍。學生把作品**公開上傳**到 YouTube 或 IG，就不在第 46 條保障內。所以標準題一定要用 CC 素材，學生作品才能合法公開，這也是要堅持用 CC 素材的實際理由。
- 出處：[著作權法全文](https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=J0070017)、[第 63 條](https://law.moj.gov.tw/LawClass/LawSingle.aspx?pcode=J0070017&flno=63)。智慧局另有「教師授課著作權錦囊」，我只看到搜尋摘要，沒有開頁確認。

---

## 2. 工具鏈

### 2.1 課堂最小工具組

| 步驟 | 工具 | 選這個的原因 |
|---|---|---|
| 取得素材 | 老師預先發的 mp4（USB 或區網），或從 Commons 直接下載 | 不碰 YouTube 條款，不用 Deno |
| 轉逐字稿 | **faster-whisper**（Python，CPU 用 int8） | 官方 README 寫 **不需要另外裝 FFmpeg**（用 PyAV）。在 i7-12700K、8 執行緒上，small 模型轉 13 分鐘音訊，int8 要 1 分 42 秒，batch_size=8 時 51 秒（已驗證：[README](https://github.com/SYSTRAN/faster-whisper)）。學生筆電會比較慢，需要實測 |
| 排故事大綱、選段落 | Claude Code，直接讀 SRT | 這是課程重點：跟 AI 對話 |
| 剪輯、轉直式、燒字幕 | ffmpeg | 讓 Claude 寫指令，學生負責看懂並提出修改 |
| 中文字幕 | Claude 直接翻譯 SRT | 不用額外的 API。課堂贊助的 Claude 額度就夠 |
| 字型 | Windows 內建「Microsoft JhengHei（微軟正黑體）」 | 不用另外裝 Noto CJK |

**為什麼不用 Whisper API**：課堂贊助的是 Claude 額度，Claude 本身不能轉錄音訊。用 OpenAI 或 ElevenLabs 都要另外的金鑰和費用。

**yt-dlp 只在學生下載自己的素材時才需要。** 現在下載 YouTube 需要 JS runtime，預設只啟用 Deno，最低版本 2.3.0（已驗證：[yt-dlp EJS wiki](https://github.com/yt-dlp/yt-dlp/wiki/EJS)）。它也可以用 `--write-auto-subs` 直接抓 YouTube 自動字幕，就能跳過 Whisper。

### 2.2 現成的 Skill 和專案（課後推薦用，不建議課堂上裝）

| 專案 | 需求 | Windows | 授權 | 課程定位 | 查證 |
|---|---|---|---|---|---|
| [browser-use/video-use](https://github.com/browser-use/video-use) | ffmpeg（必要）、**ElevenLabs API key**（Scribe 轉錄）、Python 和 uv；yt-dlp 選配 | README 只有 macOS 的 brew 指令 | MIT | 「業界級」示範：會剪掉贅字、調色、驗證剪接點、留 project.md 記錄。老師可以秀成果，學生不要裝 | 已開 |
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | Node.js 22.19 以上、FFmpeg、headless Chrome | 有 Windows 版 Studio app；CLI 在 Windows 的狀況沒寫 | Apache-2.0 | 用 HTML 做動態字幕和片頭動畫，是進階加分項。是否支援 9:16 沒有明寫 | 已開 |
| [Remotion skills](https://www.remotion.dev/docs/ai/skills) | `npx skills add remotion-dev/skills`；有 `/remotion-captions` 等 skill | 可用 | 個人和 3 人以下公司免費，其他要買授權（[pricing](https://www.remotion.dev/docs/license/pricing)）。教育用途的條件沒寫，要用官方 quiz 確認 | 進階 | 已開 |
| [arcticloud/ai-stream-clipper](https://github.com/arcticloud/ai-stream-clipper) | Python 3.9 以上、5GB 空間；說「set up the clipper」它會自己裝 ffmpeg、yt-dlp 和轉錄模型 | ✅ 有寫支援 Windows 10/11 | MIT | 最接近「直接請 AI 幫你裝 skill」的示範：不需要 API key，44 stars | 已開 |
| [KrillioSokolov/yt-shorts](https://github.com/KrillioSokolov/yt-shorts) | Python 3.10 以上、ffmpeg、yt-dlp、Deno；有 Windows 版 install.ps1 | ✅ | ⚠️ **沒寫授權**，0 stars | 剛好可當「怎麼判斷 skill 好壞」的反面教材 | 已開 |
| [ritu-dadhwal4/youtube-clipper-skill](https://github.com/ritu-dadhwal4/youtube-clipper-skill) | whisper.cpp、Homebrew | ❌ 要 WSL | MIT，0 stars | 不推薦 | 已開 |
| joe-jns/long-video-to-shorts、Harmish001/yt-shorts-clipper、AgriciDaniel/claude-shorts | — | — | — | — | ⚠️ 只看了搜尋摘要，沒開頁 |

**可以直接拿來講 skill 選擇的例子**：同樣是 YouTube 轉 Short 的 skill，有 Windows 安裝說明、有 MIT 授權、有人用的 `ai-stream-clipper`，跟沒寫授權、0 stars 的 `yt-shorts` 放在一起比，判斷標準就很清楚：**看授權、看平台支援、看有沒有人用、看它要你的什麼金鑰。**

### 2.3 Windows 常見問題（學生會卡的地方）

1. **裝完沒抓到 PATH**：winget 裝完以後要**關掉終端機再開**，Claude Code 也要重開。
2. **Python 被導去 Microsoft Store**：輸入 `python` 結果跳出商店。要從「應用程式執行別名」關掉，或用 `py` 指令。
3. **使用者名稱是中文、或桌面在 OneDrive 同步資料夾**：ffmpeg 的 filter 路徑和同步鎖檔都容易出事。**一律在 `C:\shorts\` 工作。**
4. **ffmpeg 的 `subtitles=` 遇到 Windows 磁碟機代號的冒號會壞**：冒號在 filter 裡是參數分隔符，要寫成 `subtitles='C\:/path/x.srt'`。最簡單的做法是 **cd 到檔案所在的資料夾，用相對路徑 `subtitles=zh.srt`**。（來源：[ffmpeg trac #3334](https://trac.ffmpeg.org/ticket/3334)，是舊討論串，不保證新版行為一樣）
5. **PowerShell 執行原則擋 .ps1**：用 `powershell -ExecutionPolicy Bypass -File setup.ps1` 執行。
6. **模型下載**：faster-whisper 第一次執行會下載模型。50 個人同時抓，校園網路會塞住。**老師預先把模型快取放進 USB。**（small 模型多大我沒有查證，類似專案寫約 470–480MB）
7. **硬碟空間**：每人至少留 5GB。
8. **防毒軟體**會誤判 yt-dlp.exe 或 ffmpeg.exe。

### 2.4 課前預裝腳本 `setup-shorts.ps1`

學生上課前一週自己跑，或交給 Claude Code 代跑：
```powershell
# Pre-install for the Shorts exercise (run in PowerShell)
winget install -e --id Gyan.FFmpeg
winget install -e --id Python.Python.3.12
# optional, only if students want to fetch their own YouTube material:
# winget install -e --id yt-dlp.yt-dlp ; winget install -e --id DenoLand.Deno
New-Item -ItemType Directory -Force C:\shorts | Out-Null
py -3.12 -m pip install -U faster-whisper
# smoke test (prints versions; must not error)
ffmpeg -version | Select-Object -First 1
py -3.12 -c "import faster_whisper; print('faster-whisper OK')"
```
⚠️ winget 的套件 ID，各家文章寫法不一致（例如 `Gyan.FFmpeg` vs `yt-dlp.FFmpeg`），發出去前請用 `winget search ffmpeg` 實測一次。

**檢核清單**（課前回報截圖）：☐ `ffmpeg -version` 有輸出 ☐ `faster-whisper OK` ☐ `C:\shorts` 已建立 ☐ Claude Code 能登入 ☐ 剩餘空間 ≥ 5GB ☐ 已拿到標準素材 `bengio.mp4`

---

## 3. 故事拆解

### 3.1 Short 拆解流程卡（印成 A5，學生桌上放一張）

```
┌──────────── 60 秒 Short 拆解流程卡 ────────────┐
│ ① 看懂：這段訪談在講什麼？（讓 AI 列 5 個主題）  │
│ ② 選一個：只留 1 個觀點（不能貪心）              │
│ ③ 找金句：哪一句話能單獨成立、會讓人停下來？      │
│ ④ 排結構：                                      │
│    0–3s   HOOK   最反直覺／最有衝突的一句         │
│    3–15s  脈絡   他是誰、在回答什麼問題           │
│    15–50s 核心   1 個觀點 + 1 個例子              │
│    50–60s PAYOFF 結論／金句回扣 hook + 出處卡     │
│ ⑤ 剪：只用原句，不竄改語意（倫理底線）            │
│ ⑥ 驗：關掉聲音看字幕懂不懂？前 3 秒想不想滑走？   │
└────────────────────────────────────────────────┘
```

- 「前 3 秒定生死」和「留存率 70% 以上」都是**業界經驗值，不是 YouTube 官方數字**。我沒找到 YouTube 或 Creator Insider 的官方說法，只能引到第三方文章（例如 [vidIQ](https://vidiq.com/blog/post/viral-video-hooks-youtube-shorts/)）。上課時要講成經驗法則。
- YouTube Studio 裡確實有「Viewed vs. swiped away」這個指標可以看（來源是第三方說明，⚠️ 未開官方頁）。
- Shorts 長度上限是 **3 分鐘**，2024-10-15 起，適用直式或方形影片（已驗證：[YouTube Help](https://support.google.com/youtube/answer/15424877?hl=en)）。60 秒是教學上的選擇，不是平台限制。
- **反直覺的開頭在訪談裡通常是後半段的某句話**，所以要先看完整份逐字稿再剪，不要從片頭開始剪。這是這個練習最值得學的一點。

### 3.2 對話提示範本（學生照著改）

```
1. 這是一段訪談逐字稿（bengio.srt）。用繁體中文列出 5 個主題，每個附時間碼與一句最有力的原句。
2. 我的觀眾是台灣大學生。從中挑 1 個最能讓他們「停下來」的觀點，說明為什麼。
3. 用「Hook(0-3s) / 脈絡 / 核心 / Payoff」幫我排 60 秒腳本，只能用原句，標出每段的起訖時間碼，總長 55–65 秒。
4. 不要給我答案，先問我 2 個問題幫我自己選 hook。
```
第 4 條是刻意設計的：讓 AI 先反問，學生在回答的過程中自己想清楚。這就是「從提問中學」。

---

## 4. 時間估算和備案

### 4.1 新手各步驟時間（**我自己的估計，沒有實測**，請老師課前找 2 位學生試跑校正）

| 步驟 | 老師示範 | 學生（標準題） | 卡關常見原因 |
|---|---|---|---|
| 0. 環境檢查 | 2 分 | 5–10 分 | PATH、Python 別名 |
| 1. 拿素材 | 1 分 | 3 分（USB 或區網） | — |
| 2. 轉逐字稿（20 分鐘素材，CPU） | 預先轉好 | 3–8 分（等待時間，可以同時講解） | 模型下載 |
| 3. 故事大綱（跟 Claude 對話） | 6 分 | 15–20 分 | 想要的太多、選不出一個觀點 |
| 4. 剪片段並串接 | 3 分 | 5–10 分 | 時間碼格式 |
| 5. 轉 9:16 | 2 分 | 5 分 | 臉被裁掉 |
| 6. 翻譯中文字幕並重排時間軸 | 3 分 | 10 分 | 一行太長 |
| 7. 燒字幕、輸出 | 3 分 | 5–10 分 | 冒號路徑、字型 |
| 8. 檢查、迭代 | 3 分 | 10 分 | — |
| 9. 沉澱成 SKILL.md | 3 分 | 10 分 | — |
| **合計** | **約 25–30 分** | **約 75–95 分** | |

在 6 小時的課裡，建議影片段排 **2 小時**：示範 30 分鐘、標準題 75 分鐘、自選題和分享 15 分鐘（自選題課後完成）。

### 4.2 備案分三級，老師課前全部準備好

| 等級 | 觸發條件 | 給學生什麼 | 跳過哪些步驟 |
|---|---|---|---|
| **L1** | 網路慢、下載失敗 | `bengio_1080.mp4`（老師用原始 ogv 轉好的 1080p H.264，不要用 480p 版，裁成直式會糊） | 步驟 1 |
| **L2** | Whisper 裝不起來或跑太慢 | `bengio.srt`，老師預先轉好的英文逐字稿。VPRO 官網本身也提供自動字幕檔（[範例 SRT](https://themindoftheuniverse.org/static/transcripts/Yoshua_Bengio/Yoshua_Bengio.srt)，⚠️ 格式不完全標準，毫秒位數不一致，要先請 Claude 清理） | 步驟 2 |
| **L3** | ffmpeg 完全沒辦法用 | 預剪好的 60 秒橫式片段，加上 `script.md` 腳本。學生只做「大綱 → 中文字幕 SRT」，回家再燒字幕 | 步驟 4、5、7 |
| L0 | 時間不夠 | 改用 B 素材（3 分鐘），轉錄 30 秒就完成 | — |

**標準素材要預先轉檔**（老師課前用自己電腦跑）：
```powershell
ffmpeg -i "Yoshua_Bengio_Extra_Footage_1-...ogv" -c:v libx264 -crf 20 -preset medium -c:a aac -b:a 128k bengio_1080.mp4
```

---

## 5. 老師示範腳本（約 30 分鐘，邊講邊做）

| 時間 | 老師說什麼 / 做什麼 | 對 Claude 說的話（投影） |
|---|---|---|
| 0:00 | **開場**：「業界做短影音，剪接只花 20% 時間，80% 在決定剪什麼。今天 AI 幫你處理剪接那 20%，那 80% 要靠你自己判斷。」先秀成品 60 秒 Short | — |
| 0:03 | **授權先講**：TED 為什麼不能用、Commons 的授權欄在哪裡、CC BY-SA 是什麼意思（翻 1.1 表） | — |
| 0:07 | **拆解流程**：先不碰工具，在白板寫 6 步（流程卡） | — |
| 0:10 | 開 Claude Code，cd 到 `C:\shorts` | 「我要把 bengio_1080.mp4 做成 60 秒中文字幕直式 Short。先不要動手，幫我列出完整步驟和需要的工具，檢查我電腦裝了沒。」 |
| 0:12 | 讓它跑 faster-whisper（或直接用預轉好的 SRT） | 「用 faster-whisper small、int8、CPU，產出 bengio.srt，要 word timestamps。」 |
| 0:14 | **故事環節（重點，放慢講）** | 3.2 節的提示 1 → 2 → 4。老師現場回答 AI 的反問，示範「迭代」 |
| 0:20 | 選定腳本後剪接 | 「依腳本時間碼剪出片段並串接成 clip.mp4，剪接點前後留 0.1 秒，加 30ms 淡入淡出避免爆音。」 |
| 0:22 | 轉直式，**示範失敗**：先置中裁切，臉被切掉 → 改成背景模糊、主畫面置中 | 「改成 1080x1920，背景用原畫面放大加模糊，主畫面置中。」 |
| 0:25 | 中文字幕 | 「把 clip 的英文字幕翻成台灣用語繁中，每行 ≤ 14 字，口語，專有名詞保留英文，時間軸對齊 clip。」 |
| 0:27 | 燒字幕，**示範冒號路徑報錯**，再修好 | 「用微軟正黑體燒進去，放畫面下方三分之一，加黑邊。用相對路徑。最後 2 秒加出處卡。」 |
| 0:29 | **沉澱（收尾重點）** | 「把我們剛剛的流程整理成一個 SKILL.md，放在 .claude/skills/interview-to-short/，包含步驟、指令、踩過的坑、出處卡格式。」並帶出「這就是 skill，你剛剛自己做了一個」 |

---

## 6. 學生學習單大綱

**《用 AI 剪一支 60 秒 Short》學習單**

- **Part 0 授權檢核**：素材名稱＿＿、授權＿＿、能不能剪？□ 能 □ 不能，理由＿＿。出處卡要寫什麼＿＿
- **Part 1 拆解**：照流程卡，用自己的話寫出 6 步
- **Part 2 理解素材**：AI 列的 5 個主題（貼上），我選第＿＿個，因為＿＿
- **Part 3 腳本表**
  | 段落 | 時間碼 | 原句（英） | 字幕（中） | 我為什麼這樣排 |
  |---|---|---|---|---|
  | Hook 0–3s | | | | |
  | 脈絡 | | | | |
  | 核心 | | | | |
  | Payoff | | | | |
- **Part 4 迭代紀錄**：我對 AI 下了哪 3 個修正指令？哪一次改得最多？
- **Part 5 自我檢查**：☐ 靜音也看得懂 ☐ 前 3 秒有 hook ☐ 沒有扭曲原意 ☐ 有出處卡 ☐ 字幕沒被畫面切掉 ☐ 長度 55–65 秒
- **Part 6 沉澱**：我的 SKILL.md 存在＿＿，下次換素材要改哪 2 個地方？
- **Part 7 自選題（課後）**：用 YouTube「創用 CC」篩選找一支影片，填 Part 0 到 Part 5，到 Commons 或影片說明欄確認授權後才能動手

---

## 7. 放進 GitHub 寶典的素材

`/04-video-short/` 底下放：流程卡 PNG、學習單、`setup-shorts.ps1`、3.2 節的提示範本、出處卡範本、合法素材清單（1.2 表），還有 2.2 的 skill 比較表加上「怎麼判斷 skill 好壞」4 個問題（授權、平台、有沒有人用、要什麼金鑰）。老師示範時整理出的 `interview-to-short/SKILL.md` 也放進去當範例。

---

## 查證說明

**已親自開頁查證**：TED 使用政策；YouTube 授權說明頁、服務條款（中文版）、3 分鐘 Shorts 說明；全國法規資料庫的著作權法第 46、52、63、64、65 條；Commons 上 Bengio ×4、Pascale Fung、Maryana Iskander、Lisa Su、IBM Bengio、KI-Campus、Danaylov 各檔案頁；themindoftheuniverse.org/about 和 Bengio 的 SRT 檔；CS50 授權頁；GitHub 上的 video-use、hyperframes、faster-whisper README、yt-dlp EJS wiki、ai-stream-clipper、yt-shorts、youtube-clipper-skill；Remotion 的 skills 頁和 pricing 頁。

**未查證，只看了搜尋摘要或第三方文章**：YouTube 的 CC 在 2025-08-01 改為 4.0（只有 Commons 模板頁說）；NASA 媒體規範細節；MIT OCW 條款細節；Internet Archive 搜尋語法；《Open Minds》的 CC BY 授權；前 3 秒和 70% 留存的 hook 數據（第三方經驗值）；winget 套件 ID；joe-jns、Harmish001、AgriciDaniel 這三個 skill；ffmpeg 冒號跳脫在新版是否仍然一樣；small 模型大小約 470MB；Lisa Su 那支影片的語言和畫面內容；第 4 節所有時間估計（是我推估的，沒有實測）。