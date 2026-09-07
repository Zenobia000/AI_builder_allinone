# 前端設計 Skill 資源包（Day2 U10 / U11 使用）

> 給學員：東西做出來了但很醜的時候，翻這一頁。
> 給講師：課前逐項驗證一次，把驗證日期寫在下面，過期的直接劃掉。
>
> **最後驗證日期：______**（開課前務必更新）

---

## 先講三件事

**1. 醜不是 AI 的錯，是你沒給美感的規格。**
你沒說要什麼風格，它就給你預設值。預設值就是那種「一看就知道是 AI 做的」的樣子。

**2. 不要自己一個一個調 CSS。**
那不是今天的重點，而且你會調不完。

**3. 課堂時間紀律：15:05 一到就去部署，不管好不好看。**
美化是加分，不是必要。有東西上線 > 好看但沒發表。

---

## 解法一：給參考（最快，所有人都做得到）

不用裝任何東西，只要把「風格」寫進提示詞。

### 提示詞骨架

```
這個頁面請重做視覺設計。

風格：<簡潔專業 / 溫暖手感 / 科技感 / 學術嚴謹>
主色：<顏色或色碼>
字體：<系統字即可 / 想要的感覺>
必須：手機要能正常顯示

不要改任何功能邏輯，只改樣式。
```

**最後一句是重點。** 不講，它會順手把你的功能改壞。

### 三個加分技巧

| 技巧 | 怎麼做 |
|------|--------|
| 貼截圖 | 找一個你覺得好看的網站，截圖丟給它：「做成這種感覺」 |
| 給限制 | 「只用兩種顏色」「不要圓角」「留白多一點」—— 限制愈明確，結果愈穩定 |
| 一次改一處 | 「先只改配色」→ 看 → 「再改字級」。一次全改，壞了不知道是哪裡 |

---

## 解法二：導入前端設計 Skill（想要一致性）

跟 Day2 上午裝 `mattpocock/skills` 一樣的機制，把設計方法論裝進專案。

### 推薦清單

| Skill | 它解決什麼 | 安裝 | 適合 |
|-------|-----------|------|------|
| **Anthropic 官方 `frontend-design`** | 逼 agent 先決定一個明確的美學方向再寫 code，並禁用 Inter / Roboto / Arial 這類一看就是 AI 產物的字體 | 來自 `anthropics/skills` 倉庫 | **第一個裝的就裝這個**，檔案極小、通用 |
| **`superdesigndev/superdesign-skill`** | 專門處理「AI-slop UI」問題，把生成結果拉到可上線的品質 | `npx skills add superdesigndev/superdesign-skill` | 想一次到位、不想自己調 |
| **shadcn 相關 skill** | 教 agent 正確使用 shadcn/ui 元件、主題、表單、表格 | 見下方元件庫一節 | 挑戰軌、有前端底子 |

### 導入方式

跟上午裝 `mattpocock/skills` 完全一樣：

```bash
npx skills@latest add <倉庫名稱>
```

裝完之後，**你不用主動叫它**。這類 skill 多半是模型自己判斷該不該用的（跟 Day1 教的 `description` 觸發機制是同一件事）——你只要說「幫我把這頁做好看一點」，它就會照那套方法走。

> ⚠️ **課堂提醒：** 裝 skill 要花時間下載。**14:00 之後才想美化的人，直接用解法一，不要裝。**

---

## 解法三：用元件庫（挑戰軌）

不自己刻樣式，直接用現成做好的漂亮元件。

| 資源 | 是什麼 | 適合 |
|------|--------|------|
| **shadcn/ui** | 目前最主流的 React 元件庫，複製貼上就能用，可自訂主題 | 用 React / Next.js 的專案 |
| **Tailwind CSS** | 用 class 寫樣式，AI 對它非常熟 | 大部分 AI 產出的專案預設就用這個 |
| **元件庫官方主題產生器** | 挑好配色直接產出主題設定，貼進專案 | 想快速換一整套視覺 |

**課堂用法：** 跟 AI 說「這個專案用 shadcn/ui 重做介面，主題用 <顏色>」，讓它自己處理安裝與改寫。

> ⚠️ 元件庫會動到專案結構，**原型階段不要做這件事**。要做也是 U11 功能都穩定之後。

---

## 講師課前驗證清單

每學期開課前跑一次，把不能用的劃掉：

- [ ] `anthropics/skills` 的 `frontend-design` 現在的取得方式與名稱
- [ ] `npx skills add superdesigndev/superdesign-skill` 實測（下載時間、有沒有被學校網路擋）
- [ ] shadcn 相關 skill 是否需要額外設定
- [ ] **在 Cursor 與 Antigravity 上各測一次**，導入方式若不同要寫兩版步驟
- [ ] 每個 skill 實際跑一次「把這頁做好看」，截圖前後對照 → 直接當 U11 的 Demo 素材
- [ ] 確認免費、不需信用卡（跟課程「零花費」原則一致）

---

## 給學員的一句話

> 好看不是靠一個 skill 變出來的，是靠**你說得出你要什麼**。
> 「做好看一點」不是規格。「簡潔、兩個顏色、留白多、手機優先」才是。
>
> 這跟上午 `/grill-me` 教你的是同一件事——**講清楚，才拿得到你要的東西。**

---

## 資料來源

課前查證時可回頭看這幾個，都是持續在更新的清單站：

- [superdesigndev/superdesign-skill (GitHub)](https://github.com/superdesigndev/superdesign-skill)
- [UI/UX Design Agent Skills for Claude Code, Cursor & Antigravity](https://agentpedia.codes/agent-skills/ui-design)
- [Best Frontend Design Skills for Claude Code (2026)](https://claudeskills.info/best/frontend-design-skills/)
- [The Best-Regarded Frontend-Design "Skills" for AI Coding Agents](https://ruoqijin.com/blog/frontend-design-skills-ai-agents)
- [Top 8 Claude Skills for UI/UX Engineers (Snyk)](https://snyk.io/articles/top-claude-skills-ui-ux-engineers/)
- [Top Frontend & UI Design Skills](https://top-agent-skills.com/top-skills-for-frontend-design)
