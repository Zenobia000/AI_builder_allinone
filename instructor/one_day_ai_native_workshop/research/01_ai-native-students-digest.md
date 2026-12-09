# AI 原生世代與 AI 協作：證據彙整（給講者用）

> 彙整日期：2026-12-07。資料來自 5 份平行研究的結果。
> 2026-12-08 補充：新增第 4b 節「呂冠緯觀點整理」（含臺大演講逐字稿整理，逐字稿在 `transcripts/`），第 7 節加入對應的未驗證說法。
> 標記方式：**【事實】** 表示有來源支撐，**【詮釋】** 是我對教學的推論，**【未驗證】** 表示只看過二手摘要或搜尋片段。只有二手來源的說法一律放在第 7 節。

---

## 1. 共識：國內外專家的共同主張

### 共識一：問題不在用不用 AI，而在怎麼用。同一個工具，可能讓你變強，也可能讓你變弱

- 【事實】Anthropic 2026-01 做了一個 RCT，n=52，受試者大多是資淺工程師，學一個陌生的 Python 函式庫。使用 AI 的組別測驗只拿 50%，手寫組拿 67%（d=0.738，p=0.01）。AI 組快了約 2 分鐘，但不顯著。高分者的做法是「先生成、再追問理解」或問概念問題。低分者的做法是全權委派，或越來越依賴 AI。https://www.anthropic.com/research/AI-assistance-coding-skills
- 【事實】Bastani 等人（PNAS 2025）找了約 1,000 名土耳其高中生做實驗。用一般版 GPT-4 練習時，成績比對照組好 48%，但不能用 AI 的考試反而差 17%。改成家教版（只給提示）後，練習成績 +127%，考試沒有變差。學生也高估了自己學到的程度。https://knowledge.wharton.upenn.edu/article/without-guardrails-generative-ai-can-harm-education
- 【事實】Mollick 寫道：「AI doesn't damage our brains, but unthinking use can damage our thinking.」https://www.oneusefulthing.org/p/against-brain-damage

### 共識二：先自己想，再找 AI（think first）

- 【事實】Mollick 的規則是「think first, write first, meet first」。https://www.oneusefulthing.org/p/against-brain-damage
- 【事實】MIT EEG 研究的第 4 階段發現，先自己寫、再用 LLM 的那一組，記憶和腦部活化都比較好。這是預印本，第 4 階段只有 n=18。https://arxiv.org/abs/2506.08872
- 【事實】Fan 等人的 BJET 研究：用 ChatGPT 的組別作文分數提高了，但後設認知活動變少，知識遷移也沒有提升。https://arxiv.org/abs/2412.09315v1（這份只看過摘要層級，數字見第 7 節）

### 共識三：人的工作從「做」轉成「出題、驗收、監督」，驗證是核心能力

- 【事實】李宏毅提出三種能力：「出題，把模糊的想法轉成明確目標」「驗收，知道什麼樣的成果才算符合需求」「監督……」，還說過「想做什麼比會做什麼重要」。https://www.bnext.com.tw/article/92416/ai-education-problem-finding-future-skills
- 【事實】簡立峰列出的四種能力中，包含「確保AI正確性與完成度」。https://www.knews.com.tw/news/CA89D51593EEFF986454EBE98CAEA546
- 【事實】Microsoft/CMU 在 CHI 2025 的研究（n=319）：越信任 GenAI，批判性思考越少。批判性思考的重心也從執行轉到驗證、整合和管理。https://www.microsoft.com/en-us/research/?p=1135061
- 【事實】Anthropic 的 4D 框架中，Discernment（評估產出）是四大能力之一。https://academy.claude.com/courses/ai-fluency-framework-foundations

### 共識四：要不要交給 AI、交多少，是人每一次都要做的決定

- 【事實】Karpathy 的論點包括：自主程度滑桿（autonomy slider）、「Iron Man suit」式的增強、讓 AI「on a tight leash」，以及 jagged intelligence（能力參差不齊）。https://www.latent.space/p/s3
- 【事實】4D 框架的 Delegation 能力，以及 Automation／Augmentation／Agency 三種模式。https://academy.claude.com/courses/ai-fluency-framework-foundations
- 【事實】Anthropic AI Fluency Index：只有 10.1% 的使用者會在 AI 執行前先討論做法，30% 會先設定互動方式。https://academy.claude.com/tutorials/the-ai-fluency-index

### 共識五：自己領域的知識，才是指揮 AI 的優勢（X+AI）

- 【事實】Andrew Ng 舉過一個例子：懂藝術史的人用風格、色票和藝術家的術語，能讓 Midjourney 產出更好的結果。他也說：「As coding becomes easier, more people should code, not fewer!」https://www.deeplearning.ai/the-batch/learn-the-language-of-software
- 【事實】簡立峰：「80％是專業領域知識，20％才是AI工具的運用能力」。https://www.bnext.com.tw/article/93123/2026-meet-taipei-lee-feng-chien 他也主張大學開「X+AI 課程」。https://www.knews.com.tw/news/CA89D51593EEFF986454EBE98CAEA546
- 【事實】104 人力銀行 2026 Q1 資料：歡迎新鮮人的 AI 職缺約 6.7 萬個，其中 62% 不限科系，而且以應用端職缺為主。https://blog.104.com.tw/104data-fresh-graduate-ai-position/

### 共識六：主動選擇「不直接給答案」的學習模式

- 【事實】OpenAI 在 2025-07-29 推出 Study Mode，用蘇格拉底式提問和提示引導。https://openai.com/index/chatgpt-study-mode/
- 【事實】哈佛 CS50 Duck 刻意設計成「less-helpful」，不直接給答案，但仍有大約四分之一的回答會吐出程式碼。https://news.harvard.edu/gazette/story/2026/09/taming-the-duck-for-starters/
- 【事實】Anthropic 的 RCT 也建議使用 Claude Code 的 Learning／Explanatory 輸出風格。https://www.anthropic.com/research/AI-assistance-coding-skills

### 共識七：交出去的東西要能自己解釋、要揭露 AI 的使用、要自己負責

- 【事實】Willison 的原則：「I won't commit any code to my repository if I couldn't explain exactly what it does to somebody else.」他也給了新手安全清單：保護金鑰、注意隱私、設定帳單上限。https://simonwillison.net/2025/Mar/19/vibe-coding/
- 【事實】台灣各校 AI 指引的共通點：課程層級可以自訂規範、要揭露使用、學生自負責任。https://ethics.moe.edu.tw/packagepost/detail/5/ （各校的細節條文見第 7 節）
- 【事實】Vista Cheng 的校園講座說「AI 是你的助理、不是你的代筆」，並提供揭露範本。https://slides.vista.tw/campus-ai-agent-2026/

### 共識八：工具一直在變，要教可以帶走的做法（Skill 是跨平台標準）

- 【事實】Agent Skills 標準已在 2026-10-22 捐給 Linux Foundation 旗下的 AAIF，超過 70 個平台已整合。https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation
- 【事實】Gemini CLI 的消費者免費方案在 2026-06-18 停止，改由 Antigravity CLI 接手。https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/
- 【事實】Willison 說 Skill「is a Markdown file telling the model how to do something」，而且可以帶到其他 agent 使用。https://simonwillison.net/2025/Oct/16/claude-skills/

---

## 2. 分歧與爭議

| 議題 | 一方 | 另一方 | 證據狀態 |
|---|---|---|---|
| 擁抱 AI 還是遠離 AI | 黃仁勳：「你不會因為AI失去工作，你會失去工作是因為有人比你更會使用AI」 https://tech.tvbs.com.tw/tech/3216407 | 陽明交大蔡金吾：25 歲前不要依賴 AI。遠見查證後指出，「25 歲」並沒有嚴謹的研究依據，但確實有研究顯示 AI 可能傷害學習 https://www.gvm.com.tw/article/132952 | 【詮釋】工作坊可以站在以證據為本的中間：用 AI，但要用完之後有長出新能力 |
| 「主修不重要」與「專業最重要」 | 黃仁勳：「我認為未來學什麼專業都不再是決定性的。」 https://www.bnext.com.tw/article/91060/ai-storytelling | 簡立峰 80/20 的領域知識說法 https://www.bnext.com.tw/article/93123/2026-meet-taipei-lee-feng-chien | 學生容易把前者聽成「專業沒用」，兩句要放在一起講 |
| 一人公司 | 簡立峰 2026-05（DIGITIMES，只有轉述）：AI 超級使用者可以用一人公司衝擊中小企業 https://www.digitimes.com.tw/tech/dt/n/shwnws.asp?id=0000755365_U66486IN5P4LU26P9V3GN | 簡立峰 2026-11 原話：「在台灣，我個人高度不建議一人創業」 https://www.bnext.com.tw/article/93123/2026-meet-taipei-lee-feng-chien | 立場隨時間改變，不要把他簡化成一人公司的代言人 |
| AI 讓人變快還是變慢 | METR 2025 年初的 RCT：資深開發者用 AI 反而慢了 19%，但自己以為快了 20% https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/ | METR 2026-02 的更新：現在可能已經變快，但新數據不可靠，正在重新設計研究 https://metr.org/blog/2026-02-24-uplift-update/ | 能持久成立的結論是「感覺和實際有落差」，不是 19% 這個數字 |
| 「ChatGPT 讓大腦退化」 | MIT EEG 研究提出 cognitive debt https://arxiv.org/abs/2506.08872 | 批評意見：樣本太小、EEG 標準模糊、有過度詮釋之嫌（同樣是預印本） https://arxiv.org/abs/2601.00856v1 | 只能當警訊。剛好可以拿來示範「檢查爆紅 AI 說法的樣本數」 |
| 正面 RCT 能不能推論 | 哈佛物理 AI 家教勝過主動學習課堂 https://pmc.ncbi.nlm.nih.gov/articles/PMC12179260/ | 這個家教花了好幾個月設計提示詞並附上標準答案，跟直接用 Claude Code 不是同一件事 | 【詮釋】正面效果來自寫進去的教學設計，這正是 Skill 的論點 |
| Agentic 工具的風險 | 工作坊的核心工具就是 coding agent | Anthropic 論文作者自己推測，Claude Code 這類 agentic 工具對技能養成的傷害可能比聊天側欄更大 https://www.anthropic.com/research/AI-assistance-coding-skills | 這是作者的推測，還沒有實證，所以鷹架要刻意設計 |
| 做出成品會讓人停止判斷 | 網站、影片的示範很有成就感 | AI Fluency Index：使用者在建 artifact 時，查核事實少 3.7 個百分點，質疑推理少 3.1 個百分點 https://academy.claude.com/tutorials/the-ai-fluency-index | 相關性資料，但正好打中這門課的形式 |

**證據不足的地方**
- 目前沒有研究長期追蹤大學生使用 agentic coding 工具後的去技能化現象。
- 多數研究是短期、小樣本或自陳資料。
- 很多來源是有商業利益的廠商（Anthropic、OpenAI、Microsoft、Snyk）。
- 證據以歐美情境為主，台灣學生的數據都是方便樣本。

---

## 3. 學習科學給工作坊的設計規則

1. **先想 3 分鐘才能下第一個 prompt。** 每個實作開始前，在紙上寫 3–5 行意圖：要做什麼、給誰用、怎樣才算完成。這可以取代很重的 SDD。
   - 證據：Mollick https://www.oneusefulthing.org/p/against-brain-damage；MIT 的順序效應 https://arxiv.org/abs/2506.08872
2. **生成之後一定要追問「為什麼」。** agent 產出後，學生至少問一個「為什麼這樣做？如果……會壞在哪？」才能往下走。
   - 證據：Anthropic RCT 中高分組的模式 https://www.anthropic.com/research/AI-assistance-coding-skills
3. **說給別人聽。** 每段 demo 結束後，不用 AI，讓夥伴用自己的話解釋 agent 剛剛做了什麼。這是在對抗「以為學會了」的錯覺。
   - 證據：Bastani 的高估現象 https://knowledge.wharton.upenn.edu/article/without-guardrails-generative-ai-can-harm-education；Mollick 的 Illusory Knowledge https://www.oneusefulthing.org/p/post-apocalyptic-education
4. **越精美的產出越要懷疑。** 安排固定的「挑毛病」檢查點，用 AI 以外的東西驗證：自己點過、找朋友試用、對照原始資料。
   - 證據：AI Fluency Index https://academy.claude.com/tutorials/the-ai-fluency-index；Microsoft CHI 2025 https://www.microsoft.com/en-us/research/?p=1135061
5. **先討論計畫再執行，並約定好互動方式**，例如「我錯了就反駁我」。這兩個習慣可以直接寫進 Skill。
   - 證據：AI Fluency Index 的 10.1% 與 30% https://academy.claude.com/tutorials/the-ai-fluency-index；Karpathy 的 tight leash https://www.latent.space/p/s3
6. **給檢核表當鷹架。** 例如：目標是什麼？我原本預期什麼？AI 做了哪些假設？我怎麼驗證？檢核表組的後設認知明顯比 ChatGPT 組好。
   - 證據：Fan 等人 https://arxiv.org/abs/2412.09315v1（摘要層級）
7. **Skill 就是護欄。** 讓學生寫一個「家教模式」的 Skill，叫 agent 先問問題、不要直接給答案，明天就能拿去讀書用。
   - 證據：Bastani 的 Tutor 組；CS50 Duck https://news.harvard.edu/gazette/story/2026/09/taming-the-duck-for-starters/；哈佛 RCT https://pmc.ncbi.nlm.nih.gov/articles/PMC12179260/
8. **別人的 Skill 要 fork 改過才用。** 大家都用同一個爆紅 Skill，做出來的東西就會長得一樣。
   - 證據：Doshi & Hauser 發現 AI 協助讓作品多樣性下降 https://pubmed.ncbi.nlm.nih.gov/38996021/
9. **不同科系混合配對。** AI 會拉大強弱學生的差距。非資訊背景的學生負責「做什麼、給誰」，資訊背景的學生處理環境問題。
   - 證據：Prather 等人 https://arxiv.org/abs/2405.17739；UFPE 黑客松 https://dl.acm.org/doi/10.1145/3786580.3786992（兩者都只看過摘要層級）
10. **講故事 15–20 分鐘後，馬上動手。** 每個小時都要摸到工具。
    - 證據：Freeman 等人的主動學習統合分析 https://pmc.ncbi.nlm.nih.gov/articles/PMC4060654/
    - 【詮釋】「態度」最好從學生自己剛踩到的 bug 或幻覺裡帶出來，不要開場就說教。

---

## 4. 簡立峰觀點整理（只列有來源的）

| 說法 | 原話或轉述 | 場合與日期 | 來源 |
|---|---|---|---|
| 「外包本身不見得是壞事，重點是『外包之後，我們有產生新的能力嗎？』」 | 原話 | 未來親子 2025-11-11 | https://futureparenting.cwgv.com.tw/family/content/index/34931 |
| 「AI不能取代我們的…就是我們的軟實力，所謂同理心的概念、問問題的能力，或者我們講說思辨的能力」 | 原話 | 風傳媒 2026-04-04 | https://www.storm.mg/article/11117849 |
| 「有能力管理自己，就有能力管AI」 | 原話 | 風傳媒 2026-04-04 | https://www.storm.mg/article/11117849 |
| 「兩歲時的能力，要把它要回來！」「我們需要從一個好問題開始。」 | 原話 | 遠見 2026-01-22，學測後寫給學生 | https://www.gvm.com.tw/article/127593 |
| 「80％是專業領域知識，20％才是AI工具的運用能力」「AI自動化不是創業勝利的最主要原因，但是你可以拿到入場券」「在台灣，我個人高度不建議一人創業，因為市場不夠大」 | 原話 | 數位時代 MEET Taipei 2026-11-19 | https://www.bnext.com.tw/article/93123/2026-meet-taipei-lee-feng-chien |
| 「最先影響的是初階白領、年輕人、剛畢業的新鮮人，尤其是名校生」「我更擔心的是那些正要畢業、卻來不及累積AI能力、又立刻要進職場的人」 | 原話。但這篇報導註明由 AI 起草、編輯查核 | 天下 SDGs×DEI 論壇 2026-04-27 | https://blog.104.com.tw/ai-fresh-graduate-job-crisis/ |
| 人機協作、確保 AI 正確性與完成度、跨領域、人際與軟實力；X+AI 課程；π 型人才 | 轉述（新聞報導） | 大學教務主管聯席會議 2026-06-29 | https://www.knews.com.tw/news/CA89D51593EEFF986454EBE98CAEA546 |
| 「兩個月內學完別人兩年的知識……」「學校教的是『AI會的知識』，企業要的是『AI還不會、但你要懂的東西』」「教育真正的任務，是讓孩子『保有思考』，讓大腦不會被外包」 | **轉述**，可能是作者的整理。文中明確標為原話的只有「The answer comes from smart ask.」 | 115 年全國大學校長會議，104 職場力 2026-02-21 | https://blog.104.com.tw/lee-feng-chien-ai-insights-for-fresh-graduates/ |
| AI 超級使用者可以用一人公司衝擊中小企業 | 轉述（沒有直接引語） | DIGITIMES 2026-05-15 | https://www.digitimes.com.tw/tech/dt/n/shwnws.asp?id=0000755365_U66486IN5P4LU26P9V3GN |

**開場金句候選（三句都是原話，有來源）**
1. 「外包之後，我們有產生新的能力嗎？」（未來親子）
   - 【詮釋】最適合當整天的主軸。Skill 就是這個問題的具體答案：把外包出去的流程，變成自己的能力。
2. 「有能力管理自己，就有能力管AI」（風傳媒）
3. 「80％是專業領域知識，20％才是AI工具的運用能力」（數位時代）
   - 【詮釋】適合混合科系的班級，也能用來打掉「一人公司」的炒作。

上台時建議在投影片標上「原話」或「媒體轉述」。

---

## 4b. 呂冠緯觀點整理（只列有來源的）

> 2026-12-08 補充。呂冠緯：均一平台教育基金會董事長（各來源職稱寫法不一：董事長／董事長兼執行長／負責人）。
> 用途：v0.3 改版的人文反思段（見 `../revision_v0.3_plan.md` 第 4 節）。定位是**一位教育者的視角**，拿來和講師的業界視角對話，不是當權威引用。

### 4b.1 主要演講：〈善用 AI 成為超級學習者——當工具跑得比人快，人還剩下什麼〉

- 【事實】臺大演講網，「115-1 人文與科技的對話」系列，拍攝 2026-10-21，上傳 2026-11-25，長 1:30:12（影片說明欄）。https://www.youtube.com/watch?v=0JiRLfdxVHo
- 逐字稿：`transcripts/lu-kuan-wei_ntu_2026-10-21.txt`（含時間碼）和 `.srt`。**是 Whisper 自動轉錄**，有錯字；下面引號內的句子是逐字稿原文，只修了明顯的誤聽和標點。**上投影片前請對照影片原音。**
- 說明欄註明：摘要、章節和縮圖是 AI 根據演講內容協助生成的。

#### 一句話主軸

「教育最後不脫三件事情：學會做人、學會生活、學會做事」（引嚴長壽，07:11）→ 到了 AI 時代，**最容易被取代的是「做事」**，所以要用 AI 把省下的時間投資在做人和生活，同時在大學提早練習做事。最後收在：**成為一個有靈魂的超級學習者**。

他用 **NTU 三個字母**串起全場：

| 字母 | 意思 | 學什麼 | 章節 |
|---|---|---|---|
| **N** National | nation 是人的共同認同 → 做人 | 善用 AI 學會做人：AI 省下時間，投資在重要的關係 | 13:44 |
| **T** Taiwan | 跨出去，再回頭認識台灣 → 生活 | 善用 AI 學會生活：用 AI 降低走出去的成本 | 25:46 |
| **U** University | 大學是做中學的地方 → 做事 | 善用 AI 學會做事：問・用・管・造 | 44:23 |

收尾三句（01:12:55）：「善用 AI 學會做人，Be National；善用 AI 學會生活，Think about Taiwan；善用 AI 學會做事，Enjoy your University。」

#### 按章節整理

**① 開場：當工具跑得比人快（03:14–09:01）**
- 03:08「當工具跑得比人快的時候，那我們人的價值是什麼？」
- 07:44「這三件事裡面，在 AI 時代哪一個最可以被取代？……做事這件事情，而且做很複雜的事情，解很難解的數學題，AI 可以做了，那人的價值在哪裡？」
- 08:45 說明這場是「把所有我以前講的東西全部都打掉，從零去想」，目標是「離開之後，對你可能會留一點點東西在心裡」。

**② AI 能力快速進化（09:01–13:44）**
- 09:16「對每一個你有訂閱 Claude、有訂閱 GPT 的人來說，你其實就是口袋裡面有一個超強的資深工程師。」
- 10:11 現場調查用 AI 做過動畫的人（不到 5 個），鼓勵大家一週內試試。他自己跟 Opus 對話不到 30 分鐘，做了一支物理原理動畫短片：第一版是 2D，他說「2D 看了不是很有感覺，可以幫我改成 3D 的嗎？」；貼到 FB、IG、Threads，破百萬觀看。重點「不是說我多厲害，而是請大家要知道，現在的 AI 已經到什麼程度了」。
- 12:14 引 Alexandr Wang：當 **Intelligence 跟 Agency 已經不稀缺**。他自己有 20 個 agent，每天早上幫他整理新聞、提醒事情。
- 13:21「所以當今天 Agency 跟 Intelligence 已經不稀缺的時候，那各位台大人，什麼會讓你跟其他人不一樣？」
- 14:09 從 What 轉到 **Who／How／Where**：「不是 What 的話，那是 Who？我在乎誰？那個對象的需要是什麼？然後 How？我怎麼生活？……最後是 Where？在什麼樣的場域是我真正比較想要去實踐的？」
- 14:47「各位就想像你就是一個 AI 老闆……只要你有想法，就有一群 agent 等著你領導。」
- 15:09 直接講殘酷面：「多數的企業很現實，他會覺得這件事情 AI 就可以做了，為什麼要找一個大學畢業的社會新鮮人來做？……這個殘酷，我覺得不能不去面對它，唯一的方法就是我們超前部署。」

**③ N：善用 AI 深化人際關係（13:44–25:46）**
- 16:12「以前感覺做人跟科技無關，可是當今天科技都講人話的時候，這科技會跟人無關嗎？」
- 故事一：大六在安寧病房寫了一首歌送給病人和家屬，拍成 MV（經病人和家屬同意）。末期病人最重要的兩件事：跟重要他人的關係有沒有和解、心裡的願望有沒有機會實現。
- 17:29「如果再給我一次……我做那些事情的時間大概可以省下 80%，更多的時間是在經營跟深化那些重要的關係。」
- 18:41「這些省下來的時間，可以更多的去投資在只有人跟人互動才可以產生的價值，就是那個做人的部分。」
- 19:07 AI 可以幫見習醫師做情境模擬：請 AI 扮演有問題的病人來練習回應，「即便是這麼人的東西，他就像是模擬面試」。
- 20:15「人還是比較期待從人的身上去感受到這個溫度。」
- 故事二：2012 年醫學系畢業 MV，100 多個同學每個人都入鏡，沒花系上一毛錢；十週年聚餐大家要求再放一次。
- 21:35–22:28 **最有力的反問**：現在有 Suno 可以做幾乎沒有錯誤的歌、Opus 可以做近乎完美的動畫，一支 MV「可以在完全都沒有人的狀況下就做出來」，「但這個做完，跟一個很不完美、音樂也不是專業的人做出來的、拍攝會晃晃的，它的價值差異在哪裡？……我沒有一定的答案，但是我自己覺得是有意義的。」
- 23:06「人的凝聚還是要靠人來做，但是讓 AI 可以加速剪輯的東西、加速分工的東西。」
- 24:42「因為 AI 的 capacity 很大，以前我可能只能 handle 跟三個人五個人的互動，那會不會現在我可以 handle 跟 30 個人 50 個人的互動，然後不會遺漏、不會失禮。」

**④ T：走出臺灣，透過跨文化重新認識自己（25:46–44:23）**（講師指定的 32:54 在這一章）
- 26:13 自承「對台灣是很後知後覺的人」，板橋長大，被同學笑「天龍國人」；大七到台大雲林分院實習，第一次遇到「**1 比 3 看護**」（一個看護顧三個病人，家屬付四成的錢），才知道「原來這是台灣」。
- 29:25 方法是「去開始跨文化，走到不同的地方再回頭更認識自己」。
- 31:09「不要只是做事，去感受一下那個生活是什麼。」
- 32:19「這件事情 AI 沒有辦法代替你跨出去……就算有 AI，你只能跟他說介紹一下美國歷史、文化、飲食，他就圖文照片給你看，但是那不是你生活體驗到的美國。」
- 32:42–33:22（32:54 附近）香港：跟父親去分享信仰，看到在香港能做、在中國不能做的事，進而思考「這個面向的自由度跟台灣有什麼關係」。
- 33:24–35:17 矽谷：拜訪 Sal Khan；感受「敢做 risk taking 的文化，在咖啡廳你就聽得到 pitch」，「原來不是只有台灣這樣做事的方法」。
- 35:22–37:08 東京：日本有全世界最開放的線上高中法規，N 高中一校 3.6 萬人——「如果在一個相對保守的地方開一個比較創新的空間，反而最大的創新會出現在那裡」。
- 37:42 新加坡：由上而下推 AI，跟台灣很不一樣。
- 38:36「待久了，我們通常會看見一個地方的缺點大於優點，因為不舒服的東西比較容易一直讓我覺得很煩，但是舒服的東西會讓我習慣。」直到在矽谷拿到幾千美元的急診帳單、在新加坡發現有些事不能自由討論，才「重新再 appreciate」台灣。
- 39:50「這個事情在越年輕的時候做，機會成本越低。」
- 40:25 AI 讓走出去更容易：先請 AI 做 deep research、想怎麼寫 email 才會被注意，「因為試錯的成本不是太高，你就可以試著踏出去看看」。
- 41:15 **改寫成語**：「我們常說讀萬卷書不如行萬里路，在 AI 的時代我個人的看法是：**善用萬種 AI，去幫助我們行萬里路，去認識萬種人**。」
- 43:38「既然（台灣）是個安全避風港，那是不是可以給我們足夠的勇氣，可以常常出去，反正需要的時候回來，然後再出去。」

**⑤ U：在大學學習做事（44:23–56:44）**
- 44:50「大學跟國小到高中最大的不同，就是各位已經其實是成人了……AI 時代下最稀缺的學習，反而不是那些知識，而是我們剛剛講的做人、我們講的生活。」
- 45:43「以前台灣教改經歷過的是技職體系高教化……**AI 出來絕對是逼大學要做事化**。因為如果只處理知識，there is no too much value。」
- 46:08「企業不是學校，他不會說這件事情 AI 可以做完，然後我找一個都沒有經驗的年輕人來慢慢培養他。在美國已經看到就這樣，台灣因為少子化的關係暫時還沒有那麼激烈，可是不能因為這樣而掉以輕心。」
- 47:09 看過 2000 份以上履歷，均一錄取率不到 5%；一般工作跳太快會扣分，「唯一一個例外，就是你大學實習的時候跳得越多，大家覺得很好……我就覺得他看過夠多，所以他最後決定要來這裡」。
- 48:46 跨領域舉例：經濟系可以做 data scientist、行銷和內容「完全沒有說你一定要是什麼科系背景」；「關鍵就是去做做看，然後善用 AI 做做看」。
- 49:19 引 Sam Altman「大學以後只要兩年」，並表明「這種話我不會覺得認同」，只用來說明：如果大學只教知識，不需要那麼久。
- 49:58–51:18 自己的故事：大學錄教學影片 → 進職場第一年專心錄了 1000 支（「如果現在有 AI 是十倍，一年就可以錄一萬支」）→ YouTube 變成他的履歷，方新舟看到後來找他 →「不管叫放棄或放下醫學的 career，那時候我也沒那麼勇敢，我只是想說試試看半年、試試看一年」。（這是他本人對「棄醫從教」的說法）
- 51:40–55:47 大二創家教班：「家教接到十個，就覺得這個不符合 economy of scale」；牙醫師姚醫師問「你有錢嗎？你有場地嗎？那我投資你」，借診所地下室給他開班。後來在得勝者文教創立初期待了三年。
- 54:33「當你遇到貴人願意給年輕的你一些機會、做事的機會的時候，你一定要珍惜。」
- 56:24「做事的過程當中最終其實也在學做人……最後做人做事是沒有辦法完全分開的。」

**⑥ 案例與問・用・管・造（56:44–01:11:15）**
- 案例一：B04 學長 Ben（台大學生時期在均一當設計實習生，後赴 CMU、Amazon 當設計師）在 Amazon 看到同事被 AI 取代，認為「唯一的解方是透過把人 upskill」，做了 AI 素養平台 **Active AI**，後來整合進均一，在台南、屏東、宜蘭全縣使用。
- 01:00:36 **問・用・管・造**是 Active AI 的四個核心元素：「他其實是全球在談 AI 的學習最通用的框架……只是目前是在國小到高中最通用的框架，但你認真想一想，你平常怎麼跟 AI 互動不也是這樣嗎？」
  - **問**（01:01:06）引簡立峰：「一問一答，你就是把他當 Google 用；十問十答，很厲害；百問百答，你就是專家。因為 AI 你百問他他不會煩。」（**注意：這個版本和本課第 16 頁的「抄襲／學習／創造」版本不同**，見第 4 節）再舉坎城 AI 廣告獎首獎得主：請 AI 給 500 種可能，再慢慢收斂。「現在光是把他問好、問滿，就可以很有價值了。」
  - **用**（01:02:22）請 agent 每天掃新聞和內部資料，依《創意黏力學》的六個元素每天產 5 個貼文選項給他挑。
  - **管**（01:03:12）用一個 AI 管其他 AI：讓 Claude Opus 當正方、GPT 當反方，按正規辯論賽制辯完，再由第三個 AI 當評審、拆出 rubrics。「你可以用魔法勝過魔法，就用 AI 管 AI。」然後「自己有不同的想法，就再跟他去對」。
  - **造**（01:04:20）「你可以造出自己的 agent，造出自己需求的 solution 的一個年代。」
  - 01:04:32 **「所以最後再把 AI 拿掉：問問題的能力、好奇的能力、運用事物的能力、管理的能力跟創造力，不也是 AI 時代下很重要的基本素養嗎？」**
- 案例二：呂浩天，陽明交大生科大一，均一的 Frontier Educational AI Research Engineer，和呂冠緯合寫的 position paper 被 Stanford HAI 接受，主題是 **Cognitive Security（認知安全）**：「已經不是資安，是認知安全，你怎麼保護你的 cognition。」
- 01:07:31「在大學時候如果你可以做事，你會被給予的包容度跟彈性跟一般的正職夥伴其實會是有差的……你越趕在大學做事，你就可以試的東西越多，你試的東西越多，你能力就越強，然後你最後你的選擇又越多。」
- 01:08:22「做事的時候就會去想：為什麼做、為誰做、遇到取捨時怎麼選擇。」
- 01:08:44 對回饋的態度轉變：「以前人家回饋以後很煩……但是現在拜託告訴我多點回饋，收集好請 AI 調就好啦。」
- 01:09:02 引杜威「做中學」：「University 是所有學習階段裡面最成熟的階段，那不就應該是最最最做中學的時機嗎？」
- 01:09:34「做事不等於賺錢……真正高的薪資一定都在你人生更後面階段。薪資未必好，可是你覺得學到東西好多，另外的事情是你旁邊人都好強，這種才是最值得去的地方。」

**⑦ 成為有靈魂的超級學習者（01:11:15–01:16:18）**
- 01:11:32「所以這樣人還剩下什麼呢？……**關係是 AI 沒有辦法取代的。我們自己的身份、價值、認同，不是 AI 幫我們定義的，是我們自己去 figure out，因為意義是要透過你自己去建構的。**」
- 01:12:02 傳承：姚醫師、劉主任、方新舟當初怎麼支持他，現在他試著支持小他 10 歲的 Ben、小他 20 歲的浩天，「去給下一個人一個開始的機會……AI 只是一個工具，他沒有真正在想這件事情」。
- 01:12:38「我今天真的要講的事情是：**成為一個有靈魂的超級學習者**。」
- 01:13:21 留給學生的問題：「你從台大畢業的那一天，你希望從這裡帶走什麼？AI 可以對那件事情幫助什麼，以及 AI 不能幫助什麼，以至於你自己要投入什麼。」
- 01:14:23 自述國中小讀音樂班，MV 裡的音樂都是他做的：「這些東西跟我能賺多少錢一點關係都沒有，可是它是我的生活。」（後來變成均一的〈科學方法歌〉）
- 01:15:35「會做人、會生活、會做事，真的是可以讓我們的人整個變得更**整全**。」

**⑧ 問答（01:16:18–結束）**
- Q：人文社科學生會不會最先被淘汰？（01:17:45）
  - 「我覺得完全不會，而且說不定以後這個比科技人還更搶手。」舉 NVIDIA 在台灣徵地緣政治與公共事務專家。
  - 01:18:20「除非你今天人文社科只是在做分析。如果你是帶著你對人的理解、田野的洞見，而且去跟人互動，然後現在又有 AI……你有 AI 你就自動有工程師、最強的產品經理、動畫師、marketing。」
  - 01:19:02 均一 data team 的 lead 是政大中文系，data and AI team 成員是台大社工、台大經濟。
  - 01:19:52 **「AI 是一個放大器。你對那個東西理解更深，你才可以讓 AI 在那個東西處理得更深。所以一般人寫 AI 文會很有 AI 味，因為他只是給一些簡單的東西。」**
  - 01:20:23「千萬不要被自己的科系的名字給綁住。」自己正在跟 AI 學黎曼流形：「我不懂我就問，不懂再問。」並用 Barbara Oakley《Learning How to Learn》的技巧：「請你用（我懂的）這個領域來比喻，幫助我理解這個。」
- Q（匿名）：AI 會不會加劇階級不平等？會不會剝奪我只想當普通人的權利？（01:22:04）
  - 01:22:20「會。我要直接先這樣講，這樣才不會假裝……**by default 會**。」
  - 用工業革命類比：生產力上升，但前 30–50 年工人工資沒漲，直到英國工廠法和普魯士義務教育出現。「前面是 **by default**，你都不管就會發生；後面是 **by design**，當制度去設計的時候，一些事情可以改變。」
  - 01:25:06「如果什麼都不做……貧富差距會拉大，K 型經濟。可是只要有能力、有行動力的年輕人、有資源的企業家，以及願意突破的政府單位，by design，我們可以讓 AI 對社會變得更好。」
- Q：大學要多做事，從哪裡開始？還是先做就對了？（01:26:35）
  - 引黃仁勳對德國的「I think you guys overthink. Just do it.」，但補充「不代表無腦就去做」。
  - 01:28:20 只有兩種事不適合「先做就對了」：作奸犯科，以及「會讓你賠上你還不回來的代價，不管是金錢、生命，或者是重要的他人關係」。
  - 01:29:00「你最想要解決什麼問題，你對什麼東西有感……如果沒有那個 NPO，可能你就是要去創那個 NPO 的人。」

### 4b.2 其他場合的說法

| 說法 | 原話或轉述 | 場合與日期 | 來源 |
|---|---|---|---|
| 「問・用・管・造」四個層次：問（會問對問題）→ 用（做出數位產品）→ 管（依任務選不同 AI）→ 造（讓 AI 成為你的分身或代理人） | 原話（臺大演講 01:00:36 親口講了問・用・管・造，並說明這是 Active AI 的四個核心元素） | 師大附中演講，均一官網報導 2026-04-14 | https://official.junyiacademy.org/blog/senior_ai_class/ |
| 問法對照：「怎麼考一百分？」vs「請你研究已被報導過、能有效拿到高分的實際案例與具體做法，從國中到大學都整理一遍」 | 原話（演講中的示範） | 同上 | 同上 |
| 「你不需要是資工系的，你只需要開始做。」 | 原話 | 同上 | 同上 |
| 「就算你只是高一，這件事你現在就做得到。」（談自製「AI 呂冠緯」當分身，同事在他不在時跟它討論，**關鍵決策仍由真人確認**） | 原話；分身細節為報導轉述 | 同上 | 同上 |
| 「還好我們遇到了 AI。」（脈絡：人口減少，AI 可以補回產能） | 原話；脈絡為報導轉述 | 同上 | 同上 |
| 各家 AI 的「原生家庭」性格（Google 像學霸、OpenAI 像海盜、Grok 即時有脾氣），會依任務選工具才是管理者 | 轉述 | 同上 | 同上 |
| HSNU 四個提醒：Humility 虛懷若谷／Seeking 持續追求／Niche 找到定位／Understanding 善解人意 | 轉述（報導列出） | 同上 | 同上 |
| Calling vs Cash vs Career：Cash、Career 遇到困難容易放棄，Calling（掛掉又會響起的內心聲音）給人韌性 | 轉述 | 同上 | 同上 |
| 引 Howard Thurman：「不要問世界需要什麼，問什麼能讓你充滿活力地活著，然後就去做——因為世界需要的，是充滿活力地活著的人。」 | 原話（他引用的句子） | 同上 | 同上 |
| 「因為問問題跟問對問題，是學習最有效率的方式。」 | 原話 | 事實查核中心《新聞真假掰》專訪 2025-10-29 | https://tfc-taiwan.org.tw/ai-education-junyi-academy/ |
| 「陪伴的不可取代性極高。」 | 原話 | 同上 | 同上 |
| 「要先給小孩好的品味，譬如吃過比較好的牛排，就很難接受組合肉了。」 | 原話 | 同上 | 同上 |
| 「示範之後，小孩會知道AI是可以互動的，而且很好玩。AI學習的關鍵還是要老師和家長以身作則。」 | 原話 | 同上 | 同上 |
| 「能掌握資源、位處高位都有一定程度幸運，若能透過AI讓所有孩子都能擁有這份幸運，才是教育應有的精神。」 | 原話 | 同上 | 同上 |
| AI 讓提問成本變得很低，應該多問；數位工具是雙面刃；AI 會讓強者更強、造成數位落差 | 轉述 | 同上 | 同上 |
| 「作為一個接受過醫學系基本『證據導向』訓練的教育工作者，我相信 ChatGPT 問世後，教育可以應用的工具層面，未來十年的變化將會遠大於過去一百年的進展。」 | 原話（署名文章） | 〈未來十年，均一的 AI 應用〉，均一官網，約 2023（頁面無日期） | https://official.junyiacademy.org/blog/senior_ai_class/ （同頁後段） |
| 「AI 解放知識教育，並輔助品格教育與專案學習」 | 原話（文章小標） | 同上 | 同上 |

### 4b.3 個人故事（可以理解他的出發點）

- 【事實，報導轉述】在臺大雲林分院當實習醫師時，深夜急診遇到一個小女孩，原以為是病人的女兒，後來才知道是孫女：媽媽 20 歲、外婆 36 歲。他問自己：「如果我是這個小女孩，我可以成為今天的我嗎？」（原話）均一就是這個問題的答案。（師大附中演講報導）
- 【事實，本人署名文章】2011 年底在網路上錄教學短片，被方新舟注意；2013 年初服役期間決定加入誠致；2018 年 1 月成立均一平台教育基金會。（均一官網）
- 注意：「棄醫從教」是媒體標題常見的寫法。他在臺大演講（51:09）的說法是：「不管叫放棄或放下醫學的 career，那時候我也沒那麼勇敢，我只是想說試試看半年、試試看一年。」引用時用他自己的版本比較精確，也更有人味。
- 【事實，臺大演講】安寧病房寫歌、畢業 MV、雲林「1 比 3 看護」、大二創家教班和姚醫師的故事，見 4b.1。

### 4b.4 他的表達方式（給投影片用詞參考）

【詮釋】從臺大演講和上表歸納，不是他自述的方法：

- **一個縮寫串起全場**：NTU = National／Taiwan／University = 做人／生活／做事。結構清楚，聽眾會自己記住。對應到本課：可以用一組好記的字串起四個動作或三個疑問。
- **先現場調查，再給答案**：「國小到高中用過均一的舉手」「用 AI 做過動畫的舉手」「猜我看過幾份履歷」。跟本課的「換你了」頁是同一招。
- **拿自己的作品當證據**：不是說 AI 很強，而是秀自己 30 分鐘做出的破百萬觀看動畫。並且馬上補一句「重點不是我多厲害」。
- **故事都是「人」**：安寧病房的阿姨、100 多個同學的 MV、1 比 3 看護、借地下室的姚醫師、Ben、浩天。**全場幾乎沒有數據頁**，靠人撐起來。
- **拋出問題但承認沒有標準答案**：「它的價值差異在哪裡？我沒有一定的答案，但是我自己覺得是有意義的。」先開放，再表態。
- **直接面對殘酷**：「這個殘酷，我覺得不能不去面對它」「會。我要直接先這樣講，這樣才不會假裝」。先承認，再給出路（by default → by design）。
- **改寫老話**：「讀萬卷書不如行萬里路」→「善用萬種 AI，去幫助我們行萬里路，去認識萬種人」。
- **對比句**：What → Who／How／Where；by default vs by design；省下的時間 → 投資在人。
- **兩種問法並排對照**，讓學生自己看出差別（「怎麼考一百分？」vs 具體的研究型提問）。
- **對學生說「你現在就做得到」**：短句、動詞開頭、降低門檻。
- **用一個人、一個問題當起點**（雲林夜班的小女孩），而不是用數據開場。
- **生活化比喻**：牛排 vs 組合肉（品味）、AI 的「原生家庭」（模型性格）。
- **價值詞**：陪伴、幸運、教育公平、終身學習者、Calling。
- 中英混用的框架縮寫（HSNU、Cash/Career/Calling），方便記憶。

### 4b.5 跟本課的對照

| 他的觀點 | 本課對應 | 張力或可以討論的地方 |
|---|---|---|
| 問・用・管・造 | 拆解 → 對話 → 修改 → 存下來；「存下來（Skill）」是「造」的起點 | 兩者都把**最後的判斷留給人**（他的分身仍由真人確認關鍵決策），呼應 Q2 |
| 問對問題是最有效率的學習 | 共識三「出題」；簡立峰「十問十答叫學習」 | 【詮釋】Anthropic RCT（第 1 節共識一）：全權委派的人學得最差，會追問理解的人學得好。**問題本身不夠，問完要自己想** |
| 品味（牛排 vs 組合肉） | Q2 的 80%「決定剪什麼」、退件三段式 | 【詮釋】品味從大量看好東西、自己做、被退件中長出來。一開始就交給 AI，品味怎麼長？可接共識二 think first |
| AI 讓強者更強；讓所有孩子擁有幸運 | 104「62% 不限科系」 | 【詮釋】上了課的人更強，沒上的人更遠？可以反問學生：你學會之後能幫誰 |
| Calling；Thurman 的引言 | 收尾 Q4（v0.3 新增） | 【詮釋】工具跑得比人快時，人剩下的是「為什麼跑」 |
| 做人／生活／做事，AI 最容易取代「做事」 | 本課整天都在教「做事」（網站、短片、Skill） | 【詮釋】**這是本課最需要正視的張力**：我們教的正是最容易被取代的那一塊。可以這樣回應：本課教的不是做事本身，而是「指揮 AI 做事」的判斷（Q2），並用他的話把省下來的時間指回做人和生活 |
| 「AI 是一個放大器，你理解更深，AI 才處理得更深」（01:19:52） | Q1「差別在你怎麼交代」；X+AI（共識五） | 【詮釋】幾乎是 Q1 的答案。也能接 62% 不限科系：文科生的文字素養，是讓 AI「沒有 AI 味」的關鍵 |
| 簡立峰引言版本：「一問一答當 Google 用，十問十答很厲害，百問百答你就是專家」（01:01:11） | 第 16 頁用的是「抄襲／學習／創造」版本 | 【詮釋】兩個版本流傳。投影片要選一個並標明出處，不要混用 |
| 用 AI 管 AI（正反方辯論 + AI 評審），之後「自己有不同的想法，再跟他去對」 | 迭代修正、退件三段式 | 【詮釋】很好的進階示範。但重點在最後那一步：**人還是要自己想，再跟 AI 對** |
| 「以前回饋很煩，現在拜託多點回饋，收集好請 AI 調就好」 | 退件三段式 | 【詮釋】可以反問學生：回饋交給 AI 調，那「判斷哪個回饋該聽」是誰的事？ |
| 省下 80% 時間 → 投資在只有人跟人才能產生的價值 | 剪片「剪接 20%／判斷 80%」 | 【詮釋】兩個 80% 可以並排：AI 拿走的是操作，人留下的是判斷和關係 |
| 人文社科「完全不會被淘汰」，前提是「不只是在做分析」 | 混合科系的學生；62% 不限科系 | 【詮釋】直接回應文科生的焦慮，是很好的開場安撫或收尾鼓勵 |
| AI 加劇不平等：「by default 會」，by design 可以改變 | 第 2 節分歧；共識七「自己負責」 | 【詮釋】適合放在反思段：不假裝 AI 只有好處。可以問學生：「你學會之後，你的 by design 是什麼？」 |
| 「意義是要透過你自己去建構的」「成為有靈魂的超級學習者」 | 講師希望課程「有靈魂」 | 【詮釋】可以當 v0.3 的收尾，但要接講師自己的版本，不要只引用他 |
| 唯二不該「先做就對了」的事：作奸犯科，以及賠上還不回來的代價 | 第 5.3–5.4 節 Skill 安全、TED 授權 | 【詮釋】可以當「AI 協作守則」的簡化版：大膽試，但守兩條底線 |

---

## 5. 工具與 Skill 生態現況（2026 年底）

### 5.1 學生可以用的 coding agent

| 工具 | 學生費用 | 狀態 | 來源 |
|---|---|---|---|
| Google Antigravity（IDE＋CLI） | $0 個人方案，每週更新「meaningful quota」，**實際額度沒有公開** | 支援 Agent Skills，有圖形介面，對非資訊背景學生比較友善 | https://antigravity.google/docs/plans |
| OpenAI Codex | ChatGPT Free／Go 只能用桌面 app，標註「subject to rollout」，額度沒有公開。CLI 要 Plus（$20） | 支援 SKILL.md，適合當備案 | https://learn.chatgpt.com/docs/pricing |
| Claude Code | Free 方案不含 Claude Code，從 Pro（$20/月）開始。Education 方案只賣給機構 | 適合講者 demo。claude.ai Free 可以上傳 Skill，當作零安裝的備案 | https://claude.com/pricing |
| GitHub Copilot Student | 每月 200 AI Credits，只能用 Auto 模式 | 認證要等好幾天，不適合當天才申請 | https://github.com/orgs/community/discussions/189268 |
| Gemini CLI（消費者免費方案） | **2026-06-18 已經停止** | 從簡報和教材中拿掉 | https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/ |
| Cursor 學生免費一年 | 學生頁面已不再提這個方案 | 視為已結束 | https://claude.com/pricing（Cursor 結束日期見第 7 節） |

### 5.2 Skill 去哪裡找

- **官方 anthropics/skills**：包含 frontend-design、skill-creator、docx/pdf/pptx/xlsx 等，大多是 Apache 2.0。README 註明是 demonstration and educational purposes。https://github.com/anthropics/skills
- **skills.sh（Vercel 目錄）**：用 `npx skills add <owner/repo>` 安裝，支援約 20 種 agent。有「Security audits」區，但沒有說明稽核內容。https://skills.sh
- **obra/superpowers**：最熱門的社群套件，內含 brainstorming、TDD、worktree 等流程。【詮釋】適合 demo「專家流程封裝起來長什麼樣子」，但不要讓非資訊背景的學生安裝，太重了。https://github.com/obra/superpowers
- **SKILL.md 的格式**：description 決定何時觸發，建議內容在 500 行以內。`allowed-tools` 可以跳過權限確認，`!command` 會在你的電腦上執行指令。https://code.claude.com/docs/en/skills
- **台灣社群與免費課程**：claude.tw 有舉辦校園活動；Anthropic Academy 有免費的「Introduction to Agent Skills」。https://claude.tw/ 、https://www.coursera.org/learn/introduction-to-agent-skills
- **數位時代的建議**：一次挑 5–8 個 Skill 就好，太多會互相搶觸發。https://www.bnext.com.tw/article/91307/anthropic-17-claude-skills-

### 5.3 為什麼一定要教審查

- 【事實】Snyk 掃描了 ClawHub 和 skills.sh 上的 3,984 個 Skill：36.82% 至少有一個安全缺陷，76 個確認是惡意的。Snyk 本身就在賣這類掃描器。https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/
- 【事實】CSA 記錄了 ClawHavoc 攻擊：2026 年 2–5 月間惡意 Skill 增加到 1,184 個，部分能躲過掃描器。https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-skill-supply-chain-attacks-20260624-csa/
- 【事實】Anthropic 自己也提醒「stick to trusted sources」。https://claude.com/blog/skills

### 5.4 安裝 Skill 前的檢查清單

整理自 CSA、Claude Code docs、Snyk：

1. **是誰發布的？** 要是真正的官方或組織帳號（anthropics、heygen-com、remotion-dev、vercel-labs），不是長得很像的仿冒帳號。
2. **把整份 SKILL.md 讀過一遍。** 有沒有「先安裝／下載／執行」「ignore previous」這類字眼？
3. **打開 scripts/ 資料夾。** 只要看到 curl/wget、base64、有密碼的壓縮檔、或會讀取 .env、~/.ssh、瀏覽器資料，就不要裝。
4. **檢查 frontmatter。** 有沒有 `allowed-tools`，或會自動執行的 `!command`？
5. **描述是不是好到不像真的？**
6. **先在空的練習資料夾試用。** 資料夾裡不要放個人檔案或金鑰，觀察它要求哪些權限。
7. **星數和安裝數只代表熱門，不代表安全。** 掃描沒問題也不等於安全。
8. **更新之後要再檢查一次**，可以的話鎖定版本。

### 5.5 剪影片的可行路線

| 路線 | 做法 | 適合用來 | 來源 |
|---|---|---|---|
| video-use | 先轉成逐字稿，讓 LLM 讀文字摘要，再用 ffmpeg 剪接、上色、燒字幕。需要 Python、ffmpeg 和 ElevenLabs API key | **講者 demo**。最能展示「agent 是把影片變成文字來處理」 | https://github.com/browser-use/video-use |
| HyperFrames／Remotion（影片即程式碼） | 用 HTML 或 React 做 15–30 秒的動畫片頭或說明卡，不需要實拍素材，也不需要 API key | **學生 45 分鐘實作**。可以延用網站那一段學到的東西 | https://www.heygen.com/docs/hyperframes-overview |
| 預先準備好的 ffmpeg 剪接＋字幕任務 | 講者先準備好 30 秒素材和環境 | 學生實作的備案 | 【詮釋】參考上面幾項的風險推論 |

【詮釋】講者不擅長影像也沒關係。影片段的重點是同一套流程換到另一個領域也能用，不是剪輯美學。

---

## 6. 一日工作坊的設計慣例

### 6.1 時間配比

- 【事實】Vista Cheng 的 120 分鐘校園講座：概念約 70%，實作約 30%，其中動手做網站 30 分鐘。https://slides.vista.tw/campus-ai-agent-2026/
- 【事實】DeepLearning.AI 的課約 1–1.5 小時，用同一套迭代流程做好幾個小 app。https://www.deeplearning.ai/short-courses/build-with-andrew/
- 【事實】成大和陽明交大的兩日營隊（15–19 歲）：一早先設定工具，第二天做開發、互測、發表。https://ai4kids.ai/en/pages/generative-ai-creative-development-workshop
- 【詮釋】6 小時建議約 35% 講、65% 做。趨勢段控制在 45–60 分鐘，並且要有互動，例如請學生把最近 3–5 次 AI 對話放進「Direct/Collaborative」2×2 格子裡（依據 https://www.anthropic.com/news/anthropic-education-report-how-university-students-use-claude）。

### 6.2 Aha 時刻

1. **倒金字塔自我對照。** 學生的 AI 對話裡，AI 在做 Creating（39.8%）和 Analyzing（30.2%）這些高階工作，Remembering 只有 1.8%。https://www.anthropic.com/research/anthropic-education-report-how-university-students-use-claude
2. **同一個 one-shot prompt，裝 frontend-design 前後的對比。** 這個 Skill 會叫 agent 避開 Inter/Roboto 字體和紫色漸層之類的陳腔濫調。https://github.com/anthropics/skills
   - 也可以引用 Ng 說的，一次叫 AI 做完全部「usually does not work」。https://www.deeplearning.ai/short-courses/build-with-andrew/
3. **重複的痛苦，然後寫成 Skill。** 先讓學生第三次要求同一種風格，再用 skill-creator 把剛剛的對話整理成 SKILL.md。Anthropic 的說法是「stop repeating yourself, teach Claude once」。https://www.coursera.org/learn/introduction-to-agent-skills
4. **RCT 六種使用模式的自我分類。** 同一個工具，用法不同，結果是 50% 對 67%。https://www.anthropic.com/research/AI-assistance-coding-skills

### 6.3 學生可以帶走的東西

- 一份自己寫的 SKILL.md，例如家教模式或自己的工作流程。【詮釋】
- 一頁「我的 AI 協作守則」。來源：Coursera AI Fluency for Students 的「personal AI collaboration policy」。https://www.coursera.org/learn/ai-fluency-for-students
- 一個已經部署的網頁，可以當作品集或學習歷程。參考：https://ai4kids.ai/en/pages/generative-ai-creative-development-workshop
- 安全卡：Willison 的新手清單、5.4 的 Skill 檢查清單、AI 使用揭露範本、「先查課程規範」。https://simonwillison.net/2025/Mar/19/vibe-coding/ 、https://ethics.moe.edu.tw/packagepost/detail/5/
- 延伸學習：李宏毅的生成式 AI 課（目標受眾就是初學者）https://speech.ee.ntu.edu.tw/~hylee/GenAI-ML/2025-fall.php ，以及 Anthropic Academy 的免費課程。

### 6.4 常見翻車與對策

| 翻車 | 對策 | 依據 |
|---|---|---|
| 環境設定卡關：Windows 的 Node/PATH、需要付費帳號、校園網路 | 事先寄預習清單，早上第一件事先處理設定，準備圖形介面的備案路線 | https://ai4kids.ai/en/pages/generative-ai-creative-development-workshop |
| 30–40 人同時把免費額度用完 | 用免費帳號跑一次彩排；準備兩人一組或 claude.ai 上傳 Skill 的備案 | https://antigravity.google/docs/plans |
| 剪影片太脆弱（檔案大、算圖時間長、編碼器出錯） | 講者 demo 加上「影片即程式碼」的實作 | https://github.com/browser-use/video-use |
| prompt 太模糊（「要好看一點」）、一直卡在同一個 bug | 描述「看到什麼」和「預期什麼」，一次只改一個地方，連續 3 輪失敗就重來 | https://slides.vista.tw/campus-ai-agent-2026/ |
| 成品很漂亮就停止判斷 | 安排強制的挑毛病檢查點 | https://academy.claude.com/tutorials/the-ai-fluency-index |
| 態度段太說教 | 從學生自己踩到的錯誤裡帶出來 | 【詮釋】 |
| 強弱學生差距拉大 | 跨科系配對，把後設認知步驟講清楚 | https://arxiv.org/abs/2405.17739 |
| 從社群隨手裝 Skill | 先教 5.4 的檢查清單，再介紹 Skill 市集 | https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/ |
| 讓 agent 碰密碼或學校系統 | 明文禁止 | https://slides.vista.tw/campus-ai-agent-2026/ |
| 跟市場同質化 | 台灣的課程大多很少教驗證和 AI 的限制 | https://yojuhsu.com/blog/vibe-coding-course-map |

---

## 7. 未能驗證或可能過時的說法

**名人言論**
- Mollick《Co-Intelligence》四條規則的確切措辭，只看過 Wharton 等二手摘要。他建議「用滿 10 小時」的原話也只在二手來源看過。
- Karpathy 在 2026 年提出的「agentic engineering」說法，只出現在二手部落格，其中幾個跟賣課的人有關。另外，Karpathy 演講的內容是透過 Latent Space 的筆記確認的，沒有看原始影片。
- 報導引述 Andrew Ng 說過「Don't code by hand」，措辭沒有驗證。
- 李宏毅在 OpenClaw 講座提醒在安全環境跑 agent、不要給密碼。來源（知乎）打不開，只能當轉述。
- 唐鳳給台灣學生的直接建議：沒有找到。
- 簡立峰在天下 cw.com.tw/article/5139859、Cheers、親子天下的內容：都打不開（403）。104 的 2026-02 文章裡，大部分引語可能是作者整理的。

**研究與框架**
- Agent Skills 研究中的數字：arXiv 2602.06547、2601.10338、2605.28588（4.2 萬個 Skill、26.1%、157 個惡意、一名攻擊者占 54.1%、2026-02 針對 Claude Code 的攻擊），都只看過摘要。
- 「Think First, ChatGPT Later」（Springer, 2026）的作者和數字都沒有確認。
- Fan 等人、Lehmann 等人（https://arxiv.org/abs/2409.09047 ）、Prather 等人（樣本是 31 還是 21 人有出入）、Gerlich（已在 2025-09 發布更正）、Doshi & Hauser、Ironies of GenAI：都只到摘要層級。
- Bastani 研究的數字，部分來自 Wharton Knowledge 和搜尋片段，沒有開 PNAS 全文。
- METR 2026 更新的具體數字：各部落格流傳的版本無法在 METR 頁面上確認。METR 2025 RCT 的頁面也沒有親自打開。
- OECD Digital Education Outlook 2026 的內容和發布日期：頁面上有 2025-09 和 2026-01 兩種日期。
- UNESCO 學生 AI 能力框架的 12 項能力細節：沒有打開完整 PDF，URL 的 ID 是推斷的。
- OECD/EC AILit 四個領域的名稱（第四個是 Designing AI 還是 Shape AI）和正式發布日期：來源互相衝突。
- Stanford CS146S 的主題清單：來自二手部落格。
- HKU、NTU（新加坡）、NUS 的必修 AI 素養課：只看過搜尋摘要。
- UFPE 一日黑客松研究：全文 403，只看過摘要。
- 部落格流傳的「Stanford 55% faster / 20% lower comprehension」：**找不到任何一手來源，不要使用。**

**數據**
- TWNIC 報告中 18–29 歲的生成式 AI 使用率 79.33%：沒有在 PDF 中確認（43.19% 的總體數字可以引用：https://report.twnic.tw/2025/en/assets/download/TWNIC_TaiwanInternetReport_2025_CH_all.pdf ）。
- udn 學生調查 96.5%：方便樣本 n=167，不具代表性。https://topic.udn.com/newstopic/2025edu_AI/203

**產品與方案**
- Agent Skills 在 2025-12 成為開放標準、哪些平台採用：一份來源只看過搜尋片段（後來的 AAIF 捐贈已確認）。
- Anthropic Growth Marketing 案例：從 30 分鐘縮到 30 秒是廠商自陳的數字。
- Cowork 的平台和方案支援：2026 年期間一直在變。
- Google AI Plus 台灣學生 12 個月免費：須在 2026-12-31 前兌換、會自動續約約 NT$165/月、年齡限制說法不一。只有二手來源，**工作坊前請到 Google 官方頁面確認**。
- Codex for Students 只限美加地區：第三方說法，沒有在 OpenAI 官方確認。
- Copilot Student 新註冊在 2026-04-20 暫停：第三方說法，官方公告沒有提到。
- Cursor 學生免費一年在 2026-06-25 結束：二手來源。
- 社群目錄上的安裝數：差異很大，沒有驗證。skills.sh 的「Security audits」查什麼也不明。
- Remotion 用於組織時的授權條款：沒有驗證。

**呂冠緯（第 4b 節）**
- 「AI不會取代願意學習的人；AI會放大願意負責的人。如果你只把AI當成捷徑，它可能會讓你變得更淺；但如果你把AI當成槓桿，它會讓你的學習更快、視野更廣、行動更有力量。」：只在搜尋摘要看到，疑似出自天下雜誌 https://www.cw.com.tw/article/5141577 ，原文 403 讀不到。**上台前必須打開原文核對。**已驗證的替代句是臺大演講 01:19:52 的「AI 是一個放大器，你對那個東西理解更深，你才可以讓 AI 在那個東西處理得更深」。
- 臺大演講逐字稿是 Whisper 自動轉錄：引號內的句子已修正明顯的錯字，但**措辭可能和原音有細微差異**。人名可能有誤聽，例如「Ben」的中文姓名、北一女校長的名字，還有 01:03 那個「可以同時管 GPT 跟 Claude」的工具名稱。
- 「智育的問題，真的百分之九十可以切給 AI」：只在搜尋摘要看到，出處不明。
- 2024 畢業典禮致詞「對於有心學習的人，這是最好的時代」：TechOrange 標題，原文 403 讀不到。https://techorange.com/2024/06/19/ray-lu-commencement-address-2024/

**台灣在地**
- 各校 AI 指引的具體條文：二手來源，而且常常更新，請學生查自己學校的最新版。
- 教育部統一的大學 AI 指引：沒有找到。
- 台灣學生在 Threads 和小紅書上實際流行哪些 Skill 套件、追哪些 KOL：**無法驗證**，講者需要自己蒐集實例。

**時效提醒**
所有免費方案和學生方案在 2025–2026 年都改過好幾次。**工作坊前一週要逐一重新確認。**