# 02 做一頁網站：用 Atlas 從需求走到上線

**目標：** 約 100 分鐘，替虛構咖啡店「巷口烘豆所」做出手機與桌機都能操作的一頁網站。訪客按「看本週豆單」會跳到本頁的豆單區。最後把這次的做法存成你自己的 `website` skill。

**順序：** 先談內容，再談長相，最後才動手做。內容（需求 → 訪談 → Brief）和視覺（風格 → 設計提示詞 → 畫面）分開處理，AI 才不會一開始就替你決定配色。

## 會用到的兩個網頁

| 網頁 | 在哪裡 | 做什麼 |
|---|---|---|
| 學生講義 | 這個資料夾的 [`guide/index.html`](guide/index.html)，雙擊打開 | 步驟、可複製的範例、驗收 |
| Atlas | **https://zenobia000.github.io/webDesign_awesome_template/atlas/** | 需求、風格研究、設計生成、專案成果。講義裡的按鈕會直接帶你過去 |

## 跟 01 的四個動作怎麼對上

| [四個動作](../01-mindset/four-moves.md) | 在這一章做什麼 | 講義步驟 |
|---|---|---|
| ① 拆解 | 說清楚給誰看、要他按哪顆按鈕，讓 AI 訪談你，整理成 Brief | 01–03 |
| ② 對話 | 收參考、選情緒板，寫設計提示詞，在 Claude Design 看畫面 | 04–06 |
| ③ 修改 | Claude Code 照定稿建站，和隔壁同學互測，一次退一件事 | 07 |
| ④ 存下來 | 把這次的做法存成 `website` skill，回家做作品集時直接用 | 07 最後 |

## 從這裡開始

1. 雙擊打開 [`guide/index.html`](guide/index.html)，保留在一個分頁。
2. 照講義在 Atlas 做 01–06。從 Claude Design 匯出定稿 ZIP 後，回 Atlas「專案成果」查看。
3. 開一個自己的工作資料夾（例如 `coffee-workshop`），把定稿解壓到 `design/`，再放進 `starter/` 的 `CLAUDE.md`、文案和照片。用 Claude Code 建站，上線用的檔案放在 `site/`。互測、上線，最後存成 skill。

## 資料夾地圖

| 位置 | 是什麼 |
|---|---|
| [`guide/index.html`](guide/index.html) | 學生講義，**上課看這個** |
| [`starter/CLAUDE.md`](starter/CLAUDE.md) | 交給 Claude Code 的建站規則，放到工作資料夾最上層 |
| [`starter/brief.md`](starter/brief.md) | Brief 貼回 Atlas 後的核對清單 |
| [`starter/content.md`](starter/content.md) | 自己換題目時用的文案表 |
| [`starter/examples/`](starter/examples/) | 咖啡店文案與完成範例網站 |
| [`starter/assets/`](starter/assets/README.md) | 咖啡店照片與授權來源 |
| [`example-skill/website/`](example-skill/website/SKILL.md) | 做完後整理出來的 skill 範例，對照用 |
| [`homework-portfolio.md`](homework-portfolio.md) | 回家作業：用你的 skill 做求職作品集 |
| [`pro-skill/web-design-pro/`](pro-skill/web-design-pro/SKILL.md) | 講師示範用的專業版 skill（五層流程） |
| `_archive/` | 舊版流程，只留著參考 |

## 換成你自己的題目

Atlas「需求」有三種網站：**行銷落地頁、個人作品集、企業產品官網**。咖啡店是行銷落地頁。想做自己的題目，在第 01 步換一種類型，文案改填 [`starter/content.md`](starter/content.md)，照片照 [`starter/assets/README.md`](starter/assets/README.md) 的三條規則放。

## 做完之後

- 下一章：[03-video-short](../03-video-short/)，把 20 分鐘訪談剪成 1～2 分鐘的中文字幕短片。
- 你的 skill 還能怎麼長大：[04-skills](../04-skills/)。
- 回家作業：[用你的 skill 做求職作品集](homework-portfolio.md)。

## 素材來源

講義與咖啡店素材取自 [webDesign_awesome_template](https://github.com/Zenobia000/webDesign_awesome_template) 的 `02-website/`；Atlas 與 57 張風格範本在同一個 repo，另外部署。照片授權見 [`starter/assets/README.md`](starter/assets/README.md)。
