# 第一步：裝好 VS Code

> 大約 10 分鐘｜不用會寫程式｜按錯也不會弄壞電腦

## VS Code 是什麼？

把它想成一張**工作桌**。

- 左邊是你的檔案櫃，一個資料夾裡的檔案都會列在這裡。
- 中間是攤開來看的文件。
- 右邊坐著一位 AI 助手，你跟它講話，它幫你動手改檔案。

這堂課我們整天都會坐在這張桌子前面。它是微軟出的，**免費**。

---

## 1. 下載安裝

### 用 Windows 的同學

1. 打開這個網址：<https://code.visualstudio.com/download>
2. 按左邊那個大大的 **Windows** 按鈕，等它下載完。
3. 打開剛剛下載的檔案（檔名開頭是 `VSCodeUserSetup`）。
4. 一路按「下一步」。中間有一頁會看到好幾個打勾的框框：

   **把每個框框都勾起來**，然後按「下一步」。

   > 📸【待截圖：勾選框那一頁，全部勾起來的樣子】

5. 如果有一頁在問「GitHub Copilot CLI」，選最下面的 **Don't add**，這堂課用不到。
6. 按「安裝」，等它跑完，按「完成」。

### 用 Mac 的同學

1. 打開這個網址：<https://code.visualstudio.com/download>
2. 按中間那個 **Mac** 按鈕，等它下載完。
3. 打開下載的檔案，會跳出一個小視窗。
4. 把裡面的藍色圖示**拖到「應用程式」資料夾**。
5. 打開「應用程式」，找到 Visual Studio Code，點兩下打開。如果電腦問「確定要打開嗎？」，按「打開」。

### 成功的樣子

打開 VS Code，看到一個深色視窗，左邊有一排小圖示，這樣就成功了。

> 📸【待截圖：剛打開的 VS Code 畫面】

---

## 2. 換成中文

VS Code 打開後，右下角可能會跳出一個小框框，問你要不要換成中文。**按下去**，它會自己重新開啟，就變中文了。

沒有跳出來也沒關係：

1. 按左邊那排圖示裡**四個小方塊**的那個（它是 VS Code 的「App 商店」）。
2. 在上面的搜尋框打 `chinese traditional`。
3. 找到 **Chinese (Traditional) Language Pack**，按 **Install**（安裝）。
4. 右下角會叫你重新啟動，按下去就好。

---

## 3. 裝上 AI 助手

一樣在「App 商店」（四個小方塊）：

1. 搜尋 `Claude Code`。
2. 找到 **Claude Code for VS Code**，看清楚下面寫的是 **Anthropic**，旁邊有藍色勾勾。
3. 按「安裝」。

怎麼登入、怎麼跟它講話，下一份文件教：[claude-code.md](claude-code.md)。

> 💡 為什麼要看藍色勾勾？跟手機下載 App 一樣，有些是別人仿冒的。藍色勾勾代表是官方出的。

---

## 4. 打開自動存檔

這樣你就不用一直記得按「儲存」。

點上方選單的 **檔案**，找到 **自動儲存**，點一下讓它前面出現勾勾。

---

## 5. 記住一個習慣：打開「資料夾」，不是打開「檔案」

上課時，請一律用：**檔案 → 開啟資料夾**。

為什麼？AI 助手只看得到你打開的那個資料夾。你只打開一個檔案，它就像被蒙住眼睛，不知道旁邊還有什麼。

---

## 完成了嗎？

- [ ] VS Code 打得開
- [ ] 介面是中文
- [ ] 裝好 Claude Code（Anthropic 出的那個）
- [ ] 自動儲存打勾了

都打勾了就可以進下一步：[claude-code.md](claude-code.md)。

## 卡住了？

| 遇到什麼 | 試試看 |
|---|---|
| 裝好了找不到 VS Code | Windows：按開始鍵，打 `code`；Mac：到「應用程式」找 |
| 「App 商店」裝完東西沒出現 | 把 VS Code 關掉再打開 |
| 畫面跟這裡寫的不一樣 | VS Code 每週更新，長得有點不同是正常的。找差不多的按鈕就好，真的找不到就截圖問老師 |

---

## 想看更多圖？

這幾篇教學每一步都有截圖：

- [VSCode 安裝指南](https://pcion123.github.io/2026/03/14/vscode-install/)（Pcion's Blog，2026 年，Windows，最推薦）
- [切換成繁體中文版 Visual Studio Code](https://learningsky.io/traditional-chinese-language-pack-for-visual-studio-code/)（learningsky.io，畫面比較舊，但步驟一樣）
- 微軟官方說明（英文）：[Windows](https://code.visualstudio.com/docs/setup/windows)、[Mac](https://code.visualstudio.com/docs/setup/mac)

想讓 VS Code 更順手？[README](README.md) 裡有一段提示詞，讓 Claude 幫你裝推薦的擴充套件、調好設定。
