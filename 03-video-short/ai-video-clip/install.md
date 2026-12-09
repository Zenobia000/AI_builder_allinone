---
name: ai-video-clip-install
description: 把 ai-video-clip 安裝到目前使用的 agent（Claude Code、Codex、Hermes、Openclaw 等），並設定好 ffmpeg 和 ElevenLabs API key，讓使用者可以馬上開始剪輯。
---

# ai-video-clip 安裝

這份檔案只在第一次安裝或重新連接時使用。平常剪輯請讀 `SKILL.md`。一定要讀 `helpers/`，腳本都放在那裡。

## 你要做的事

你要幫使用者設定一個用對話操作的影片剪輯工具。安裝完成後，使用者把原始素材放進任何資料夾，在那裡啟動他們的 agent（`claude`、`codex` 等），然後說「把這些剪成一支發表影片」。剩下的由你讀 `SKILL.md` 來完成。

這台電腦上必須有三樣東西：

1. `ai-video-clip` 資料夾（以整包檔案發放，不是從 GitHub clone），位置在 `~/.claude/skills/ai-video-clip`。
2. `$PATH` 上找得到 `ffmpeg`（要從網路抓素材的話，可以另外裝 `yt-dlp`）。
3. 使用者資料夾的 `~/.ai-video-clip.env` 裡有 ElevenLabs API key（給 Scribe 轉錄用，由使用者自己貼進去）。

目前的 agent 還必須符合一個條件：

4. 它找得到 `SKILL.md`：透過全域的 skills 資料夾（`~/.claude/skills/`、`~/.codex/skills/`），或透過 `CLAUDE.md`／系統提示詞匯入。

## 安裝時的約定

- 所有事情自己做。只有你無法自己做的事才請使用者做：把 ElevenLabs API key 貼進檔案（見步驟 5），以及執行 `brew install` 前的確認。
- skill 資料夾放在 `~/.claude/skills/ai-video-clip`（不要放 `/tmp`，也不要放 `~/Downloads`）。其他 agent 都連結到這一份。
- skill 只寫 helper 的檔名（`transcribe.py`、`render.py`）就能呼叫，是因為 SKILL.md 和 `helpers/` 放在一起。註冊 skill 時要讓它們維持在同一個資料夾。
- 安裝完成後，用一個真實的檔案跑一次真實的指令來驗證。不要只檢查檔案存在就宣告成功。

## 步驟

### 1. 確認 skill 資料夾已經放好

這個 skill 以資料夾的形式發放，不是 git repo。確認它放在 Claude Code 的 skills 資料夾裡：

```bash
test -f ~/.claude/skills/ai-video-clip/SKILL.md && echo "found" || echo "missing"
cd ~/.claude/skills/ai-video-clip
```

如果找不到，問使用者把 `ai-video-clip` 資料夾存在哪裡，再把整個資料夾複製到 `~/.claude/skills/ai-video-clip`（需要的話先建立 `~/.claude/skills/`）。要複製整個資料夾：`helpers/` 必須和 `SKILL.md` 放在一起。

### 2. 安裝 Python 套件

```bash
# 有 uv 就用 uv，沒有就改用 pip
command -v uv >/dev/null && uv sync || pip install -e .
```

`pyproject.toml` 列出的套件有 `requests`、`librosa`、`matplotlib`、`pillow`、`numpy`。沒有註冊成指令（console scripts），helper 直接用 `python helpers/<name>.py` 執行。

### 3. 安裝 ffmpeg（yt-dlp 可選）

`ffmpeg` 和 `ffprobe` 一定要有。`yt-dlp` 只有在使用者要從網址抓素材時才需要。HyperFrames、Remotion、Manim 這些動畫引擎，等專案第一次真的用到時才安裝。

```bash
# macOS
command -v ffmpeg >/dev/null || brew install ffmpeg
command -v yt-dlp >/dev/null || brew install yt-dlp     # 可選

# Debian / Ubuntu
# sudo apt-get update && sudo apt-get install -y ffmpeg
# pip install yt-dlp

# Arch
# sudo pacman -S ffmpeg yt-dlp

# Windows（winget）
# winget install Gyan.FFmpeg
# winget install yt-dlp.yt-dlp     # 可選
# winget install astral-sh.uv      # 沒有 uv 的話
```

在 Windows 上，`winget install` 之後要開一個新的 shell：目前這個 shell 看不到新的 PATH。

如果 `brew`／`apt`／`pacman` 要求輸入 sudo 密碼，把完整指令告訴使用者，等他們執行。不要自己編密碼。

### 4. 向目前的 agent 註冊 skill

先判斷你在哪個 agent 裡執行，註冊一次就好。真正的資料夾留在 `~/.claude/skills/ai-video-clip`；其他 agent 拿到的是連結，所以只有一份資料夾。

- **Claude Code**：不用做任何事，第 1 步已經把資料夾放進 `~/.claude/skills/`。

- **Codex**（有設定 `$CODEX_HOME`，或有 `~/.codex/` 資料夾）：

    ```bash
    mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
    ln -sfn ~/.claude/skills/ai-video-clip "${CODEX_HOME:-$HOME/.codex}/skills/ai-video-clip"
    ```

    在 Windows 上，Git Bash 的 `ln -s` 不會建立連結，而是悄悄複製整個資料夾。改用 PowerShell 建立 junction（Windows 的資料夾連結，不需要系統管理員權限）：

    ```powershell
    New-Item -ItemType Junction -Path "$HOME\.codex\skills\ai-video-clip" -Target "$HOME\.claude\skills\ai-video-clip"
    ```

- **Hermes／Openclaw／其他有 skills 資料夾的 agent**：把 `~/.claude/skills/ai-video-clip` 連結到那個 agent 的 skills 資料夾，名稱用 `ai-video-clip`。如果那個 agent 沒有 skills 資料夾，就在它的系統提示詞／設定檔加一行，指向 `~/.claude/skills/ai-video-clip/SKILL.md`（例如在相當於 `CLAUDE.md` 的檔案裡寫 `@~/.claude/skills/ai-video-clip/SKILL.md` 匯入）。

如果判斷不出自己在哪個 agent 裡，問使用者一次：「我現在是在哪個 agent 裡執行？Claude Code、Codex，還是其他？」再選對應的做法。

### 5. ElevenLabs API key

所有轉錄都由 Scribe（ElevenLabs）負責。沒有 key 就無法轉錄。

key 由使用者自己貼進檔案，不經過對話：貼進對話的 key 會留在對話紀錄裡，而這個 skill 的使用者多半是初學者，要讓他們養成「密碼不交給任何人」的習慣。key 放在使用者資料夾的 `~/.ai-video-clip.env`（Windows 是 `C:\Users\<名字>\.ai-video-clip.env`），不放 skill 資料夾：使用者複製、分享 skill 或作業資料夾時，key 才不會跟著送出去。`transcribe.py` 也讀得到 skill 資料夾的 `.env`、執行指令所在資料夾的 `.env` 和環境變數，有經驗的使用者可以照自己的習慣放。

1. 檢查現況，找到就跳到第 3 點：

    ```bash
    # a) 環境變數已經設定
    [ -n "$ELEVENLABS_API_KEY" ] && echo "env"
    # b) 檔案裡有 key（等號後面不是空的）
    for f in ~/.ai-video-clip.env ~/.claude/skills/ai-video-clip/.env; do
      grep -q 'ELEVENLABS_API_KEY=..' "$f" 2>/dev/null && echo "found: $f"
    done
    ```

2. 都沒有的話，檔案還不存在才建立（不要蓋掉使用者可能已經貼好的內容）：

    ```bash
    f=~/.ai-video-clip.env
    [ -e "$f" ] || printf 'ELEVENLABS_API_KEY=\n' > "$f"
    ```

    然後用一則訊息告訴使用者（路徑換成實際的完整路徑）：

    > 轉錄需要 ElevenLabs 的 API key。我已經建好一個檔案，請你自己把 key 貼進去，不要貼在對話裡：
    > 1. 到 https://elevenlabs.io/app/settings/api-keys 建立一把 key，複製起來
    > 2. 在 VS Code 選「檔案 → 開啟檔案」，把這個路徑貼進檔名欄位：`C:\Users\<名字>\.ai-video-clip.env`（Mac：在開檔視窗按 `Cmd+Shift+G` 再貼上路徑）
    > 3. 把 key 貼在 `ELEVENLABS_API_KEY=` 的等號後面，存檔
    > 4. 回到這裡跟我說「好了」

    不要讀出或顯示這個檔案的內容。使用者還是把 key 貼進對話時，照樣寫進 `~/.ai-video-clip.env`，並提醒他下次直接貼進檔案。

3. 用一個不花額度的請求檢查 key 能不能用（用 `transcribe.py` 讀 key 的同一個函式，只印狀態碼）：

    ```bash
    cd ~/.claude/skills/ai-video-clip && uv run python -c "import sys, requests; sys.path.insert(0, 'helpers'); from transcribe import load_api_key; print(requests.get('https://api.elevenlabs.io/v1/user', headers={'xi-api-key': load_api_key()}, timeout=10).status_code)"
    ```

    `200` 表示 key 可以用。`401`：請使用者確認貼的是完整的 key、有存檔，再說一次「好了」；第二次還是 `401` 就停下來。其他結果（網路問題、5xx 伺服器錯誤）就繼續下一步，等第一次真正轉錄時再確認。

### 6. 從頭到尾驗證

實際跑一次。選最輕量、但仍能證明整條流程接好的驗證方式：

```bash
uv run --project ~/.claude/skills/ai-video-clip python ~/.claude/skills/ai-video-clip/helpers/timeline_view.py --help >/dev/null && echo "helpers OK"
ffprobe -version | head -1
```

安裝時不一定要測完整的轉錄，那會消耗 Scribe 額度。最好等使用者給你第一支影片時再測。

### 7. 交接給使用者

用一則簡短的訊息告訴使用者：

- skill 安裝在哪裡（`~/.claude/skills/ai-video-clip`）。
- 要先 `cd` 到放素材的資料夾，在那裡啟動 agent（例如 `claude`）。
- 第一則訊息可以這樣說：*「把這些剪成一支發表影片」*或*「盤點這些鏡次，提出剪輯策略」*。
- 所有輸出都放在 `<影片資料夾>/edit/`，skill 資料夾本身不會被改動。

## 第一次安裝要注意

- 複製或連結**整個資料夾**，不要只複製 `SKILL.md`。helpers 必須放在它旁邊。
- 如果 `~/.ai-video-clip.env` 存在但等號後面是空的，代表使用者還沒貼：照步驟 5 給他路徑，不要重建檔案。
- 靜態編譯版（static build）的 `ffmpeg` 也可以用。任何新版（4.x 以上）都夠。
- `yt-dlp` 是可選的。不要因為它卡住安裝；等使用者第一次要從網址抓素材時再裝。
- 只有 HyperFrames 或 Remotion 動畫段落才需要 Node.js／npm。HyperFrames 目前需要 Node.js 22 以上。
- HyperFrames、Remotion、Manim 都是可選的動畫引擎。安裝時不要全域安裝或預設偏好其中一個；照 `SKILL.md` 的說明，每個動畫段落各自選引擎。HyperFrames 可以在該段落的資料夾裡用 `npx --yes hyperframes ...` 執行。Remotion 可以用 `npx create-video@latest` 建立，或在算繪前裝在該段落的資料夾裡。
- 除非使用者明確要求，否則不要在安裝驗證時執行轉錄：Scribe 要花真的錢。
- 如果使用者用的是 Linux，但 Claude 認不出它的套件管理工具，就給出 `ffmpeg` 的手動安裝網址，等使用者處理，不要用猜的。
