# 常見問題排除

> 先找到跟你錯誤訊息最像的那一段。找不到的話，把整段錯誤訊息複製給 Claude，請它用白話解釋。

萬用提示詞（貼進 Claude 面板）：

```
我在 Windows 上遇到這個錯誤，請用白話告訴我是什麼意思，以及一步一步怎麼修。
修之前先告訴我你要執行什麼指令，等我同意再執行。
錯誤訊息：
<把錯誤訊息整段貼在這裡>
```

---

## 1. 裝好了，卻說「找不到指令」

**症狀**：輸入 `ffmpeg`、`git` 或 `claude`，出現 `is not recognized as the name of a cmdlet` 或「不是內部或外部命令」。

**原因**：電腦用一張叫 PATH 的清單來找指令。軟體剛裝好時，已經開著的視窗還在用舊清單。

**修法**：

1. 關掉**所有** PowerShell 視窗，也關掉 VS Code。
2. 重新打開，再試一次。
3. 還是不行，登出 Windows 再登入，或重開機。

**特例**：在 PowerShell 打 `claude` 找不到，但 VS Code 的 Claude 面板正常，這是正常的。VS Code 擴充套件不會把 `claude` 加進 PATH，上課只用面板就夠了。

## 2. 打 `python` 卻跳出 Microsoft Store

> 上課預設不需要 Python。只有你選做 faster-whisper 時才會遇到。

**症狀**：在終端機輸入 `python`，結果打開了 Microsoft Store。

**原因**：Windows 內建一個「捷徑」，把 `python` 導向商店。

**修法（二選一）**：

- 改用 `py` 指令，例如 `py -3.12 --version`。
- 關掉捷徑：開始 → 設定 → 搜尋「應用程式執行別名」（App execution aliases）→ 把 `python.exe` 和 `python3.exe` 關掉【待講師確認：Windows 11 目前的設定路徑名稱】。

## 3. 使用者名稱是中文，或資料夾在 OneDrive

**症狀**：ffmpeg 說找不到檔案、路徑亂碼，或檔案存不進去、被鎖住。

**原因**：如果你的使用者資料夾是 `C:\Users\王小明\`，或桌面、文件被 OneDrive 同步，路徑裡有中文、空白，或檔案正在同步被鎖住，ffmpeg 很容易出錯。

**修法**：影片練習**一律在 `C:\shorts` 工作**。把老師給的 mp4、SRT 都放進去，在 VS Code 用「檔案 → 開啟資料夾」打開 `C:\shorts`。

```powershell
New-Item -ItemType Directory -Force C:\shorts
```

檔名也請用英文、數字、底線，不要有中文和空白。例如 `bengio_1080.mp4`、`zh.srt`。網站練習的圖片檔名也是同樣原則。

## 4. ffmpeg 燒字幕時，路徑裡的冒號出錯

**症狀**：ffmpeg 用 `subtitles=` 加字幕時報錯，例如 `Unable to open` 或參數解析錯誤，而且你的指令裡有 `C:\...` 這種完整路徑。

**原因**：在 ffmpeg 的濾鏡（filter，處理畫面的那一段參數）裡，冒號 `:` 是用來分隔參數的。`C:` 的冒號會讓它誤判。

**修法（最簡單）**：先切換到檔案所在的資料夾，再用相對路徑，也就是只寫檔名：

```powershell
cd C:\shorts
ffmpeg -i clip.mp4 -vf "subtitles=zh.srt" out.mp4
```

也可以直接跟 Claude 說：

```
燒字幕時請先 cd 到 C:\shorts，subtitles= 只用相對路徑的檔名，不要用 C:\ 開頭的完整路徑。
```

一定要寫完整路徑時，冒號要跳脫：`subtitles='C\:/shorts/zh.srt'`（舊討論串的寫法，新版 ffmpeg 行為不保證相同，優先用相對路徑）。

## 5. PowerShell 不讓我執行 .ps1 腳本

**症狀**：執行 `setup-shorts.ps1` 時出現「因為這個系統上已停用指令碼執行」（`running scripts is disabled on this system`）。

**原因**：Windows 預設會擋下載來的腳本，這是安全機制。

**修法**：用下面這行執行，只對這一次有效，不會改電腦設定：

```powershell
powershell -ExecutionPolicy Bypass -File .\setup-shorts.ps1
```

執行前請先打開 .ps1 檔看一下內容。只執行你看得懂、或來源可信的腳本。這也是之後裝 skill 的好習慣。

## 6. PowerShell 和 CMD 的指令貼錯視窗

Windows 有兩種終端機：**PowerShell**（藍底或黑底，提示字前面有 `PS`）和 **CMD**（命令提示字元，黑底，沒有 `PS`）。兩者的指令寫法不同。

| 症狀 | 原因 | 修法 |
|---|---|---|
| `The token '&&' is not a valid statement separator` | 在舊版 PowerShell 裡貼了 CMD 的指令 | 改用 PowerShell 版本的指令，或開 CMD 再貼 |
| `'irm' is not recognized` | 在 CMD 裡貼了 PowerShell 的指令 | 開 PowerShell 再貼 |

看不出來自己開的是哪一種，就看提示字前面有沒有 `PS`。這份寶典的指令，沒有特別註明的都是 PowerShell。

## 7. 防毒軟體把 ffmpeg 當成病毒

**症狀**：ffmpeg 裝完又不見，或執行時被擋，防毒軟體跳出警告。

**原因**：防毒軟體有時會誤判命令列工具（例如 ffmpeg.exe、yt-dlp.exe）。

**修法**：

1. 確認你是從腳本（winget）或官方管道裝的，不是從不明網站下載。
2. 在防毒軟體的隔離區把它還原，並加入例外清單。
3. 不確定安不安全時，不要自己硬解除，先問老師或助教。學校電腦如果有統一管理的防毒，請找學校資訊單位。

## 8. Claude 面板登入相關

| 症狀 | 可能原因 | 修法 |
|---|---|---|
| 找不到 Console 登入選項 | 擴充套件版本太舊 | 更新 Claude Code 擴充套件到最新版（Console 登入需要 v2.1.324 以上） |
| 登入後 `/status` 不是 Console | 登到 Claude.ai 訂閱帳號了 | 在面板輸入 `/logout`，重新選 Console 登入【待講師確認：VS Code 面板的登出方式】 |
| 收不到邀請信 | 被歸到垃圾信，或 email 打錯 | 查垃圾信件匣；還是沒有就聯絡老師確認 email |
| `/model` 顯示 Opus | 預設模型就是 Opus | 輸入 `/model sonnet` |
| 出現 429 錯誤或「rate limit」 | 全班同時用，暫時超過速率上限 | 等 1 分鐘再試，不要連續狂按重送 |
| 說額度用完或超過上限 | 個人或課程的花費上限到了 | 截圖告訴老師 |

## 9. 硬碟空間不夠

影片練習至少要 5 GB。在 PowerShell 查看 C 槽剩多少：

```powershell
[math]::Round((Get-PSDrive C).Free / 1GB, 1)
```

不夠的話，清掉「下載」資料夾和資源回收筒。

---

## 安全提醒

不管遇到什麼錯誤，**都不要**把 API key、密碼、`sk-ant-` 開頭的字串貼進聊天群組、GitHub 或任何公開地方。求助時截圖前，先確認畫面上沒有這些東西。
