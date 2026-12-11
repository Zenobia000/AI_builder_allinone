# AI 影片剪輯 skill（ai-video-clip）

用 Claude Code 剪影片。把原始素材放進一個資料夾，跟 Claude Code 對話，就能拿到剪好的 `final.mp4`。適用任何內容，例如口說影片、蒙太奇、教學、旅遊、訪談，不需要預設模板或選單。

## 能做什麼

- **剪掉贅詞**（「嗯」、「呃」、說錯重來）和鏡次之間的空白
- **自動調色**每一段（溫暖電影感、中性提亮，或任何自訂的 ffmpeg 濾鏡）
- **每個剪點都有 30ms 的聲音淡入淡出**，不會聽到爆音
- **燒錄字幕**，風格可以自訂；中文字幕會依詞語和標點斷句、轉成繁體，每行字數依畫面寬度調整（直式約 10 字、橫式約 14 字）
- **雙語字幕**：Claude 依照意思合併句子並翻譯，程式負責配時間軸和上色
- **產生疊加動畫**，可用 [HyperFrames](https://github.com/heygen-com/hyperframes)、[Remotion](https://www.remotion.dev/)、[Manim](https://www.manim.community/) 或 PIL 製作，每個動畫由一個子代理平行製作
- **匯出剪輯時間軸**：輸出 DaVinci Resolve、Premiere 讀得懂的 XML，可以在剪輯軟體裡繼續修
- **剪輯做法（recipes）**：「整理型短片」「上下分鏡」兩類影片的流程和踩過的坑，AI 做這類影片前會先讀（`recipes/`）
- **自我檢查**：給你看之前，先在每個剪點檢查算繪出來的成品
- **記住工作進度**：存在 `project.md`，下週再開工時可以從上次停下的地方繼續

## 安裝

需要先有 Claude Code 和 ffmpeg（課前準備已經裝好），以及一個 ElevenLabs 帳號（轉錄用）。

在 Claude Code 貼上這段，`< >` 換成你下載教材的位置：

```
請把 <教材資料夾>\03-video-short\ai-video-clip 整個資料夾複製到 ~/.claude/skills/ai-video-clip，
然後照裡面的 install.md 幫我安裝。
```

裝到 API key 那一步，AI 會建好一個檔案並告訴你路徑，請你自己把 key 貼進去，不要貼在對話裡。

## 怎麼用

把影片放進一個資料夾，在那個資料夾開啟 Claude Code，然後說：

> 幫我把這些剪成一支 1 分鐘的自我介紹短片

AI 會先盤點素材、提出剪輯策略，等你同意才開始剪，成品放在影片旁邊的 `edit/` 資料夾。所有輸出都放在 `<影片資料夾>/edit/`，skill 資料夾本身不會被改動。

## 運作原理

AI 從來不看影片，它是用**讀**的：透過兩層資訊，就能精確到每個字的邊界下刀。

<p align="center">
  <img src="static/timeline-view.svg" alt="timeline_view 合成圖：連續畫格 + 說話者軌 + 波形 + 字詞標籤 + 可下刀的靜音空檔" width="100%">
</p>

**第 1 層：語音逐字稿（一定會讀）。** 每個來源檔呼叫一次 ElevenLabs Scribe，取得每個字的時間戳、說話者辨識，以及聲音事件（`(laughter)` 笑聲、`(applause)` 掌聲、`(sigh)` 嘆氣）。所有鏡次打包成一份約 12KB 的 `takes_packed.md`，這是 AI 主要閱讀的檔案。

```
## C0103  (duration: 43.0s, 8 phrases)
  [002.52-005.36] S0 Ninety percent of what a web agent does is completely wasted.
  [006.08-006.74] S0 We fixed this.
```

**第 2 層：畫面合成圖（需要時才看）。** `timeline_view` 能把任何一段時間產生成一張連續畫格 + 波形 + 字詞標籤的 PNG。只在要做決定的地方使用，例如不確定的停頓、比較重錄的鏡次、確認剪點是否合理。

> 直接看影片的做法：30,000 格 × 1,500 tokens = **4,500 萬個 token 的雜訊**。
> 本 skill：**12KB 的文字 + 幾張 PNG**。

就像讓 AI 讀網頁的結構，而不是看網頁截圖，只是這次換成影片。

## 處理流程

```
轉錄 ──> 打包 ──> AI 推理 ──> EDL ──> 算繪 ──> 自我檢查
                                                  │
                                                  └─ 有問題？修正 + 重新算繪（最多 3 次）
```

EDL（Edit Decision List，剪輯決策清單）記錄要從哪些素材剪哪些片段、怎麼接。自我檢查會在*算繪出來的成品*的每個剪點跑 `timeline_view`，抓出畫面跳動、爆音、被蓋住的字幕。檢查通過之後，你才會看到預覽。

## 設計原則

1. **文字 + 需要時才看的畫面。** 不把影片逐格丟給 AI。逐字稿就是操作介面。
2. **聲音為主，畫面為輔。** 剪點來自說話的邊界和靜音空檔。
3. **詢問 → 確認 → 執行 → 自我檢查 → 記錄。** 策略沒被核准之前，絕不動手剪。
4. **不預設內容類型。** 先看，再問，最後才剪。
5. **12 條硬規則，其他都是藝術自由。** 製作正確性沒有商量餘地，品味則沒有標準答案。

完整的製作規則和剪輯技巧，請看 [`SKILL.md`](./SKILL.md)。

---

本 skill 改編自開源專案 [video-use](https://github.com/browser-use/video-use)（MIT License），原作者版權見 [`LICENSE`](./LICENSE)。
