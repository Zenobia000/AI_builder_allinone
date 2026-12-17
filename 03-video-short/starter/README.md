# 實做資料夾：上課的工作資料夾怎麼準備

> 對應課程：第 D 段｜需要時間：準備約 2 分鐘，影片下載約 15 分鐘（在背景進行）｜難度：★☆☆

這個 `starter/` 資料夾要整個複製成你的工作資料夾 `C:\shorts`。影片和字幕不放在這裡，上課時請 AI 從官網下載；若讓 AI 自己下載，你就會從頭到尾跟 AI 一起完成整個流程。

---

## 開始前

1. 把這個資料夾裡的 `.claude\` 和 `cuts-template.md` 複製到 `C:\shorts`。
   - `.claude\settings.json`：Claude Code 的設定檔，讓 Claude 固定用 Sonnet 模型。
   - `cuts-template.md`：剪輯清單的模板。若讓 AI 每次照同一個格式寫清單，你就看得懂每一刀剪在哪，也能自己改秒數。
2. 確認 `C:\shorts` **不在桌面、不在 OneDrive、路徑裡沒有中文**。若路徑有中文或在 OneDrive 裡，ffmpeg（處理影片的免費工具）就容易找不到檔案。
3. 硬碟至少留 5GB。

## 上課時會下載的檔案

| 檔案 | 是什麼 | 大小 |
|---|---|---|
| `Yoshua_Bengio__ex3.mp4` | 訪談影片，1920×1080，約 30 分鐘 | 約 970 MB |
| `Yoshua_Bengio__ex3.srt` | 英文字幕檔（逐字稿＋時間碼），官方提供 | 約 34 KB |

> **SRT 是什麼？** 一種字幕檔格式，用記事本就能打開。每一段有編號、開始和結束的時間、字幕內容。AI 讀這個檔案，就知道每一句話在影片的第幾秒。

下載網址（上課時把網址交給 AI，不用自己點）：

- 影片：<http://rdbg.tuxic.nl/mindoftheuniverse/Yoshua_Bengio/mp4/Yoshua_Bengio__ex3.mp4>
- 字幕：<https://themindoftheuniverse.org/static/transcripts/Yoshua_Bengio/Yoshua_Bengio__ex3.srt>

官網的檔名編號和影片名稱對不上：`__ex3` 才是 Extra footage 2。以上面的網址為準。

**影片很大，一定要請 AI 在背景下載。**若讓 AI 等下載完才回覆，指令會在 2 分鐘後被中斷；在背景下載，就可以一邊聽老師講解、一邊讓 AI 讀字幕。下載期間不要關掉 VS Code。若教室網路太慢，聽老師指示改用 USB 拷貝。

## 下載完，資料夾應該長這樣

```
C:\shorts\
├── .claude\
│   └── settings.json
├── cuts-template.md
├── Yoshua_Bengio__ex3.mp4
└── Yoshua_Bengio__ex3.srt
```

## 原始出處和授權

| 項目 | 內容 |
|---|---|
| 作品 | Yoshua Bengio: Extra footage 2 |
| 製作 | VPRO《The Mind of the Universe》 |
| 長度 | 30:21 |
| 授權 | CC BY-SA 3.0 NL |
| 官網影片頁 | <https://themindoftheuniverse.org/play?id=Yoshua_Bengio__ex3> |

影片和字幕都是 CC BY-SA，使用時要附出處。出處卡怎麼寫，見 [../license-check.md](../license-check.md) 第 5 節。

## 檢查一下

- [ ] `C:\shorts\.claude\settings.json` 和 `C:\shorts\cuts-template.md` 存在。
- [ ] 下載完後，用電腦內建播放器打開影片，可以播放、有聲音。
- [ ] 用記事本打開字幕檔，看得到英文和時間碼。
