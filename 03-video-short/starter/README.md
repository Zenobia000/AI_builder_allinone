# 素材包：上課用的影片和英文字幕

> 對應課程：第 D 段｜需要時間：下載約 5 分鐘｜難度：★☆☆

影片檔太大，不放在這個 repo 裡。請從下面的連結下載，放進你的工作資料夾 `C:\shorts`。

---

## 你會拿到的檔案

| 檔案 | 是什麼 | 從哪裡來 |
|---|---|---|
| `bengio_1080.mp4` | 訪談影片，1080p | 老師把 Commons 上的原始檔（ogv 格式，約 1GB）轉成一般播放器都能開的 mp4 |
| `bengio.srt` | 英文字幕檔（逐字稿＋時間碼） | 老師預先把語音轉成文字、整理好格式 |
| `.claude/settings.json` | 讓 Claude 固定用 Sonnet 模型 | 就在這個資料夾裡，直接複製 |

> **SRT 是什麼？** 一種字幕檔格式，用記事本就能打開。每一段有編號、開始和結束的時間、字幕內容。AI 讀這個檔案，就知道每一句話在影片的第幾秒。

## 下載位置

- 影片與字幕下載連結：【待講師確認：課前提供下載連結】
- 如果教室網路太慢：現場會用 USB 或區網發檔，聽老師指示。

## 放好之後，資料夾應該長這樣

```
C:\shorts\
├── .claude\
│   └── settings.json
├── bengio_1080.mp4
└── bengio.srt
```

## 原始出處和授權

| 項目 | 內容 |
|---|---|
| 作品 | Yoshua Bengio Extra Footage 1: Brainstorm with students |
| 製作 | VPRO《The Mind of the Universe》 |
| 長度 | 20:08 |
| 授權 | CC BY-SA 3.0 NL |
| Commons 檔案頁 | <https://commons.wikimedia.org/wiki/File:Yoshua_Bengio_Extra_Footage_1-_Brainstorm_with_students-VPRO-The_Mind_of_the_Universe.ogv> |

`bengio_1080.mp4` 和 `bengio.srt` 都是從這個作品轉檔、整理出來的，所以同樣是 CC BY-SA，使用時要附出處。出處卡怎麼寫，見 [../license-check.md](../license-check.md) 第 5 節。

## 檢查一下

- [ ] 用電腦內建播放器打開 `bengio_1080.mp4`，可以播放、有聲音。
- [ ] 用記事本打開 `bengio.srt`，看得到英文和時間碼。
- [ ] 檔案路徑是 `C:\shorts\`，不是桌面、不是 OneDrive、路徑裡沒有中文。
