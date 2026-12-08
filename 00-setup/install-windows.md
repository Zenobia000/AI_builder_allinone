# Windows 安裝步驟

> 搭配 [README.md](README.md) 的檢查表使用。每一段最後都有「怎麼確認裝好了」。

先認識兩個名詞：

- **終端機**：一個打字下指令給電腦的視窗。這份說明用的是 Windows 內建的 **PowerShell**。打開方式：按開始鍵，輸入 `PowerShell`，按 Enter。
- **PATH**：電腦用來「找指令在哪裡」的一張清單。軟體裝好後，要**關掉終端機再重開**，新的 PATH 才會生效。這是新手最常卡的地方。

---

## 1. VS Code

VS Code 是微軟出的免費編輯器。這堂課我們在裡面寫網頁、看檔案，也在裡面跟 Claude 對話。

1. 到 VS Code 官方網站下載 Windows 版安裝檔【待講師確認：下載網址】。
2. 執行安裝檔，選項維持預設即可。建議勾選「加入 PATH」和「在檔案總管右鍵選單加入『以 Code 開啟』」【待講師確認：安裝畫面上的實際選項名稱】。
3. 版本需要 **1.94.0 以上**。

**怎麼確認裝好了**：VS Code 打得開。版本可以在選單「說明 → 關於」查看。

## 2. Claude Code 擴充套件

擴充套件就是 VS Code 的外掛，裝上後 VS Code 裡會多一個跟 Claude 對話的面板。

1. 打開 VS Code，點左邊的「擴充功能」圖示（四個方塊的那個）。
2. 搜尋 `Claude Code`，認明發行者是 **Anthropic**，按安裝【待講師確認：擴充套件市集上的正式名稱與發行者顯示】。
3. 裝好後，VS Code 裡會出現 Claude 的面板或圖示。

**怎麼確認裝好了**：打得開 Claude 面板，看到登入畫面。

> 小提醒：擴充套件裡已經包含 Claude Code 本體，但**不會**把 `claude` 指令加進 PATH。所以在 PowerShell 輸入 `claude` 找不到指令是正常的，不影響上課。要在終端機用，請看最後一節。

## 3. 接受 Claude Console 邀請，然後登入

這堂課的 Claude 額度由課程贊助。老師會把你加入課程的 Claude Console 組織（Console 是 Anthropic 給開發者用的管理後台），你用這個帳號登入就能用額度，**不需要自己付費，也不需要拿到任何 API key**。

1. 收信：老師會寄邀請信到你報名時留的 email【待講師確認：寄件者與信件主旨】。找不到請查垃圾信件匣。
2. 點信裡的連結，接受邀請，完成 Console 帳號註冊或登入。
3. 回到 VS Code 的 Claude 面板，登入方式選 **Anthropic Console**（畫面上可能寫「Anthropic Console (no API key)」）。這個按鈕需要擴充套件版本 v2.1.324 以上；找不到的話，先把擴充套件更新到最新版。
4. 瀏覽器會跳出授權頁，按同意，再回到 VS Code。
5. **不要**選 Claude.ai 訂閱登入（Pro / Max 那種），那是另一種帳號，用不到課程額度。

**怎麼確認裝好了**：

- 在 Claude 面板輸入 `/status`，顯示登入方式是 Console 帳號。
- 輸入 `/model`，確認是 **Sonnet**。如果是 Opus，輸入 `/model sonnet` 切換。

> 為什麼一定要 Sonnet：用課程帳號登入時，預設模型是 Opus，價格是 Sonnet 的 2 倍。這堂課的練習用 Sonnet 就夠了，省下來的額度可以讓你多迭代幾次。

## 4. Git for Windows

Git 是一套記錄檔案修改歷史的工具，業界幾乎每個專案都在用。Claude Code 有裝 Git 時可以用比較完整的工具；之後你要把網站放上 GitHub Pages，或下載這份寶典，也會用到它。

1. 到 Git for Windows 官方網站下載安裝檔【待講師確認：下載網址】。
2. 執行安裝檔，選項全部維持預設，一路按下一步。
3. 裝完後**關掉所有 PowerShell 視窗和 VS Code，再重開**。

**怎麼確認裝好了**：新開一個 PowerShell，輸入：

```powershell
git --version
```

看到類似 `git version 2.xx.x.windows.x` 的一行就是成功。

## 5. ffmpeg（影片練習用）

ffmpeg 是一套用指令剪輯、轉檔影片的免費工具。上課時你不用自己背 ffmpeg 指令，Claude 會幫你寫，你負責看懂、提出修改。

老師會提供練習用的影片（mp4）和英文字幕（SRT），所以**預設你只需要裝 ffmpeg**。

### 方法 A：用安裝腳本（建議）

1. 下載這個資料夾裡的 [setup-shorts.ps1](setup-shorts.ps1)，存到「下載」資料夾。
2. 打開 PowerShell，輸入下面兩行（第一行切換到「下載」資料夾，第二行執行腳本）：

```powershell
cd $HOME\Downloads
powershell -ExecutionPolicy Bypass -File .\setup-shorts.ps1
```

3. 腳本會裝 ffmpeg、建立 `C:\shorts` 資料夾，最後印出 ffmpeg 版本。
4. 跑完後**關掉 PowerShell 再重開**，再檢查一次。

> `-ExecutionPolicy Bypass` 的意思是「這一次允許執行這個腳本」。Windows 預設會擋下載來的 .ps1 檔，這樣寫只對這一次有效，不會改你電腦的設定。

### 方法 B：自己打指令

在 PowerShell 輸入：

```powershell
winget install -e --id Gyan.FFmpeg
```

【待講師確認：winget 套件 ID，請先用 `winget search ffmpeg` 實測】

然後建立工作資料夾：

```powershell
New-Item -ItemType Directory -Force C:\shorts
```

### 為什麼要在 `C:\shorts` 工作

如果你的 Windows 使用者名稱是中文，或桌面、文件資料夾被 OneDrive 同步，ffmpeg 很容易因為路徑出錯。影片練習請一律把檔案放在 `C:\shorts`，路徑短、全英文、不同步，最不容易出事。

**怎麼確認裝好了**：新開一個 PowerShell，輸入：

```powershell
ffmpeg -version
```

第一行出現 `ffmpeg version ...` 就是成功。

## 6. Netlify 帳號（網站練習用）

Netlify 是一個把網頁放上網路的服務。把網頁放上網路、讓別人用網址打開，叫做**部署**。上課時我們會把做好的網站資料夾直接拖進 Netlify Drop 頁面就上線。

**請課前先註冊帳號**，用 Google 或 GitHub 帳號登入最快。原因：全班在教室用同一個網路出口，不登入的匿名上傳可能會被限制數量，而且匿名網站 1 小時內沒認領就會被刪掉。

**怎麼確認裝好了**：能登入 Netlify 網站，看到自己的帳號。

---

## 進階（選做）：在終端機使用 Claude Code CLI

上課用 VS Code 擴充套件就夠了。如果你想在一般終端機裡用 Claude Code，可以另外裝 CLI 版。

在 **PowerShell** 輸入：

```powershell
irm https://claude.ai/install.ps1 | iex
```

如果你用的是 **CMD**（命令提示字元），改用：

```cmd
curl -fsSL https://claude.ai/install.cmd -o install.cmd && install.cmd && del install.cmd
```

裝完**開一個新的終端機**，輸入：

```powershell
claude --version
```

有版本號就成功。有問題可以跑 `claude doctor` 讓它自我診斷。第一次執行 `claude` 時，輸入 `/login` 選 Console 帳號登入，然後一樣用 `/status`、`/model` 檢查。

> PowerShell 和 CMD 的指令不能混用。貼錯視窗會出現語法錯誤，見 [troubleshooting.md](troubleshooting.md#6-powershell-和-cmd-的指令貼錯視窗)。
