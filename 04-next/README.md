# 下一步：課程結束，才是你跟 AI 一起工作的開始

> 對應課程：F 收尾 + 課後｜需要時間：第一週約 60 分鐘，之後自己安排｜難度：★☆☆

## 你會學到

- 接下來可以免費學什麼，從哪一門開始。
- 上完課，要不要續訂帳號、有哪些方法可以繼續用 AI 工作。
- 寫一頁屬於自己的「我的 AI 協作守則」，把今天學到的做法變成習慣。

## 開始前要有

- 今天做出來的兩份 `SKILL.md`（網站一份、影片一份）。換工具時，它們是你最值錢的東西。
- 一個可以存檔的地方：電腦資料夾、雲端硬碟或 GitHub 都可以。
- 15 分鐘安靜的時間，用來寫協作守則。

## 步驟

### 步驟 1：挑一門免費課程

一次挑一門就好，學完再挑下一門。

| 想學什麼 | 推薦 | 適合誰 | 連結 |
|---|---|---|---|
| 怎樣才算「會用 AI」 | Anthropic Academy：AI Fluency（AI 素養）系列 | 每個人，特別是文科、商科 | https://academy.claude.com/courses/ai-fluency-framework-foundations |
| 學生版的 AI 素養 | AI Fluency for Students（Coursera） | 想把 AI 用在課業上的人 | https://www.coursera.org/learn/ai-fluency-for-students |
| 把工作寫成 Skill | Introduction to Agent Skills（Coursera） | 想多寫幾份 SKILL.md 的人 | https://www.coursera.org/learn/introduction-to-agent-skills |
| 生成式 AI 的原理 | 李宏毅〈生成式 AI〉課程（台大，中文） | 想知道 AI 背後怎麼運作的人，初學者也聽得懂 | https://speech.ee.ntu.edu.tw/~hylee/GenAI-ML/2025-fall.php |
| Claude Code 和 Skill 的官方說明 | Claude Code 官方文件 | 遇到問題想查原始說明的人 | https://code.claude.com/docs/en/skills |

> 這些課程在我們查核時（2026-12-07）是免費的。Coursera 上的課，收費方式以報名頁面為準。

想找人一起學，可以看台灣的 Claude 社群：https://claude.tw/

**可複製的提示詞：請 AI 幫你排學習計畫**

```
我是<科系>的大學生，剛上完一天的 AI 工作坊，學會用 Claude Code 做網站和剪短片。
我想在接下來 4 週，每週花 2 小時繼續學。
請從這幾門課裡幫我排順序，並說明理由：
- Anthropic Academy AI Fluency
- Introduction to Agent Skills
- 李宏毅 生成式 AI 課程
每週給我一個「學完要能做出來」的小目標。
```

### 步驟 2：上完課，要不要續訂

上課用的是你自己的帳號（Claude Pro 或 ChatGPT Plus），課後照樣能用。如果接下來用不到，記得取消訂閱；想省錢，也可以換成下面的選項。

下面是你可以選的路。**方案和價格變得很快，決定前一定要點開官方頁面確認。**

| 選項 | 費用（2026-12-07 查核） | 能做什麼 | 限制 | 官方頁面 |
|---|---|---|---|---|
| claude.ai 免費方案 | 免費 | 在網頁上跟 Claude 對話，可以上傳你寫好的 Skill | 不含 Claude Code，不能像課堂上那樣直接改你電腦裡的檔案 | https://claude.com/pricing |
| Claude 付費方案 | Pro 約 US$20／月起 | 包含 Claude Code，可以用 VS Code 照課堂的方式繼續做 | 要付月費。Education 方案只賣給學校，不賣給個人 | https://claude.com/pricing |
| Google Antigravity | 個人方案 $0，額度每週更新 | 有圖形介面的寫程式工具，支援 Agent Skills，可以帶著你的 SKILL.md 過去用 | 官方沒有公開實際額度有多少 | https://antigravity.google/docs/plans |

怎麼選：

- **只是想繼續用 Skill 做事**：先從 claude.ai 免費方案開始，把 `SKILL.md` 上傳上去。
- **想照課堂方式繼續做網站、剪片**：選付費方案，或試試 Antigravity 的免費額度。
- 不管選哪個，你的 `SKILL.md` 都帶得走。Skill 是跨平台的開放標準，2026-10 已捐給 Linux Foundation 旗下的組織管理。

注意：Gemini CLI 的消費者免費方案在 2026-06-18 已經停止，網路上的舊教學不要照著做。

### 步驟 3：寫一頁「我的 AI 協作守則」

這份守則是寫給你自己看的。它把今天的四個動作，變成你每次用 AI 前會問自己的幾個問題。這個做法參考 AI Fluency for Students 課程裡的「個人 AI 協作政策」。

複製下面的範本，存成 `my-ai-rules.md`，每一格用你自己的話填。

```markdown
# 我的 AI 協作守則

> 寫於：____ 年 __ 月 __ 日｜每學期回來檢查一次

## 1. 先想再問（拆解）
- 動手前，我會先寫下：這件事給誰看？要做到什麼？我手上有什麼？
- 我自己的想法要先有一個版本，再拿去問 AI：____

## 2. 我交給 AI 什麼、交到哪裡為止（交辦）
| 我放心交給 AI | 我會自己做 | 我絕對不交給 AI |
|---|---|---|
| 例：排版、初稿、寫 ffmpeg 指令 | 例：決定重點、選素材 | 例：密碼、學校帳號、別人的個資 |
|  |  |  |

## 3. 我怎麼驗收（迭代）
- 成品看起來很漂亮時，我還是會檢查：____（例：數字對不對、出處點得開嗎、我說得出它在做什麼嗎）
- 退件時用：哪裡 → 看到什麼 → 應該要
- 同一個問題連續 3 輪改不好，我就重新開始，換個方式說

## 4. 我怎麼揭露（負責）
- 交作業前，我會先查這門課的 AI 使用規定
- 用了 AI 的地方，我會照 ai-use-disclosure.md 的範本寫清楚
- 交出去的東西，我都要能自己解釋

## 5. 我要沉澱的工作
- 我做過兩次以上的事：____ → 寫成 SKILL.md
```

**可複製的提示詞：請 AI 幫你檢查守則**

```
這是我寫的 AI 協作守則（貼在下面）。
請不要幫我改寫，只要：
1. 指出哪一條寫得太模糊，做不到也看不出來有沒有做到
2. 針對每一條問我一個問題，幫我想得更具體
---
<貼上你的守則>
```

## 完成標準

- [ ] 選好一門課，並且在行事曆排好第一次上課的時間。
- [ ] 決定好課後要續訂、取消，還是換成其他方案，也點開過那個方案的官方頁面。
- [ ] 兩份 `SKILL.md` 已經備份到課堂資料夾以外的地方。
- [ ] `my-ai-rules.md` 每一格都填了，而且是你自己的話。

## 卡住了怎麼辦

| 狀況 | 怎麼辦 |
|---|---|
| 課後 Claude Code 突然不能用 | 先檢查訂閱是否到期或被取消；要繼續用就續訂，或照步驟 2 換一個方案 |
| 方案頁面寫的價格或內容跟這裡不一樣 | 以官方頁面為準，這裡的資訊是 2026-12-07 查的 |
| 不知道 Skill 要上傳到 claude.ai 的哪裡 | 先看 claude.ai 的官方說明。課程聯絡方式：【待講師確認】 |
| 守則寫不出來 | 先只寫第 2 格「我交給 AI 什麼」，下次用 AI 時再補其他格 |

## 課後延伸

- 用你的 Skill 做求職作品集：[回到 Atlas 網站實作專案](https://github.com/Zenobia000/webDesign_awesome_template)，依課堂流程換成自己的題目。
- 自己找授權乾淨的影片做第二支 Short：[`../03-video-short/homework-own-video.md`](../03-video-short/homework-own-video.md)
- 學校作業怎麼揭露 AI 使用：[`ai-use-disclosure.md`](ai-use-disclosure.md)
- 一個學期後，回來重看你的協作守則，刪掉做不到的，加上新學到的。
