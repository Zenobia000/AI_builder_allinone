# 課前準備：上課前把環境裝好，當天才有時間動手

> 對應課程：課前（上課前一週完成）｜需要時間：40–60 分鐘｜難度：★☆☆

這堂課 6 小時裡有一大半時間是實作。如果當天才開始裝軟體，你會一直在等安裝進度條，錯過老師示範。所以請在上課前一週照這一頁做完，並回報截圖。

整份清單只做五件事：

1. 裝 VS Code（寫程式和跟 AI 對話的工作台）
2. 在 VS Code 裡裝 Claude Code 擴充套件，並用課程的 Console 帳號登入
3. 裝 Git for Windows
4. 裝 ffmpeg（影片練習要用）
5. 註冊 Netlify 帳號（網站練習要用）

詳細安裝步驟在 [install-windows.md](install-windows.md)。遇到錯誤先看 [troubleshooting.md](troubleshooting.md)。

---

## 你會學到

- 怎麼在 Windows 上裝好這堂課要用的工具。
- 怎麼確認「真的裝好了」，而不是「好像裝好了」。每一步都有看得到的成功畫面。
- 第一次接觸「終端機」：一個打字下指令給電腦的視窗。Windows 上叫 PowerShell。

## 開始前要有

- 一台 Windows 10（1809 版以上）或 Windows 11 筆電，記憶體 4 GB 以上。
- 硬碟至少留 **5 GB** 空間（影片練習的素材和輸出檔會用到）。
- 一個你會收信的 email：老師會用它寄 Claude Console 的邀請信給你。
- 穩定的網路（建議在家裡裝，不要在上課前十分鐘用學校網路裝）。
- 不需要系統管理員權限，也不需要付費訂閱 Claude。這堂課的 Claude 額度由課程贊助。

> Mac 使用者：這份寶典以 Windows 為主。Mac 的安裝方式【待講師確認：是否提供 Mac 版說明】。

## 步驟（每步附可複製的提示詞）

每一步做完，請對照右邊的「成功長這樣」。全部打勾才算完成。

| # | 要做的事 | 成功長這樣 |
|---|---|---|
| 1 | 安裝 VS Code（1.94.0 以上） | 開得起來，左邊有一排圖示 |
| 2 | 安裝 Claude Code 擴充套件 | VS Code 裡出現 Claude 的面板 |
| 3 | 收信、接受 Claude Console 邀請 | 瀏覽器能登入 Console，看得到課程的組織 |
| 4 | 在 VS Code 的 Claude 面板用 Console 登入 | 面板可以打字，Claude 會回話 |
| 5 | 在 Claude 面板輸入 `/status` | 顯示登入方式是 **Console** 帳號 |
| 6 | 在 Claude 面板輸入 `/model` | 顯示目前模型是 **Sonnet**（不是 Opus） |
| 7 | 安裝 Git for Windows | 新開的 PowerShell 輸入 `git --version` 會顯示版本號 |
| 8 | 安裝 ffmpeg（跑 [setup-shorts.ps1](setup-shorts.ps1)） | 新開的 PowerShell 輸入 `ffmpeg -version` 第一行顯示版本 |
| 9 | 建立工作資料夾 `C:\shorts` | 檔案總管打得開 `C:\shorts` |
| 10 | 用 Google 或 GitHub 帳號註冊 Netlify | 能登入 Netlify 的網站 |

### 第 6 步如果顯示 Opus 怎麼辦

用課程帳號登入時，Claude Code 預設會用 Opus 模型，它的價格是 Sonnet 的 2 倍。課程額度有限，請切換成 Sonnet。在 Claude 面板輸入：

```
/model sonnet
```

上課用的練習資料夾裡已經有設定檔（`.claude/settings.json`），打開練習資料夾時會自動用 Sonnet。但開別的資料夾時，請記得再檢查一次 `/model`。

### 讓 Claude 幫你檢查環境

登入成功後，可以直接請 Claude 幫你檢查。把下面這段貼進 Claude 面板：

```
請幫我檢查這台電腦有沒有準備好上課，逐項告訴我結果，不要安裝或修改任何東西：
1. git --version
2. ffmpeg -version（只要第一行）
3. C:\shorts 資料夾存不存在
4. C 槽還剩多少空間
如果有任何一項失敗，用白話告訴我可能的原因，以及我該看 troubleshooting.md 的哪一段。
```

Claude 執行指令前會先問你要不要允許。看清楚它要跑的指令，確定只是「查看」不是「刪除」，再按允許。

### 回報截圖

完成後請截兩張圖，交到【待講師確認：回報方式，例如表單網址或群組】：

1. VS Code 的 Claude 面板，`/status` 顯示 Console 帳號。
2. PowerShell 視窗，`ffmpeg -version` 和 `git --version` 都有輸出。

## 完成標準

- [ ] VS Code 的 Claude 面板已登入，可以對話
- [ ] `/status` 顯示 Console 帳號
- [ ] `/model` 顯示 Sonnet
- [ ] `git --version` 有輸出
- [ ] `ffmpeg -version` 有輸出
- [ ] `C:\shorts` 已建立
- [ ] C 槽剩餘空間 ≥ 5 GB
- [ ] Netlify 帳號已註冊
- [ ] 已回報截圖

## 卡住了怎麼辦

1. 先看 [troubleshooting.md](troubleshooting.md)，最常見的問題（裝完找不到指令、中文使用者名稱、PowerShell 擋腳本）都在裡面。
2. 把錯誤訊息整段複製給 Claude，問它：「這個錯誤是什麼意思？用白話解釋，給我一步一步的修法。」
3. 還是不行，截圖錯誤畫面，聯絡【待講師確認：助教聯絡方式】。上課當天開課前也會有現場協助時間。

## 安全提醒：API key 絕對不要外流

API key 是一串 `sk-ant-` 開頭的密碼，誰拿到誰就能花課程的額度。

- **不要**把 API key 貼進聊天群組、LINE、Discord、Email 或任何對話框。
- **不要**把 API key 放進 GitHub（包括私人 repo），也不要寫進任何會上傳的檔案。
- 這堂課用 Console 帳號登入，**你不需要自己處理 API key**。如果有人或網頁要你貼 key，先停下來問老師。
- 不小心外流了，馬上告訴老師，老師可以把它作廢。

## 課後延伸

- 課程結束後，老師會把你從課程組織移除，課程額度就不能再用了。想繼續用，可以自己開 Claude 帳號【待講師確認：課後要推薦哪種方案】。
- 進階：想在一般終端機（不經過 VS Code）使用 Claude Code，可以裝 CLI 版，見 [install-windows.md](install-windows.md) 最後一節。
- 下一章：[01-mindset](../01-mindset/)。
