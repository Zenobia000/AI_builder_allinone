# 03 圖文數據庫：讓「道」有數據撐腰

> 查核日期：2026-12-08
> 機器可讀版：`deck_v2/plan/data.json`（51 筆，id 與本檔一致）
> 本檔只蒐集與核實數據，不決定投影片順序。
> 來源：先沿用 research/01、02 已查核的數據，再用網路搜尋補強，並盡量打開原文核對。

## 可信度標記

| 標記 | 意思 | 上投影片規則 |
|---|---|---|
| **已核實** | 打開過原始頁面、論文或 PDF，數字與原文一致。也包含 research/01、02 已標「已開」的項目 | 可直接上，頁腳附出處 |
| **僅二手** | 原頁打不開（403）或只看到搜尋摘要，但多家轉述一致 | 可上，但出處要標「轉述」，上台前自己點開一次 |
| **未核實，不上投影片** | 查不到原文，或數字互相矛盾 | 不上投影片 |

---

## 一、最有力的 8 筆（建議優先做成圖）

| # | id | 一句話 | 為什麼有力 | 建議圖表 | 道術法器 |
|---|---|---|---|---|---|
| 1 | **E4** | 同一份 Stanford 研究：AI 拿來**取代**的職業，年輕人就業下滑；拿來**互補**的職業，持平或成長 | 把恐懼轉成選擇，直接回答「人在 AI 時代如何自處」 | 左右對比 | 道 |
| 2 | **E3** | 22–25 歲、在 AI 高曝險職業的年輕人，就業量比預期低 **19%** | 頂尖期刊級作者，用薪資資料而不是問卷，是副標「企業不需要新鮮人」最硬的證據 | 單一大數字 | 道（開場） |
| 3 | **E5** | 連 Anthropic 自己，技術職新進人員中資淺者占比從 **27% 掉到 9%**；招募主管要的是「自主性與判斷力」(E6) | 造工具的公司自己先少招新人，反差感很強 | 對比長條＋金句 | 道 |
| 4 | **S1** | 個人績效呈冪律分布：**前 1% 的人貢獻 10% 的產出**，前 5% 貢獻 26% | 主標「1%」唯一有學術出處的數字 | 常態曲線 vs 長尾曲線 | 道 |
| 5 | **P5** | P&G 776 人實驗：**一個人＋AI，追平沒有 AI 的團隊** | 「放大自己」最穩的實證，可取代查無實據的「20 倍」 | 四根長條 | 道／術 |
| 6 | **L1** | 高中生用一般版 GPT-4：練習 **+48%**，拿掉 AI 的考試 **−17%**；家教版練習 **+127%** 且考試沒變差 | 同樣用 AI，用法決定你變強還是變弱 | 分組長條 | 術 |
| 7 | **P1** | BCG 顧問：AI 邊界內品質 **+40%**；邊界外答對率反而 **−19 個百分點** | 「參差不齊的邊界」：判斷力是人的價值 | 綠紅對比長條 | 術 |
| 8 | **T1＋T6** | 台灣 AI 職缺 **62% 不限科系**（104），但只有 **11%** 覺得學校教的 AI 夠用（1111） | 台灣本地數據，回答「不同領域如何自居」，也點出學用落差 | 堆疊長條雙圖 | 道（領域） |

備選：L2（Anthropic RCT 50 vs 67）、P8（commit 速度 5 倍）、T2（台灣仍有 78 萬職缺歡迎新鮮人，可當平衡用的反證）、X1（IMF：先進經濟體 60% 曝險，一半是互補）。

---

## 二、需要講者決定的三件事（查證後發現的落差）

1. **「放大 20 倍」查無實據。** 找不到任何獨立、受控研究支撐 20 倍。目前最接近的一手數字如下：
   - Anthropic 工程師 commit 速度是半年前的 5 倍（P8）
   - 單項任務耗時減少 80%，約等於快 5 倍，但這是 Claude 自己估的，作者也說可能高估（P6）
   - 自評生產力 +50%（P7）
   - 受控實驗多落在 +14% 到 +40%（P1–P4）
   - 網傳 Nubank「20x」指的是**成本**降幅，不是產出

   **建議：**「×20」當口號或願景（「匠人＋AI＋專案」的理想），不要寫成數據。要配數據就用 P5「一個人做出一個團隊的事」。
2. **「企業已經不需要新鮮人」說得太滿。** 數據支持的是「入門招募明顯變少」（美國：E1、E3、E5），不是「不需要」。
   - 台灣 2026 年仍有約 78 萬個正職工作歡迎新鮮人（T2）
   - 104、1111 都沒有「企業因 AI 減少招募新鮮人」的比例數據

   **建議：**副標保留問句語氣，並在投影片註明「美國數據」。或改寫成「當企業不再需要只會基本功的新鮮人」。
3. **「1%」有出處，但不是 AI 研究。** S1 是 2012 年的冪律研究，說明「頂尖的少數一直存在」，不能說成「AI 造成 1%」。另外，P2、P3 顯示 AI 在實驗中反而**拉近**新手與高手的差距。

   **建議講法：**「AI 把基本功拉平了，所以決定你在不在前 1% 的，是 AI 拉不平的東西：判斷、品味、領域、責任。」這句同時用到 S1＋P2＋E6，數據反而更有力。

---

## 三、全部數據（依主題）

### A. 入門職缺變少（國際）

| id | 數字 | 年份 | 來源 | 原文關鍵句 | 可信度 | 圖表 |
|---|---|---|---|---|---|---|
| E1 | 科技大廠新鮮人招募 **−65%**，早期新創 **−76%**（vs 2019） | 2026 | SignalFire State of Talent 2026（2026-06-22）[連結](https://www.signalfire.com/blog/signalfire-state-of-talent-report-2026) | "down roughly 65% at the Tech Majors ... down ~76% at early stage startups compared to 2019" | 已核實 | 長條（2019=100 → 35／24） |
| E2 | 2024 大型科技公司新進人員中新鮮人僅 **7%**；年減 25%；比 2019 少一半以上 | 2025 | SignalFire 2025 [連結](https://www.signalfire.com/blog/signalfire-state-of-talent-report-2025) | "New grads made up just 7% of hires at Big Tech" | 僅二手 | 單一大數字 |
| E3 | 22–25 歲 AI 高曝險職業就業量 **−19%**（前版 −16%） | 2026-08 修訂 | Stanford Brynjolfsson, Chandar & Chen〈Canaries in the Coal Mine?〉[連結](https://digitaleconomy.stanford.edu/publication/canaries-in-the-coal-mine/) | "employment of young workers (ages 22–25) in AI-exposed occupations now stands 19% below" | 已核實 | 單一大數字／分岔折線 |
| E4 | 取代型職業年輕人就業下滑；互補型持平或成長 | 2026 | 同上 | "where usage primarily complements workers, employment is flat or rising." | 已核實 | 左右對比 |
| E5 | Anthropic 技術職新進人員資淺者 **27% → 9%**；在職 21% → 14% | 2026-10 | Anthropic〈Employment at Anthropic〉[連結](https://www.anthropic.com/research/employment-at-anthropic) | "The proportion of junior technical hires fell even faster, from 27% to 9%." | 已核實 | 對比長條 |
| E6 | 招募主管看重自主性與判斷力 | 2026-10 | 同上 | "Hiring managers increasingly focus on applicants' autonomy and judgment, rather than execution and narrow expertise." | 已核實 | 金句卡 |
| E7 | 美國 22–27 歲應屆畢業生失業率 **5.6%**（2026-03）vs 3.6%（2019-03）；低度就業約 42% | 2026 | NY Fed [連結](https://www.newyorkfed.org/research/college-labor-market) | "5.6 percent in March 2026, up from 3.6 percent in March 2019" | 僅二手 | 折線 |
| E8 | 2023 屆美國畢業生 **52%** 一年後低度就業 | 2025-07 | Burning Glass《No Country for Young Grads》[連結](https://www.burningglassinstitute.org/research/no-country-for-young-grads) | "a bachelor's degree is no longer a reliable path to professional employment" | 僅二手 | 單一大數字 |

注意：
- E3 作者強調這是描述性結果，不是因果；主因是「少招新人」，不是裁員。「13%」是 2025-08 初版論文（資料至 2025-07）的數字，「16%」是 2025-11 修訂版，算法不同；同口徑序列見 E3S（15%→19%）。【05 查核更正：先前寫「13% 查無出處」有誤】
- E7 另有紐約 Fed 研究把多數上升歸因於遠距工作，不能全算在 AI 頭上。

### B. 台灣：新鮮人、AI 職缺、學用落差

| id | 數字 | 年份 | 來源 | 原文關鍵句 | 可信度 | 圖表 |
|---|---|---|---|---|---|---|
| T1 | 歡迎新鮮人的 AI 職缺 **6.7 萬**，**62% 不限科系** | 2026 Q1 | 104 [連結](https://blog.104.com.tw/104data-fresh-graduate-ai-position/) | 「2026年第一季歡迎新鮮人的AI相關工作機會則已突破6.7萬個，其中有62%不限科系」（05 查核改為原句） | 已核實 | 100% 堆疊 |
| T2 | 約 **78 萬**個正職歡迎新鮮人 | 2026 | 104（2026-05-14）[連結](https://blog.104.com.tw/2026-fresh-graduate-job-search-trends/) | 「2026年市場上約有78萬個正職工作歡迎新鮮人」 | 已核實 | 單一大數字（反證／平衡） |
| T3 | **75%** 企業願為 AI 技能加薪，平均 +9.5% 以上 | 2026 | 104 薪酬趨勢調查（同上連結） | 「有75%的企業願意為具AI技能的人才提供薪資加碼，平均增幅達9.5%以上」 | 已核實 | 大數字＋副數字 |
| T4 | 科技業軟體工程類需求 **年減 5%** | 2026 | 104（同上） | 「科技業軟體工程類人員需求面臨盤整、年減5%」 | 已核實 | 附註 |
| T5 | **56.7%** 企業認為履歷與面試表現落差擴大 | 2025 | 104 人資 F.B.I 報告（同上） | 「求職者履歷內容與實際面試表現的落差正在擴大」 | 已核實 | 大數字（接「作品集＝證據」） |
| T6 | 只有 **11%** 認為學校的 AI 教育完全夠用；59.4% 部分滿足 | 2026-06 | 1111 × 資策會，n=1,039 [連結](https://www.1111.com.tw/news/jobns/166251) | 「僅11%的受訪者認為學校培育的AI數位能力「完全可以」滿足職場所需」 | 已核實 | 堆疊長條 |
| T7 | AI 職缺應徵人數 **+102.9%**（2023→2025）；41% 企業預期 AI 人力需求增加 | 2026-06 | 同上 | 「應徵AI領域相關職缺的人數大幅成長102.9%」 | 已核實 | 大數字 |
| T8 | 2025 年 **7 萬**名新鮮人應徵 AI 職務，年增 46% | 2026-04 | 104／經濟日報 [連結](https://udn.com/news/story/7269/9426581) | （research/02 整理） | 已核實 | 大數字 |

### C. AI 放大個人產出（「放大自己」的證據）

| id | 數字 | 年份 | 來源 | 原文關鍵句 | 可信度 | 圖表 |
|---|---|---|---|---|---|---|
| P1 | BCG 顧問 +12.2% 任務、+25.1% 速度、**+40% 品質**；邊界外答對率 **−19pp** | 2023 | Dell'Acqua, Mollick et al. HBS WP 24-013，n=758 [連結](https://papers.ssrn.com/abstract=4573321) | "consultants using AI were 19 percentage points less likely to produce correct solutions" | 已核實（PDF） | 綠紅對比 |
| P2 | 後半段的人 **+43%**，前半段 +17% | 2023 | 同上 | "the bottom-half-skill performers exhibited the most substantial surge in performance, 43%, compared to the top-half-skill subjects, 17%" | 已核實（PDF） | 對比長條 |
| P3 | 客服 +14%，新手 **+34%**，資深幾乎沒變 | 2025 | Brynjolfsson, Li & Raymond, QJE，n=5,179 [連結](https://www.nber.org/papers/w31161) | "by 14% on average, including a 34% improvement for novice and low-skilled workers" | 已核實 | 三根長條 |
| P4 | 寫作耗時 **−40%**，品質 **+18%** | 2023 | Noy & Zhang, Science，n=453 [連結](https://news.mit.edu/2023/study-finds-chatgpt-boosts-worker-productivity-writing-0714) | "decreased the time ... by 40 percent ... rose by 18 percent" | 已核實 | 雙數字 |
| P5 | **一個人＋AI ≈ 沒有 AI 的團隊** | 2025 | Dell'Acqua, Ayoubi et al.〈The Cybernetic Teammate〉NBER w33641，n=776 [連結](https://www.nber.org/papers/w33641) | "individuals with AI matched the performance of teams without AI ... AI breaks down functional silos." | 已核實（主句）；SD 數值僅二手 | 四根長條（0／0.24／0.37／0.39 SD） |
| P6 | 單項任務耗時 **−80%** | 2025-11 | Anthropic〈Estimating AI productivity gains〉[連結](https://www.anthropic.com/research/estimating-productivity-gains) | "Claude speeds up individual tasks by about 80% ... might overstate current productivity effects" | 已核實 | 大數字＋警語 |
| P7 | 工作中用 Claude 比例 28% → **59%**；自評 +20% → **+50%**；**27%** 是沒 AI 不會做的事 | 2025-12 | Anthropic〈How AI is transforming work at Anthropic〉，n=132 [連結](https://www.anthropic.com/research/how-ai-is-transforming-work-at-anthropic) | "27% of their Claude-assisted work wouldn't have been done without it." | 已核實（自評） | 兩點折線 |
| P8 | 每位工程師 commit 速度 **5 倍**（vs 半年前） | 2026-10 | Anthropic〈Employment at Anthropic〉[連結](https://www.anthropic.com/research/employment-at-anthropic) | "code commits per engineer ... 5x their velocity as six months ago" | 已核實 | 大數字 5× |
| P9 | 資深開發者實際 **慢 19%**，自以為快 20% | 2025-07 | METR [連結](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/) | （整理句） | 已核實 | 感覺 vs 實際 |
| P10 | 多輪對話成功率約 **67%** vs 單次約 49%；增強型 52% vs 自動化 45% | 2026-01 | Anthropic Economic Index [連結](https://www.anthropic.com/research/anthropic-economic-index-january-2026-report) | "could instead reinforce the value of their complementary expertise." | 已核實 | 對比長條 |

注意：
- P7 是自評數字。同一篇文章裡，超過一半人說能「完全委派」的工作只有 0–20%，也有人擔心技能萎縮。
- P2、P3 是「拉平」的證據：AI 主要幫的是新手。
- P10 可以支撐「十問十答叫學習」。

### D. 前 1%／超級個體

| id | 數字 | 年份 | 來源 | 原文關鍵句 | 可信度 | 圖表 |
|---|---|---|---|---|---|---|
| S1 | **前 1% 貢獻 10% 產出**；前 5% 貢獻 26%（作者以研究 1：學者發表量的分布推算，05 查核補註） | 2012 | O'Boyle & Aguinis, Personnel Psychology（198 組、633,263 人）[PDF](https://www.hermanaguinis.com/pdf/PPsych2012.pdf) | "Ten percent of productivity comes from the top percentile and 26% of output derives from the top 5% of workers." | 已核實（PDF） | 常態 vs 長尾曲線 |
| S2 | 單人創辦新創占比 23.7%（2019）→ **36.3%**（2025 H1） | 2025-12 | Carta Solo Founders Report [連結](https://carta.com/data/solo-founders-report) | "rose from 23.7% in 2019 to 36.3% in H1 2025" | 僅二手 | 折線 |
| S3 | Base44 單一創辦人，約 6 個月以 **8,000 萬美元**賣給 Wix（被收購時有 8 名員工） | 2025-06 | TechCrunch [連結](https://techcrunch.com/2025/06/18/6-month-old-solo-owned-vibe-coder-base44-sells-to-wix-for-80m-cash) | "6-month-old, bootstrapped vibe-coding startup" | 僅二手 | 時間軸故事 |
| S4 | Altman 與 CEO 朋友賭「第一家一人十億美元公司」 | 2024-02 | Fortune [連結](https://fortune.com/2024/02/04/sam-altman-one-person-unicorn-silicon-valley-founder-myth/) | （轉述） | 僅二手 | 金句卡 |
| S5 | 前 20 名資工系畢業生進大廠當工程師的機率 **−45%**；自稱創辦人的比例是 2022 屆的 **2 倍** | 2026-06 | SignalFire 2026 [連結](https://www.signalfire.com/blog/signalfire-state-of-talent-report-2026) | "twice as likely to call themselves a founder" | 已核實 | 雙數字 |
| S6 | 「新人第一天就是主管，因為管的是 AI」 | 2025-04 | Microsoft Work Trend Index [連結](https://www.microsoft.com/en-us/worklab/work-trend-index/2025-the-year-the-frontier-firm-is-born) | "even entry-level employees are managers from day one—because they're managing AI." | 已核實 | 金句卡 |

注意：
- S1 引起過批評。Sackett（2013）指出樣本是學者、藝人、運動員，不代表一般職務。
- S2 同一份報告指出，單人創辦的公司只拿到 14.7% 的募資金額。簡立峰的原話是：「在台灣，我個人高度不建議一人創業」。

### E. 不同職業與產業的影響（曝險度、增強 vs 取代）

| id | 數字 | 年份 | 來源 | 原文關鍵句 | 可信度 | 圖表 |
|---|---|---|---|---|---|---|
| X1 | 全球 **~40%** 工作曝險；先進經濟體 **60%**、新興 40%、低所得 26%；曝險者約一半會被增強 | 2024-01 | IMF [連結](https://www.imf.org/en/blogs/articles/2024/01/14/ai-will-transform-the-global-economy-lets-make-sure-it-benefits-humanity) | "Roughly half the exposed jobs may benefit from AI integration, enhancing productivity." | 已核實 | 長條＋各半堆疊 |
| X2 | 每 **4** 個勞工有 1 個曝險；多數工作會轉型而非消失 | 2025-05 | ILO 2025 Update [連結](https://www.ilo.org/publications/generative-ai-and-jobs-2025-update) | "most jobs will be transformed rather than made redundant" | 已核實（3.3% 最高曝險、34% vs 11% 僅二手） | 4 個人形圖示 |
| X3 | AI 適用度：口譯筆譯 0.49、歷史學者 0.48、業務類 0.32、電腦數學 0.30、醫療支援 0.05 | 2025 | Microsoft Research〈Working with AI〉[連結](https://arxiv.org/abs/2507.07935) | "all occupational groups have at least some potential for AI impact" | 僅二手 | 橫向長條 |
| X4 | 新增 1.7 億、消失 9,200 萬、淨增 **7,800 萬**；**39%** 技能會改變 | 2025-01 | WEF Future of Jobs 2025 [連結](https://www.weforum.org/press/2025/01/future-of-jobs-report-2025-78-million-new-job-opportunities-by-2030-but-urgent-upskilling-needed-to-prepare-workforces/) | "two-fifths (39%) of their existing skill sets to be transformed or outdated" | 僅二手 | 瀑布圖 |
| X5 | 「直接交辦」型對話 27% → **39%**；企業 API 77% 屬自動化 | 2025-09 | Anthropic Economic Index [連結](https://www.anthropic.com/research/anthropic-economic-index-september-2025-report) | "entry-level workers face worse labor market prospects" | 已核實 | 兩點折線 |

**用在「不同領域如何自居」的建議組合：**
- X1 先講「曝險不等於失業，一半是被增強」
- 接 E4：取代型職業下滑，互補型持平
- 再接 X3：連歷史學者、口譯都是高適用度，「文科不安全、理科也不安全，安全的是會用 AI 做判斷的人」
- 最後接 T1：62% 不限科系
- X3 的數字上台前要對 GitHub 結果檔：https://github.com/microsoft/working-with-ai

### F. 學習科學：AI 讓人變強還是變弱

| id | 數字 | 年份 | 來源 | 原文關鍵句 | 可信度 | 圖表 |
|---|---|---|---|---|---|---|
| L1 | 一般版練習 **+48%**、考試 **−17%**；家教版練習 **+127%**、考試不變差 | 2025 | Bastani et al., PNAS（約 1,000 名高中生）[連結](https://knowledge.wharton.upenn.edu/article/without-guardrails-generative-ai-can-harm-education) | "they performed 17% worse than the control group"（05 查核改為 Wharton 原句） | 已核實 | 分組長條 |
| L2 | AI 組測驗 **50%** vs 手寫組 **67%**；高分組是「先生成、再追問理解」 | 2026-01 | Anthropic RCT，n=52 [連結](https://www.anthropic.com/research/AI-assistance-coding-skills) | "the AI group averaged 50% on the quiz, compared to 67% in the hand-coding group." | 已核實 | 對比長條 |
| L3 | 精心設計的 AI 家教：學習增益 **2 倍以上**，用時中位數 49 分 vs 60 分 | 2025-06 | Kestin, Miller et al., Scientific Reports，n=194 [連結](https://pmc.ncbi.nlm.nih.gov/articles/PMC12179260/) | 中位數後測 4.5 vs 3.5，前測 2.75；效果量 0.73–1.3 SD | 已核實 | 增益對比（1.75 vs 0.75） |
| L4 | 奈及利亞 6 週 AI 輔導 ≈ 約 2 年學習 | 2025-05 | World Bank WP 11125 [連結](https://openknowledge.worldbank.org/entities/publication/15e1ff08-15ae-4f7a-b2a8-d146e6c113ee/full) | "the intervention as a whole ... teacher guidance with specific prompts, is driving the results" | 僅二手（0.3 SD 未核實） | 大數字 |
| L5 | 越信任 GenAI，批判性思考越少 | 2025 | Microsoft／CMU CHI 2025，n=319 [連結](https://www.microsoft.com/en-us/research/?p=1135061) | （整理句） | 已核實 | 概念圖 |
| L6 | 只有 **10.1%** 先討論做法；做成品時查核事實少 3.7pp | 2026 | Anthropic AI Fluency Index [連結](https://academy.claude.com/tutorials/the-ai-fluency-index) | （research/01） | 已核實 | 大數字 |
| L7 | 學生對話中 AI 做 Creating 39.8%、Analyzing 30.2%、Remembering 1.8% | 2025-04 | Anthropic Education Report [連結](https://www.anthropic.com/news/anthropic-education-report-how-university-students-use-claude) | （research/01） | 已核實 | 倒金字塔 |
| L8 | MIT EEG：先自己寫再用 LLM 較好（第 4 階段 n=18） | 2025 | arXiv 2506.08872（預印本） | "cognitive debt" | 已核實，但只能當警訊 | 教學卡：檢查樣本數 |

**學習科學的一句話結論：** L1＋L2＋L3 三筆一起看，結論不是「AI 好或壞」，而是「沒有設計的 AI 讓你變弱，有設計的 AI 讓你變強」。這正好是「術」的核心（think first、先生成再理解），也是 Skill 這個「器」存在的理由。

### G. 講者語錄（可做成數據卡）

| id | 內容 | 來源 | 可信度 | 圖表 |
|---|---|---|---|---|
| Q1 | 簡立峰：「80％是專業領域知識，20％才是AI工具的運用能力」 | 數位時代 2026-11-19 [連結](https://www.bnext.com.tw/article/93123/2026-meet-taipei-lee-feng-chien) | 已核實 | 80/20 圓環 |
| Q2 | 呂冠緯：「我做那些事情的時間大概可以省下 80%，更多的時間是在經營跟深化那些重要的關係。」 | 臺大演講 17:29 [連結](https://www.youtube.com/watch?v=0JiRLfdxVHo) | 已核實（Whisper 轉錄，上台前對影片） | 與 P6 並排成「兩個 80%」 |

---

## 四、查無實據或不要用的說法

| 說法 | 狀況 | 替代 |
|---|---|---|
| AI＋專案放大自己 **20 倍** | 找不到任何受控研究；Nubank 的「20x」是成本降幅 | 當口號；數據改用 P5（一人＝一團隊）、P8（5×） |
| 「企業**已經不需要**新鮮人」 | 只有「明顯變少」的數據；台灣仍有 78 萬職缺（T2）；104／1111 沒有「因 AI 少招新鮮人」的比例 | 問句語氣，或標「美國數據」 |
| 「前 1% 超級個體」是 AI 造成的 | 沒有研究這樣說；S1 是 2012 年非 AI 研究 | S1 只說明「1% 一直存在」 |
| ~~Canaries「13%」查無出處~~ | 【05 查核更正】13% 是 2025-08 初版論文數字，真實存在但已被新版取代 | 用同口徑 15%→19%（E3S） |
| Stanford「55% faster／20% lower comprehension」 | 查無一手來源（research/01） | 用 L2 |
| WEF「100 人中 59 人需再培訓」「40% 雇主縮編」 | 未找到原文 | 用 X4 的 39% |
| LinkedIn「2030 年 70% 技能受 AI 影響」、Cake「AI 職缺 +28.1%」、TWNIC 18–29 歲 79.33% | 未核實（research/02、01） | 不用 |
| Midjourney 11 人、人均營收 2,000 萬美元等 AI 新創人均營收 | 都是估算，各來源差很大 | 不上數字，只當口頭故事 |
| 世界銀行奈及利亞「0.3 SD」 | 未核實 | 用「約 2 年」並標轉述 |
| 台灣本地的 AI 職業曝險比例 | 中研院、國發會、主計總處都沒找到 | 用 ILO／IMF 國際數字 |
| Amodei「一半入門白領工作會消失」 | Axios 轉述加片段引語（research/02 Q20） | 要用就標「轉述」 |

---

## 五、給後續流程的圖表使用建議

- **道（開場與核心理念）：** E3 大數字 → E5 對比 → E4 左右對比（翻轉）→ S1 長尾曲線（1% 一直存在）→ P2「AI 拉平基本功」→ E6 金句「自主性與判斷力」
- **道（不同領域自居）：** X1 → X3 → T1 → Q1（80/20）
- **術（如何用 AI 才會變強）：** L1 → L2 → P1 邊界 → P9 感覺 vs 實際 → P10 多輪 > 單次
- **法／器（實作段）：** 少放數據，必要時用 L3（教學設計寫進去才有效，即 Skill）、L6（做出成品就停止判斷）當檢查點提醒
- **收尾（AI＋專案＝放大）：** P5 一人＝一團隊 → P7「27% 是沒 AI 不會做的事」→ Q2 兩個 80%

**頁腳格式建議：**`來源：Stanford Digital Economy Lab, 2026｜描述性資料`。僅二手的數據加註「轉述」。

---

## 六、04 架構階段補查（2026-12-08）

講者要求數據頁做成「圖表＋原文引述」，優先畫趨勢。架構階段為此補查兩筆，已寫進 `data.json`：

| id | 數字 | 來源 | 原文關鍵句 | 可信度 | 圖表 |
|---|---|---|---|---|---|
| E3S | 【05 查核更正】作者同口徑比較：**−15%（資料至 2025-07）→ −19%（資料至 2026-06）**；資深勞工沒有類似落差。原本的「−16%（2025-11 版）→ −19%」混用兩種算法，已停用 | Stanford Digital Economy Lab，2026-08-12 更新說明 [連結](https://digitaleconomy.stanford.edu/news/canariesaug26/) | "by this same measure, the shortfall was 15% at the July 2025 data vintage and is 19% as of June 2026." / "experienced workers show no comparable gap." | 已核實（2026-12-08 開原頁） | 兩點折線＋資深 0 線 |
| E7b | 美國應屆畢業生失業率 2026 Q3 **5.2%**，一年多來最低 | NY Fed [連結](https://www.newyorkfed.org/research/college-labor-market) | "The unemployment rate fell to 5.2 percent, its lowest level in more than a year." | 已核實 | 平衡用；不單獨上大數字 |

查不到的序列：
- SignalFire 2026 的新鮮人招募逐年數字只在圖片裡，文字只給「vs 2019：−65%／−76%」。因此 E1 畫成「2019＝100 對 2025」的兩根長條，不畫逐年折線。
- NY Fed 的歷史下載檔只有低度就業職類，沒有失業率的年序列。E7 的 2019、2026-03 兩點仍標「僅二手」，不上投影片。
- Canaries 的逐月就業指數只在論文圖裡，無法取得數值。改用 E3S（版本間落差）＋E4（取代 vs 互補）做趨勢和對比。

結論：可上投影片的「時間趨勢」只有兩點型（E3S、E5、P7、X5、E1），其餘數據頁一律用「對比圖」（實驗組 vs 對照組、取代 vs 互補）。不退回單一大數字。

補抄原文（供「圖表＋原文引述」頁使用）：

| id | 原文 | 樣本／日期 | 備註 |
|---|---|---|---|
| P9 | "developers expected AI to speed them up by 24%" / "they take 19% longer to complete issues" / "still believed AI had sped them up by 20%" | 16 名資深開發者、246 個 issue，2025-07 | METR 原頁自註已過時（2026-02 有更新），台上說「2025 年初的研究」 |
| L6 | "consults AI on approach before execution 10.1%" / "In only 30% of conversations do users tell Claude how they'd like it to interact with them." / artifact 對話 "check facts (-3.7pp)"、"question its reasoning (-3.1 percentage points)" | 9,830 段 Claude.ai 對話，2026-01-20～26，2026-02-23 發表 | 已核實 |
| P5 | "individuals with AI matched the performance of teams without AI" | 776 名 P&G 專業人員，預先登記的實地實驗 | NBER 摘要**沒有** SD 數值；投影片只畫 2×2 設計圖＋「≈」，不畫數值長條 |

### 補記（2026-12-08）：L6 改用原圖
P23 改為直接引用原文 Figure 1「Behavioral indicator prevalence」（存於 `assets/fluency-index-fig1.png`，裁去原圖標題）。原圖完整數值：iterates and refines 85.7%｜clarifies goal 51.1%｜provides examples 41.1%｜specifies format 30%｜sets interaction mode 30%｜tone/style 22.7%｜identifies missing context 20.3%｜defines audience 17.6%｜questions reasoning 15.8%｜consults on approach before execution 10.1%｜checks facts 8.7%。n=9,830，2026-01-20～26。作者 Swanson, Bent, Ludwig, Dakan, Feller，2026-02-23。原文句：「85.7% of the conversations in our sample exhibited iteration and refinement」。

### 補記（2026-12-08）：P20 改用原圖
P20（P9）改為直接引用 METR 原圖「Against Expert Forecasts and Developer Self-Reports, Early-2025 AI Slows Down Experienced Open-Source Developers」，即論文 Figure 1（arXiv 2507.09089；部落格 https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/ 第一張圖，原檔 https://metr.org/assets/images/downlift/forecasted-vs-observed.png，CC-BY）。存於 `assets/metr-2025-forecast-vs-observed.png`，裁去原圖大標題與副標，保留座標軸與 metr.org｜CC-BY 標示。原圖點位：經濟學專家預測約 −39%、ML 專家預測約 −38%、開發者事前預期約 −24%、開發者事後自評約 −20%（皆為「變快」）、實際觀測 +19%（變慢，誤差範圍約 +2% 到 +40%）。與 P9 既有數字一致。換用的原文句：「even after experiencing the slowdown, they still believed AI had sped them up by 20%」。

### 補記（2026-12-08）：P13 保留自繪
查過 104 部落格原文（僅一張 AI 生成情境照）、104 官方新聞稿 PDF（https://corp.104.com.tw/archive/storage/news/filename_1604.pdf，只有產業／職類／學科排行表，沒有 62% 的圖），以及 1111 新聞頁（https://www.1111.com.tw/news/jobns/166251，只有記者會照片）。兩邊都沒有官方發布的數據圖卡，P13 保留自繪。附帶核對：1111 原文「僅11%……「完全可以」」「近六成(59.4%)……「部分滿足」」「超過三成的新鮮人感到能力不足或完全無法應對」；11＋59.4＝70.4，餘數 29.6% 與原文「超過三成」略有出入（可能有未作答或四捨五入），頁面標「約三成」維持不變。

### 補記（2026-12-08）：P03 改用原圖
P03 改為直接引用 Anthropic〈How employment is changing at Anthropic〉（Wilmers, Catipon, Massenkoff, McCrory，2026-10-16）原文 Figure 1「Decline of entry-level technical hiring at Anthropic」，網址 https://www.anthropic.com/research/employment-at-anthropic ，原圖 https://assets.claude.com/164be0e20d6b2acfe62e955314f8a3597f79ed15.png 。只裁左半「Technical departments」，去掉大標題與右半非技術部門，存於 `assets/anthropic-employment-fig1-junior.png`。原圖數值：Hires（新進人員中的資淺者）2025-05 約 27% → 2026-06 9%｜Headcount（在職）2025-03 21% → 14%｜Open roles（職缺）→ 6%；非技術部門同期 Hires 26%、Headcount 25%、Open roles 13%。
- 與本檔差異：(1) 原文正式篇名是〈How employment is changing at Anthropic〉，頁面改用此名；(2) 27%→9% 的起點可從圖上讀出是 2025 年 5 月（Hires 線起點），終點約 2026 年 6 月，不是 2026 年 10 月（10 月是發表日）；舊自繪圖的「2026 年 10 月」標籤已隨自繪圖移除；(3) 新增圖上的 6%（技術職缺中的資淺職缺），原文文字只說 "Postings for juniors have fallen particularly sharply since December 2025."
- 頁面引述改用 E6："Hiring managers increasingly focus on applicants' autonomy and judgment, rather than execution and narrow expertise."（原文為彎引號 ’，因字型間距改用直引號，字詞未改）

### 補記（2026-12-08）：P26 改用原圖
P26 左側改為 Dell'Acqua, Ayoubi et al.〈The Cybernetic Teammate〉NBER Working Paper 33641（2025-04）原文 Figure 2「Average Solution Quality」，PDF https://www.nber.org/system/files/working_papers/w33641/w33641.pdf （第 30 頁，以 pdfimages 取出原始嵌入圖，原圖本身無標題，未裁切），存於 `assets/cybernetic-teammate-fig2-quality.png`。
- P5 的 SD 數值現已由論文原文核實（Section 5.1，Table 2）："Teams without AI show a quality improvement of 0.24 standard deviations over individuals without AI (p < 0.05)" / "individuals with AI demonstrate a 0.37 standard deviation increase (p < 0.01), while teams with AI show a 0.39 standard deviation improvement (p < 0.01)"。上方表格 P5 的「SD 數值僅二手」可改為「已核實（論文第 14 頁）」。實驗期間 2024 年 5–7 月。論文措辭是個人＋AI 與無 AI 團隊 "comparable"，台上說「追平」，不說「贏過」。
- Anthropic〈How AI is transforming work at Anthropic〉（2025-12-02）原頁 6 張圖都是任務別細項，沒有 28%→59%、+20%→+50% 或 27% 的圖，這些數字只在內文。因此 P26 不放這篇的圖：27% 改成右側一列文字數字，28%→59%、+20%→+50% 移到講者備註。

### 補記（2026-12-08）：P19 改用原圖
P19 改為直接引用 Dell'Acqua, Mollick et al. HBS WP 24-013（SSRN 4573321）原文兩張圖，PDF 取自 MIT Sloan 官網存放的 SSRN 版本：https://mitsloan.mit.edu/sites/default/files/2023-10/SSRN-id4573321.pdf （HBS 官網 PDF 連結已失效；SSRN 需登入）。
- Figure 2「Performance Distribution - Inside the Frontier」→ `assets/jagged-frontier-fig2-quality-distribution.png`（PDF p.32，裁去圖標題與 Notes）。原文數值：對照組平均 4.1；GPT + Overview +1.75（+42.5%）、GPT Only +1.56（+38%），人工評分；摘要寫 "more than 40% higher quality"。橘框標出藍色平均線到紅色平均線的位移。
- Figure 7「Performance - Outside the Frontier」→ `assets/jagged-frontier-fig7-outside-correctness.png`（PDF p.37）。原圖數值：Control 84.5%｜GenAI Use + Overview 60.0%｜GenAI use 70.6%；兩組合併比對照組少 19 個百分點（分開看 −24pp、−13pp，Table 4）。橘框標出兩組 AI。
- 與 P1 列一致，無差異。

### 補記（2026-12-08）：P09 改用原圖
- 右半：同上 PDF 的 Figure 5「Bottom-Half Skills and Top-Half Skills - Inside the Frontier」→ `assets/jagged-frontier-fig5-bottom-top-half.png`（PDF p.35）。原圖數值：後半段 4.05 → 5.79（+43%）；前半段 5.20 → 6.06（+17%）（和自己在基準任務的分數比）。橘框標出後半段。與 P2 列一致。
- 左半：O'Boyle & Aguinis 2012 原文 Figure 2 Panel a「Distribution of Individual Performance for Researchers (N = 490,185)」→ `assets/oboyle-aguinis-2012-fig2a-researchers.png`，PDF 取自作者官網 https://www.hermanaguinis.com/pdf/PPsych2012.pdf （p.90，原頁橫置，已轉正，裁去其他四個 panel 與圖說）。圖上沒有 10%／26% 這兩個數字，只呈現冪律長尾的形狀；10%／26% 仍是原文文字（研究 1 推算），放在頁面右側大數字與引述。橘框標出長尾。原圖為 120 ppi 點陣長條＋向量文字，形狀清楚，x 軸刻度字偏小。與 S1 列一致。

### 補記（2026-12-08）：P34 改用原圖
P34 改為直接引用 Anthropic〈The AI Fluency Index〉原文 Figure 3「The artifact effect」（頁面第 3 張圖，https://academy.claude.com/tutorials/the-ai-fluency-index ；原圖 https://academy.claude.com/assets/media/f0fab654d7d2116a512dd642554ba480e27840466cefaf56dba6536922df1915.png ），裁去原圖標題，存於 `assets/fluency-index-fig3-artifact.png`。原圖數值（有成品 vs 沒成品）：refines and iterates 94.1% vs 84.5%（+9.7pp）｜clarifies goal 64% vs 49.3%（+14.7pp）｜provides examples 52.9% vs 39.5%（+13.4pp）｜specifies format 42.8% vs 28.3%（+14.5pp）｜checks facts 5.5% vs 9.2%（−3.7pp）｜questions reasoning 13% vs 16.2%（−3.1pp）｜identifies missing context 15.8% vs 21%（−5.2pp）。n=1,209（有成品）vs 8,621（沒成品）。畫面新增原文句：「if the work looks finished, users might treat it as such.」與 L6 數字一致，無差異；畫面另補上 −5.2pp（缺漏脈絡），原頁只放 −3.7、−3.1。

### 補記（2026-12-08）：P17 改用原圖
P17 主圖改為 Anthropic〈How AI assistance impacts the formation of coding skills〉（2026-01-29，https://www.anthropic.com/research/AI-assistance-coding-skills ）的結果圖「How AI assistance impacts coding speed and skill formation」（頁面第 2 張圖，原圖 https://assets.claude.com/ab5167a53ff0de956bd500b01b30d8aba028d843.png ；對應論文 arXiv:2601.20245 Figure 1／Figure 6），裁去原圖標題，存於 `assets/anthropic-coding-skills-quiz.png`。橘框標在 Quiz Score 面板（AI vs No AI）。
- **L2 差異**：部落格文字寫「AI 組 50% vs 手寫組 67%」，但原圖的 No AI 點落在約 65%（圖的 alt 文字也寫 "about 50% versus about 65%"），論文寫 "4.15 point difference … For a 27-point quiz, this translates into a 15.4% score difference"（50+15.4≈65）。畫面改依原圖寫「50%｜不用 AI 組約 65%」，不再上 67%；67% 的英文引述從畫面移除，差異寫在 notes。
- Bastani et al.（PNAS 2025，PMC12232635）原文沒有「練習 vs 考試」的圖，結果只在 Table 1（迴歸係數 0.137／0.361／−0.054／−0.004），因此不用原圖，改用右側數字（−17%、家教版持平、練習 +127%）。英文引述改用 PNAS 摘要原句 "when access is subsequently taken away, students actually perform worse than those who never had access"，取代原本的 Wharton 轉述句。

### 補記（2026-12-08）：P04 改用原圖
P04 改用 Brynjolfsson, Chandar & Chen〈Canaries in the Coal Mine?〉2026-08-12 修訂版的原圖 Figure 3 左上格「Early Career 1 (22-25)」。圖檔取自 Stanford Digital Economy Lab 同日發布的更新說明頁 https://digitaleconomy.stanford.edu/news/canariesaug26/ （image2，原標題「Headcount Over Time By AI Exposure, Ages 22-25 (Normalized)」，與論文 PDF https://digitaleconomy.stanford.edu/app/uploads/2026/08/Canaries_August2026.pdf 第 10 頁 Figure 3 該格的線相同），裁去原圖標題，存於 `assets/canaries-fig3-age22-25.png`。右側數字：最高曝險兩組 −11%、最低曝險三組 +10%（2022-11 → 2026-06），缺口 21 個百分點＝相對 19%；同口徑 2025-07 資料為 15%。原文句：「Employment of 22–25-year-olds in the two most exposed quintiles fell about 11% between November 2022 and June 2026, while employment of the same age group in the three least-exposed quintiles grew about 10%—a divergence of 21 percentage points, or 19% relative to growth for the bottom three quintiles.」−11%／+10% 為本次新增上畫面的數字，與 E3／E3S 的 19%、15% 一致，無衝突。

### 補記（2026-12-08）：P06 改用原圖
P06 左側改用同一論文 Figure 5 的 Panel B「Automation ("automative")」與 Panel C「Complementarity ("augmentative")」（22–25 歲，Anthropic Economic Index 2025-03 版分類），取自論文 PDF 第 18 頁，400 dpi 轉檔後兩格左右並排，存於 `assets/canaries-fig5-automation-vs-complement.png`。原文對 Panel C 的描述：「the fifth quintile has among the fastest employment growth」，但也寫「The complementarity gradient is mixed」，此限制寫在 notes。IMF 部分（X1：先進經濟體 60%、約一半受益）未能取得原圖：imf.org 對自動下載回 403（Akamai），Blog 文字已以 WebFetch 核對原句「about 60 percent of jobs may be impacted by AI」「Roughly half the exposed jobs may benefit from AI integration, enhancing productivity.」；原自繪的 60% 堆疊條因版面讓給原圖而改為右側兩個大數字（60%／約一半），數字不變。

### 補記（2026-12-08）：新增 P06b「哪些職業」
- 原圖：Brynjolfsson, Chandar & Chen〈Canaries in the Coal Mine?〉2026-08 版 PDF 第 62 頁，附錄 Figure B.3（軟體工程師、客服專員，依年齡拆分，2022-11 為 1）。assets：canaries-figB3-software-dev.png、canaries-figB3-customer-service.png（裁去原圖標題與圖例，圖例改以中文重繪於頁面）。
- 22–25 歲「約少兩成」為讀圖值（軟體工程師末端約 0.80，客服約 0.82）；論文內文未給這兩個職業的百分比，notes 已註明。
- 職業分類：同論文附錄表 A.9（Anthropic Economic Index，2025-09～2026-04 版）：Automation 最高例＝Customer Service Representatives、Accountants and Auditors、Sales Managers；Augmentation 最高例＝Chief Executives、Marketing Managers、Computer and Information Systems Managers；Per-capita usage 最低例＝Laborers and Freight Movers、Industrial Truck Operators、Welders。
