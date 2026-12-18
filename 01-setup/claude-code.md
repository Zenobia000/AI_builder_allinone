# 第二步：讓 AI 助手開始工作

> 大約 10 分鐘｜不用會寫程式｜先裝好 [VS Code](vscode.md)

## Claude Code 是什麼？

你平常用的 ChatGPT，比較像**傳訊息問朋友**：他回你一段文字，你自己複製、自己貼、自己改。

Claude Code 比較像**請朋友坐到你旁邊**：你說「幫我把這份網頁的標題改大一點」，他直接動手改你資料夾裡的檔案。

而且他每次動手前都會先問你：「我要改這裡，可以嗎？」**你說好，他才會改。**

---

## 1. 打開 AI 助手

在 VS Code 左邊那排圖示裡，找到一個**像星星的小圖示 ✻**，點下去，右邊會打開一個對話框。

> 📸【待截圖：左邊的 ✻ 圖示，和右邊打開的對話框】

找不到？把 VS Code 關掉再打開。還是沒有，回去看 [vscode.md](vscode.md) 第 3 步有沒有裝好。

## 2. 登入

這堂課請**自備 Claude 的付費帳號**（Pro 以上）。免費帳號不能用 Claude Code。

| 方案 | 每月（美金） | 適合 |
|---|---|---|
| **Pro** | 20（年繳每月 17） | **上課用這個就夠了** |
| Max | 100 | 每天大量使用的人 |

（價格以 <https://claude.com/pricing> 為準。可以上課前一個月再訂閱，課後不想續用再取消。）

已經有 ChatGPT 付費帳號（Plus 以上）的同學，也可以改用 Codex 上課，見 [codex.md](codex.md)。

**登入步驟：**

1. 先到 <https://claude.ai> 註冊並訂閱 Pro。
2. 回到 VS Code 的對話框，選 **Claude.ai**。
3. 瀏覽器會自己打開，登入你的 Claude 帳號，按「同意」，再回到 VS Code。

> 📸【待截圖：登入選項畫面，圈出 Claude.ai】

## 3. 確認一下

在對話框打：

```
/model
```

畫面上如果寫 **Sonnet**，就對了。
如果寫的是 **Opus**，再打一行：

```
/model sonnet
```

> 為什麼？Pro 方案每 5 小時有使用上限。Opus 比較耗用量，上課用 Sonnet 就夠了，一整天才不會用到一半就停。

---

## 4. 第一次對話：做一個小遊戲

1. 在桌面新增一個空的資料夾，取名 `ai-practice`。
2. VS Code：**檔案 → 開啟資料夾**，選剛剛那個資料夾。
3. 如果它問「要信任這個資料夾嗎？」，這是你自己剛建的，選 **Yes**。
4. 在右邊對話框貼上這段話，按 Enter：

   ```
   幫我做一個貪食蛇小遊戲，用鍵盤方向鍵控制。
   動手之前，先用三句話告訴我你打算怎麼做。
   ```

5. 它會先說它的計畫，然後問你可不可以建立檔案。**看一下它要做什麼，按 Yes。**
6. 左邊多了一個檔案 `index.html`。在上面按右鍵，選「在瀏覽器中開啟」或 **Open in Integrated Browser**，玩玩看！

> 📸【待截圖：Claude 問「可以建立檔案嗎」的畫面】

### 再改一次

跟它說：「蛇每吃一個東西，就跑快一點。」

這次它會用**紅色和綠色**標出要改的地方：

- 紅色：要刪掉的
- 綠色：要加上去的

就像 Word 的「追蹤修訂」。看完覺得可以，按 Yes。

> 📸【待截圖：紅綠標記畫面】

**重要：AI 沒有幫你玩過這個遊戲。** 能不能玩、好不好玩，要你自己試。檢查成果是你的工作，這也是今天最重要的一件事。

---

## 5. 只要記得三件事

| 狀況 | 怎麼辦 |
|---|---|
| 它做的方向不對，想叫它停 | 按鍵盤左上角的 **Esc** |
| 改壞了，想回到之前 | 把滑鼠移到之前那句話上，會出現一個「倒轉」按鈕，按下去選 **Rewind code to here** |
| 想重新開始一段對話 | 打 `/clear` |

另外，**它問你「可以嗎？」的時候，請真的看一下再按。** 剛開始慢一點沒關係，看它怎麼做，比結果更能學到東西。

> 如果它一直沒問你就直接改，看看對話框下方是不是寫著 **auto**。按 `Shift+Tab`，換到寫著 **manual** 的那一個，它就會每一步都先問你。

---

## 完成了嗎？

- [ ] 右邊打得開 AI 對話框
- [ ] 用自己的 Claude Pro 帳號登入了
- [ ] `/model` 顯示 Sonnet
- [ ] 做出貪食蛇，玩得動

## 卡住了？

| 遇到什麼 | 試試看 |
|---|---|
| 找不到 ✻ 圖示 | 關掉 VS Code 再打開 |
| 登入後說不能使用 | 免費帳號不能用 Claude Code，請確認已訂閱 Pro 以上 |
| 用到一半說「已達使用上限」 | Pro 每 5 小時有上限，等它重置；或打 `/model sonnet` 換成比較省的模型 |
| 瀏覽器沒有自己打開 | 把對話框裡出現的網址複製，貼到瀏覽器 |

最好用的方法：**把錯誤訊息整段複製，貼給 Claude**，跟它說：「我看不懂這個，請用白話告訴我怎麼辦。」

---

## 想看更多？

**講師寫的教學系列**（每篇都有截圖）：<https://sunnydatascience.com/learn/series/claude-code-2026>

- 課前可以先看：[裝好 Claude Code，一句話做出你的第一個小遊戲](https://sunnydatascience.com/learn/claude-code-first-session)
- 上課時放旁邊查：[Claude Code 指令與快捷鍵懶人包](https://sunnydatascience.com/learn/claude-code-commands-cheatsheet)

**官方說明（有中文版）**：

- [在 VS Code 裡使用 Claude Code](https://code.claude.com/docs/zh-TW/vs-code)
- [安裝說明](https://code.claude.com/docs/zh-TW/setup)

<details>
<summary>給好奇的人：課後繼續用、在終端機使用（點開）</summary>

### 課後想自己用

帳號是你自己的，上完課照樣能用。不想續用的話，記得到 claude.ai 的設定取消訂閱。

### 在終端機使用

終端機是一個打字下指令給電腦的視窗。VS Code 的對話框就夠用了；想在終端機用，要另外裝：

- Windows（PowerShell）：`irm https://claude.ai/install.ps1 | iex`
- Mac：`curl -fsSL https://claude.ai/install.sh | bash`

裝完**開一個新的終端機視窗**，打 `claude` 就能開始。完整步驟見講師的[第一篇教學](https://sunnydatascience.com/learn/claude-code-first-session)或[官方終端機新手指南](https://code.claude.com/docs/zh-TW/terminal-guide)。

### 常用指令

| 打這個 | 做什麼 |
|---|---|
| `/help` | 列出所有指令 |
| `/status` | 看目前用哪個帳號、哪個模型 |
| `/init` | 讓 Claude 讀完資料夾，寫一份「專案說明書」CLAUDE.md，之後每次都會先讀 |
| `/usage` | 看用了多少額度 |
| `@檔名` | 指定要它看哪個檔案 |

### 存版本

跟它說「幫我存一個版本，寫清楚這次改了什麼」，它會用 Git（一套記錄修改歷史的工具）幫你存。改壞了可以回到任何一版。為什麼這很重要，見 [why-coding-agent.md](../02-mindset/deck/_archive/why-coding-agent.md)。

</details>
