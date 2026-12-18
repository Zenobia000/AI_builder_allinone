# 我已經會用 ChatGPT 了，為什麼還要學這個？

> 閱讀時間 3 分鐘｜不用會寫程式

## 先說結論

**ChatGPT 給你一段答案；Claude Code 直接幫你改檔案，而且每改一次都留下紀錄。**

名字裡雖然有 code（程式），但你不用會寫程式。今天做網站、剪影片，你只要會說話、會判斷好不好。

---

## 用一個例子來比

假設你要做一份社團招生的網頁。

**用 ChatGPT：**

1. 你問它，它給你一大段文字。
2. 你複製，貼到一個檔案裡。
3. 想改標題顏色？再問一次，它又給你一大段。你得自己找出哪裡不一樣，再複製貼上。
4. 改了五次，你發現第三版最好看，可是第三版在哪？只能往上捲對話紀錄慢慢找。

**用 Claude Code：**

1. 你打開放網頁的資料夾，跟它說要做什麼。
2. 它直接把檔案做出來，放在你的資料夾裡。
3. 想改標題顏色，它只改那一行，用紅色、綠色標給你看，就像 Word 的「追蹤修訂」。
4. 想回到第三版？每一版都存著，就像 Google 文件的「版本記錄」，點一下就回去。

---

## 所以它好在哪？

| | 一般聊天 AI | Claude Code |
|---|---|---|
| 成果放在哪 | 對話框裡，要自己複製貼上 | **直接存在你的資料夾** |
| 改了什麼 | 每次給一整段，自己找不同 | **紅綠標出改了哪裡** |
| 改壞了 | 往上捲找舊版 | **每一版都存著，隨時回去** |
| 下次再做 | 從頭再解釋一次 | **把做法存成一份說明書，下次它自己讀** |

最後一點最重要。今天下午你會學到：每做完一件事，就請 AI 把做法整理成一份文件。這份文件是你的 lesson，是你學習的足跡。下次做類似的事，AI 讀了它，就知道你的做法。

<details>
<summary>那 Claude 的 Cowork 呢？（點開）</summary>

Cowork 也是 Anthropic 出的。它適合「交辦一件事」：你給它一個目標（例如整理一整個資料夾的文件、寫一份週報），它做完交回成品。它也能讀寫你指定的資料夾。

差別在於，Cowork 的重點是**交出成品**；Claude Code 的重點是**陪你一版一版地改**，每一版都留下紀錄，可以比較、可以回去。這堂課要練的正是「一版一版地改，每次都自己檢查」，所以用 Claude Code。

（出處：[Cowork 官方說明](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork)、[Claude Code 官方說明：版本紀錄](https://code.claude.com/docs/en/checkpointing)；講師也寫過一篇比較：[Claude Code、Desktop、Cowork 差在哪？](https://sunnydatascience.com/learn/claude-code-vs-desktop-vs-cowork)）

</details>

---

## Claude Code、Codex……到底要學哪一個？

你可能聽過很多名字：Claude Code、Codex、GitHub Copilot、Antigravity……

**它們其實差不多**，就像 iPhone 和 Android：牌子不同，打電話、傳訊息、拍照都會。這些 AI 助手也都會讀檔案、改檔案、存紀錄、看說明書。

真正不一樣的只有三件事：

1. **背後是哪一家的 AI**（Anthropic、OpenAI、Google……）
2. **價錢**
3. **介面長怎樣**

### 這堂課用 Claude Code，因為

- **Pro 一個月約 20 美金，就是全套。** 檔案、AI 對話、紅綠標記和版本記錄都在同一個畫面。已經有 ChatGPT 付費帳號的同學，用 Codex 上課也可以。
- **一個畫面全看到。** 左邊是檔案、中間是內容、右邊是 AI，改了哪裡也一眼看得出來。
- **「把做法存成說明書」（Skill）這個方法，就是 Claude Code 這家公司發明的。** 現在各家都在用。
- **我每天都在用它工作。** 課後想繼續學，可以看我寫的[教學系列](https://sunnydatascience.com/learn/series/claude-code-2026)。

### 但你學的不是 Claude Code

你學的是：**先想清楚 → 跟 AI 說清楚 → 自己檢查 → 把做法存下來。**

這四件事，換成哪一個工具都一樣。工具明年可能就換了，這四件事不會。

已經有 ChatGPT 付費帳號？用 Codex 上課也可以：[codex.md](../../../00-setup/codex.md)。

---

## 出處

- 各家工具的核心功能已經很接近：The New Stack，[Claude Code vs. Cursor vs. Codex vs. Antigravity — six months in](https://thenewstack.io/claude-code-vs-cursor-vs-codex-vs-antigravity-2026/)（2026-06-01）
- Skill 是 Anthropic 發起的開放格式，2026-10 捐給 Linux Foundation：[Anthropic 公告](https://claude.com/changelog/agent-skills-agentic-ai-foundation)；支援的工具清單：<https://agentskills.io/clients>
- Claude Code 怎麼存版本：[官方快速開始](https://code.claude.com/docs/en/quickstart)
- 價格：[Claude](https://claude.com/pricing)、[ChatGPT／Codex](https://learn.chatgpt.com/docs/pricing)
