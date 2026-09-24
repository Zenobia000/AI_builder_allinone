# 工具鏈決策書

> 🗂️ **歷史文件（2026-09-15）。** 本文記錄當時的評估與待決事項，其中多數已經處理或定案：
> Day1 定案 DeepSeek Harness（目錄與格式已從原始碼驗證）、Day2 改用 SDD repo 並規劃為兩版擇一。
> **現行規劃請看 `two_track_plan.md`。**


> 回應 `curriculum_review.md` 的 P0-1 ~ P0-4，並給出 SDD repo 的具體使用方式
> 查證日期：2026-09-15（實際 clone 各分支逐檔確認）

---

## 一、金鑰：全班共用一組，OK 嗎？

**短答：能跑，但不建議全班只有一把。最少切成「一桌一把」（5-6 把）。**

### 為什麼不建議只有一把

| # | 風險 | 具體會發生什麼 |
|---|------|--------------|
| 1 | **併發撞牆（最現實）** | Day1 U2 實作 45 分鐘，30 人同時迭代提示詞打同一把 key → 觸發 rate limit（429）。**症狀不是「壞掉」，是「有時候回應、有時候卡住」** —— 這種間歇性故障最難現場排除，助教會被叫爆 |
| 2 | **無法歸因** | 一個學生的 Agent 進入失控迴圈（U4/U5 很容易發生），一個人就能把全班額度燒光。**而你不知道是誰**，因為所有請求長得一樣 |
| 3 | **撤銷是全有全無** | 一人把 key 貼到公開 repo → 只能整把作廢 → **全班當場停課**。這在 30 人的課堂上不是假設，是遲早 |
| 4 | **教學上自打嘴巴** ⚠️ | U1b 剛講完三條紅線、Day1 教案反覆講「金鑰不外流、不進版控」，然後發一把全班共用的 key。學生實際學到的是**「key 是可以共用的」** —— 這是錯誤示範 |
| 5 | **課後回收失去彈性** | 若決定延長給認真的學生（見 `README.md` D-1），共用 key 沒辦法只留一部分 |

### 建議做法：分桌配發

**目標不是「每人一把」（管理成本太高），是「炸掉的時候只炸一桌」。**

```
30 人 / 5 位助教 → 5 桌，每桌 6 人 → 5 把金鑰 + 2 把備用
```

| 做法 | 說明 |
|------|------|
| **一桌一把** | 助教 = 那把 key 的負責人。出事助教當場換備用 key，只影響 6 個人 |
| **每把設硬性上限** | DeepSeek / OpenRouter 都支援 per-key hard cap。建議每把設一個你能接受燒掉的數字，**燒光就燒光，不會爆預算** |
| **備用 2 把** | 撞限流或疑似外流時，助教直接換發 |
| **用 OpenRouter 的話** | 它支援用 provisioning key **程式化生成 N 把 sub-key**，每把獨立設 limit、獨立撤銷。要做到「每人一把」的話這是最省事的路 |

### 開課前一定要做的一件事

**模擬併發測試**（30 分鐘，決定當天順不順）：

```bash
# 用同一把 key 併發打 30 個請求，看有沒有 429 / 排隊
for i in $(seq 1 30); do
  curl -s -o /dev/null -w "%{http_code}\n" \
    -H "Authorization: Bearer $KEY" \
    -H "Content-Type: application/json" \
    -d '{"model":"<model>","messages":[{"role":"user","content":"hi"}]}' \
    <API_ENDPOINT> &
done; wait
```

全部回 200 → 一把可能撐得住，仍建議分桌。
出現 429 → **一把絕對不夠**，照分桌方案做。

### 一定要跟學生講的一句話

> 「這把 key 是你們這一桌共用的，有用量上限。
> 它外流，**是你們這一桌六個人一起停課**，不是我扣你分數。」

**把共用的後果講成連坐**，比講「請勿外流」有效十倍。而且這剛好呼應 U1b 的紅線教學。

---

## 二、P0-2｜DeepSeek Harness 怎麼辦

### 現況（實查）

- 官方自述 **developer preview**，架構是 Cordis 的 "everything-is-a-plugin"
- 啟動：`npx @deepseek-ai/dsh web` → Web UI 在 `localhost:3080`
- **倉庫說明沒有寫：插件目錄路徑、插件檔案格式、API 金鑰設定位置**
- 而這三件事正好是 U2 / U3 全程依賴的東西

### 建議：三選一，但先跑一次驗證再決定

**開課前 21 天，用一台乾淨的 Windows 機器跑這三題。三題全過才走方案 C。**

```
□ 驗證 1：插件目錄在哪？把一個 .md 丟進去，它會被載入嗎？
□ 驗證 2：插件檔案是 Markdown + frontmatter，還是要寫 JS/TS？
□ 驗證 3：講師 API key 怎麼填？能不能填非 DeepSeek 的 endpoint？
```

| 方案 | 做法 | 適用 |
|------|------|------|
| **A（推薦）** | **Day1 上午改用 Claude Code CLI**，dsh 降為「課後延伸 / 挑戰軌」 | 三題任一題沒過 |
| **B（折衷）** | 主場用 Claude Code，**dsh 當 U1 的對照 Demo**（講師操作，5 分鐘，展示「同一組概念換一個載體」） | 想保留 dsh 的曝光度 |
| **C（原案）** | 維持 dsh 當上午主場 | **三題全過，且完成離線包** |

### 方案 A 為什麼值得認真考慮

不只是「比較穩」，它同時解掉三個問題：

1. **P0-3 自動消失** —— Skill 格式從頭到尾都是 `.claude/skills/<name>/SKILL.md`，「同一個檔案搬三次」變成真的（見下一節）
2. **少一個工具** —— 兩天要碰的工具從 13+ 降到 6 個左右
3. **Day2 不用重新教介面** —— U8 從「認識新工具」變成「同一個工具，換個用法」

**代價：** 學生第一天早上就要碰終端機。
**但這其實不是新增的代價** —— 原教案 Day2 U11 本來就要用 CLI，只是把「碰終端機的恐懼」提前到第一天處理掉。而 `Lesson 1.pdf` 的 **Don't Panic #1「黑框框不可怕」** 正好就是為這件事準備的（已排進 Day1 投影片第 6 頁）。

### 如果走方案 C，必做

- **離線包**：課前把 npm 快取打包成 zip，用隨身碟或區網共享。**不要讓 30 台機器同時走學校對外網路 `npx`**
- **B4 步驟卡**：驗證 1-3 的結果直接拍成截圖流程卡
- **全篇改名**：教案目前寫「DeepSeeker harness」，正確是 **DeepSeek Harness**（指令 `dsh`）

---

## 三、P0-3｜Skill 格式：「搬三次」會不會斷

### 實查結果

| 系統 | Skill 格式 | 相容性 |
|------|-----------|--------|
| **Claude Code** | `.claude/skills/<name>/SKILL.md`，YAML frontmatter（`name` / `description` / `disable-model-invocation` / `user-invocable`） | ✅ 基準 |
| **Hermes Agent** | 相容 **agentskills.io** 開放標準 = Markdown + frontmatter | ✅ 與 Claude Code 同源 |
| **Antigravity** | `.agents/skills/<name>/SKILL.md` —— **與 Claude Code 結構完全平行**（SDD repo 的 `antigravity` 分支就是 `claude` 分支的鏡像版） | ✅ 路徑不同，格式相同 |
| **DeepSeek Harness** | Cordis plugin，**格式未知** | ❓ 唯一斷點 |

### 結論

**Hermes ↔ Claude Code ↔ Antigravity 三者的 Skill 是通的。斷點只有 dsh 一個。**

所以 P0-3 的答案完全取決於 P0-2：

- 走**方案 A / B** → 敘事線變成「**同一個檔案，三個地方，原封不動**」，比原本設計更強
- 走**方案 C** → 必須先驗證 dsh 的格式；若不同，`B8-2` 素材要寫**格式轉換步驟**，U4 的實作時間要再加 10 分鐘

### 附帶好處：三條紅線的程式化版本

SDD repo 的 `claude` 分支 `.claude/settings.json` 長這樣：

```json
"permissions": {
  "deny": ["Read(./.env)", "Read(./**/*.pem)", "Read(./**/id_rsa*)", "Read(./secrets/**)"]
},
"hooks": {
  "PreToolUse": [
    { "matcher": "Bash",        "command": "guard-bash.py",  "statusMessage": "檢查不可逆指令" },
    { "matcher": "Edit|Write",  "command": "guard-write.py", "statusMessage": "檢查敏感資料" }
  ]
}
```

**這就是 U1b 三條紅線的機器版：**

| U1b 紅線 | 對應的機制 |
|---------|-----------|
| ① 不可逆的事不無條件交出去 | `guard-bash.py`（PreToolUse 攔截 Bash） |
| ② 權限收斂 | `settings.json` 的 `deny` 清單 |
| ③ 產出一定要驗收 | `guard-write.py` + `.githooks/pre-commit`（擋憑證進版控） |

> **強烈建議：Day2 U8 花 3 分鐘打開這個檔案給學生看。**
> 「昨天我在白板上寫了三條紅線。今天我讓你看，這三條紅線怎麼變成**電腦會自己執行的規則**。
> 提示詞是建議，**hook 才是防線**。」
>
> 這一段會讓 Day1 的道德訓話變成 Day2 的工程實作，是兩天之間最強的一個扣環。

---

## 四、P0-4｜Hermes Agent 怎麼調

### 好消息（實查）

- Windows 有**原生一鍵安裝**，自帶 Python 3.11 / Node / ripgrep / ffmpeg / 可攜 Git Bash，**不需要管理員權限** → 學校鎖權限的筆電也裝得起來
- `hermes setup` 是互動式精靈
- **cc-switch 明確支援 Hermes** → 金鑰設定可以一鍵搞定，不用手改設定檔
- Skill 相容 agentskills.io → U2 的檔案可以直接搬

### 壞消息

- 通道（Telegram / Discord）要各自去開發者後台申請 bot token。**30 個大學生 × OAuth 流程 = 助教 1:6 也擋不住**
- 「它自己住在一個地方待命」在本機跑不成立（關機就停）；要真常駐就要 VPS，破壞零花費原則

### 建議調整

**核心原則：把「每人都要做一次」的部分，換成「講師做一次給大家看」。**

| 項目 | 原設計 | 建議 |
|------|--------|------|
| **U4 總時長** | 80 min | **55 min**（省下 25 min 回補給 U2） |
| **基礎軌驗收** | 部署 + 接通對話通道 + 掛 Skill | **本機跑起來 + 終端機 UI 對話成功 + Skill 掛上並觸發成功**（拿掉通道） |
| **訊息通道** | 每人都要接 | **降為挑戰軌 + 課後作業** |
| **「常駐」概念** | 每人部署體會 | **講師現場 Demo 一台** —— 你自己 $5 VPS 上跑一個，當場用手機發訊息給它，全班看它回應 |
| **金鑰設定** | 手改設定檔 | **用 cc-switch 設**（它支援 Hermes），順便重複 Day2 會用的工具 |

### 為什麼 Demo 比每人做一次更好

「常駐」是一個**概念**，不是一個技能。學生需要的是**看到它**，不是**做出它**。

而且講師拿手機當場發訊息、全班看著螢幕上跳出回應 —— 這個畫面的教學效果，遠大於 30 個人各自對著 BotFather 的 API token 發呆 25 分鐘。

> **講師台詞：**
> 「我現在把筆電闔上。……它還在。
> 我用手機問它一個問題。……它回我了。
> **這就是早上的工具跟下午的代理，中間那道門。**
> 你們今天做到本機跑通就夠了，接通道的步驟卡在講義最後一頁，回家自己玩。」

---

## 五、SDD repo：用哪個分支、用哪些東西

### 分支全貌（實查 7 個分支）

| 分支 | 檔案數 | 是什麼 | 課程用途 |
|------|--------|--------|---------|
| `main` | 2 | 只有導覽頁，**沒有教材** | ⚠️ clone 完一定要 `git switch`，否則拿到空工作區 |
| **`sdd-lite`** | 39 | **零程式的需求定義課**，8 站 + 講師手冊 + SubTrim 範例 | ✅ **Day2 基礎軌主線** |
| **`claude`** | 80 | Claude Code 兩冊課 + 完整 `.claude/` harness（30 個 skill，**已繁體化**） | ✅ **Day2 挑戰軌 + 全班的 harness 範例** |
| `antigravity` | 86 | `claude` 分支的鏡像（`.agents/` 取代 `.claude/`） | ⭕ 只有選 Antigravity 當 IDE 時才用 |
| `progressive-sdd` | 87 | 進階工程實務（compass / test-blueprint / uat-cases / writing-hooks…） | 📚 課後路線圖，**課堂不用** |
| `demo` / `archive/*` | — | 開發用 | ❌ 不用 |

---

### 5-1｜Day2 基礎軌 → `sdd-lite` ★ 主推

```bash
git clone https://github.com/Zenobia000/SDD-agent-coding-beginner.git
cd SDD-agent-coding-beginner
git switch sdd-lite
```

**為什麼它是完美的一塊拼圖：**

- 定位就是「**在你按下 Generate 之前，腦袋裡該先發生什麼事**」—— 這正是 Day2 上午
- **不用裝任何東西、不用會 git、不用開終端機** —— 零程式基礎的學生可以只讀 GitHub 網頁
- 它**自帶一份講師手冊**（`curriculum/README.md`，184 行），裡面有 6 小時的排法、巡場問題、不該給學生的三種答案

**要用的檔案：**

| 檔案 | 用在哪 | 怎麼用 |
|------|--------|--------|
| `DEFINE.md`（1178 行） | **Day2 上午主教材** | 八站，每站都有可直接複製的 prompt + 產出範例 + 通過訊號 |
| `curriculum/README.md` | **講師必讀** | 巡場問題、時間排法 |
| `templates/pain-point-intake.md` | U7 第 1 站 | 現況／期望表 |
| `templates/seed-brief.md` | U7 第 2 站 | 種子簡報（5 欄） |
| `templates/PRD.md` | U7 → `docs/PRD.md` | 取代原 `03_templates/prd_template.md` |
| `templates/SRS.md` | U9 → `docs/spec.md` | 取代原 `03_templates/spec_template.md` |
| `docs/TIERS.md` | U8 第 0 站 | 四級系統，「你在做哪一級」→ 決定要寫多少文件 |
| `docs/NOCODE-LIMITS.md` | U7 產 PRD 時 | no-code MVP 做不完整的六類能力，AI 標記、學生決定 |
| `docs/PLATFORMS.md` | U10 | Lovable / Bolt / Replit / AI Studio 的差異 → **直接解掉「主推平台未定案」這題** |
| `examples/subtrim/` | 全程對照 | 完整五份文件 + 最終 build prompt |

**八站 → 課程單元的對應：**

| sdd-lite 站 | 課程單元 | 時間 |
|---|---|---|
| 第 0 站 你在做哪一級 | U8 尾段 | 10 min |
| **第 1 站 從抱怨到痛點** | **U7 前段** | **20 min** |
| **第 2 站 種子簡報** | **U7 中段** | **10 min** |
| **第 3 站 把痛點逼到具體** | **U7 主軸（拷問）** | **25 min** |
| 第 4 站 PRD | U7 產出 | 10 min |
| 第 5 站 SRS | U9-1 → `docs/spec.md` | 20 min |
| ~~第 6 站 SAD~~ | **砍掉** | — |
| 第 7 站 餵進平台、驗收 | U10 / U11 | 下午全部 |

> ⚠️ **講師手冊自己強調：「這門課的價值，八成在第 1 站到第 3 站。」**
> 而且它警告：「**你和學生都會想快轉前三站**」，因為前三站沒有產出物，第 4 站才有文件可以交。
> **這正是原教案 U7 只給 20 分鐘拷問的那個坑。** 建議照 `curriculum_review.md` P0-5 把拷問加到 30 分鐘。

**兩個要注意的落差：**

1. **sdd-lite 沒有 User Flow**（它走 PRD → SRS → SAD）。教案的 `docs/user_flow.md` 要**保留原本的 Mermaid 做法**，插在第 4 站與第 5 站之間。
2. **SAD（第 6 站）砍掉** —— Day2 下午用 no-code 平台，不需要系統架構文件，講了也用不到。

---

### 5-2｜Day2 挑戰軌 → `claude`（但只取一半）

```bash
git switch claude
git switch -c workshop/<學生名字>
git config core.hooksPath .githooks   # 這行不能省，否則 .githooks/ 完全沒作用
git config core.hooksPath             # 必須印出 .githooks 才算成功
```

**⚠️ 最重要的提醒：這個分支的第二冊（`BUILD.md`）不能整套照用。**

`BUILD.md` 的專案是 **SmartTrip FX** —— Python standard library CLI，`CLAUDE.md` 明寫「**核心產品不接 live LLM、即時匯率 API、資料庫、登入、Web UI 或部署**」。

而 Day2 下午 U10/U11 要做的是**可點擊的原型 + 部署到公開網址**。**兩者直接衝突。**

**所以只取這些：**

| 取什麼 | 用在哪 |
|--------|--------|
| ✅ **整個 `.claude/` harness** | U8 的專案骨架。30 個 skill 已繁體化，**不用再 `npx skills add`** |
| ✅ `.claude/settings.json` + `.claude/hooks/` | U8 的「三條紅線程式化」教學（見第三節） |
| ✅ `.githooks/`（擋憑證、擋 non-fast-forward push） | 呼應金鑰紀律，從口頭提醒升級成硬防線 |
| ✅ `CLAUDE-CODE.md` 第一冊的元件對照表 | U8 講述：CLAUDE.md / Rules / Settings / Skills / Subagents / Hooks / MCP 各負責什麼 |
| ✅ `BUILD.md` **第 1 章**（project contract）+ 需求訪談段 | U8 尾段的「請 AI 讀完 CLAUDE.md 複述這個專案」 |
| ❌ `BUILD.md` 第 2 章以後（SmartTrip FX 本體、TDD、三個 vertical slice） | **課堂不做**，列入課後路線圖 |

---

### 5-3｜🔴 重大發現：`/grill-me` 這個指令不存在於 SDD repo

**教案全篇（syllabus、Day2 教案、day2_skill_pack、投影片大綱）都寫 `/grill-me`。這在兩條路上的結果不一樣：**

| 你走哪條路 | 使用者要打的指令 |
|-----------|---------------|
| `npx skills@latest add mattpocock/skills`（上游原版） | `/grill-me` ✅ 教案寫的是對的 |
| **SDD repo `claude` 分支**（已繁體化的 vendored 版） | **沒有 `/grill-me`** ❌ |

SDD repo `claude` 分支的實際情況：

```yaml
# .claude/skills/grilling/SKILL.md
name: grilling
user-invocable: false      # ← 使用者打不出來！它是給其他 skill 呼叫的訪談基元
```

```yaml
# .claude/skills/grill-with-docs/SKILL.md
name: grill-with-docs
disable-model-invocation: true   # ← 這個才是使用者打的斜線指令
```

**`claude` 分支上可用的斜線指令（實查 11 個）：**

```
/grill-with-docs   ← U7 主軸，取代 /grill-me
/to-spec           ← U7 產出 PRD
/to-tickets        ← U9-1 切模組
/workflow          ← 路由器：「我現在該用哪個？」
/setup-project  /implement  /handoff  /triage  /wayfinder
/create-pull-request  /improve-codebase-architecture
```

**建議：**

1. **統一改用 `/grill-with-docs`** —— 它不只拷問，還會**同步維護 domain glossary 與 ADR**，比 `/grill-me` 更貼近教案想要的「建立共同語彙」那一段。原教案把 `/grill-with-docs` 放在挑戰軌，其實它該是主軸。
2. **`/workflow` 值得教** —— 學生卡住時打 `/workflow`，它會看 repo 現況推薦一條路。這對「不知道下一步該做什麼」的學生非常有用，比助教一個個跑過去有效。
3. **教案、投影片、`day2_skill_pack.md`、C6-2 步驟卡的指令名稱要一起改。**

---

### 5-4｜順帶解掉的三件事

| 原本的問題 | 用 SDD repo 之後 |
|-----------|-----------------|
| **C4「專案模板包」要講師自製** | ✅ 直接用 `claude` 分支的 `.claude/`，省掉整份素材 |
| **U8 是單點故障**（`npx skills add` 裝不起來 → U7 整段做不了） | ✅ **skill 已經在 repo 裡**，clone 下來就有，不需要現場 npx。**單點故障消失** |
| **Day2 主推平台未定案** | ✅ `sdd-lite/docs/PLATFORMS.md` 已經整理好各平台差異，且教材寫成工具無關 |

> **這一條的價值最大：** 原教案 U8 自己承認「本單元成敗押在斜線指令有沒有出來」。
> 改成 clone repo 之後，**這個押注不存在了** —— 學生課前就 clone 好，現場只要開得起來就有 skill。

---

## 六、決策清單（請逐項打勾）

### 立即可決定

- [ ] **金鑰**：改成分桌配發（5 桌 + 2 備用）？還是維持全班一把？→ 第一節
- [ ] **Day2 改用 SDD repo 取代自製模板包**？→ 第五節（**建議：是**）
- [ ] **指令名稱統一改成 `/grill-with-docs`**？→ 5-3
- [ ] **U4 Hermes 驗收降級 + 講師 Demo 常駐**？→ 第四節（**建議：是**）

### 需要先驗證才能決定（依序）

- [ ] **1. dsh 三題驗證**（插件目錄 / 檔案格式 / 金鑰設定）→ 決定 P0-2 走 A/B/C
- [ ] **2. 金鑰併發測試**（30 併發會不會 429）→ 決定金鑰要切幾把
- [ ] **3. 一組金鑰能否同時餵 dsh + Hermes + Claude Code**（走 cc-switch）→ 決定「零花費」是否成立
- [ ] **4. `/grill-with-docs` 完整跑一輪**，記錄題數與耗時，全程錄影當 U7 Demo 素材
- [ ] **5. Hermes 在學校鎖權限的 Windows 筆電上實測**

### 待與課程設計者討論

- [ ] 🔴 **課後學員用什麼** → 見 `README.md` 的 **D-1**
- [ ] **Day2 主推 Claude Code CLI 還是維持 Cursor**（cc-switch 不支援 Cursor，見 `curriculum_review.md` P0-1）
