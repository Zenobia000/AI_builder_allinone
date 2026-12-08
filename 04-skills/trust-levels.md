# 這個 Skill 能不能裝？三級信任、五個紅旗

> 對應課程：E 段｜需要時間：5 分鐘｜難度：★☆☆

你一定會在社群上看到「必裝 10 個 Skill」這種貼文。這頁不是要嚇你，只是給你一個簡單的判斷方法。

為什麼要判斷？官方文件講得很直接：plugin 可以用你的使用者權限，在你的電腦上執行任意程式。意思是，它能做的事跟你自己坐在電腦前能做的事差不多。所以裝之前看一眼，是合理的習慣。

---

## 三級信任

| 等級 | 怎麼認 | 怎麼做 |
|---|---|---|
| ★★★ 官方 | 來自 `anthropics/`、`@claude-plugins-official`，或服務本身的官方帳號（例如 figma、canva-sdks、makenotion、vercel-labs、heygen-com、remotion-dev） | 直接裝 |
| ★★ 有名的作者 | 星星多、最近還在更新、作者是業界知名的人（例如 mattpocock、obra、寶玉、歸藏、花叔） | 先請 AI 讀 README、說明它會做什麼，看懂了再裝 |
| ★ 來路不明 | 星星少、沒人認識、從清單網站隨手撈到 | 不要裝。真的需要，就請 AI 先逐行檢查：有沒有執行指令、會不會連網路 |

**GitHub 的星星**是別人按的「收藏」，大概可以看出有多少人注意這個專案。它不是品質保證，但 0 顆星的專案，代表幾乎沒有人看過。

第二級最常見。用 [install-guide.md](install-guide.md) 的方法二，AI 會先讀 README 再跟你說明，這一步就是在幫你檢查。

---

## 五個紅旗

看到任何一個，先停下來想一下。

1. **名字一樣，主人不一樣。** GitHub 網址長這樣：`github.com/帳號/專案名`。先看 `/` 前面那個帳號。`obra/superpowers` 是有名的那一個；`101-skills/superpowers`、`magentosh/superpowers` 是別人的，名字一樣而已。
2. **一裝就要你貼密碼、API key 或 token，卻沒說為什麼要。** API key 是一串像密碼的字，拿到的人可以用你的帳號額度。課堂上你不需要貼任何 key 給任何 Skill。
3. **要你執行看不懂的指令。** 例如 `curl ... | bash`（從網路下載一段程式然後直接執行）、`sudo`（用最高權限執行），或叫你下載 `.exe`。
4. **名字或說明裡寫著 danger、bypass、自動發文、爬蟲。** 有些是作者自己誠實標出來的，例如寶玉的 `baoyu-danger-x-to-markdown`。不是一定不能用，而是用之前要知道風險。
5. **很久沒更新、已封存（archived），或下載數很高但星星和 issue 很少。** 熱門不等於安全。

---

## 練習：兩個「YouTube 轉 Short」的 Skill，你選哪個？

同樣是把長影片剪成短影片的 Skill，網路上找得到很多個。這裡挑兩個放在一起比。資料是 2026-12-07 查的，之後可能會變。

| 看什麼 | [arcticloud/ai-stream-clipper](https://github.com/arcticloud/ai-stream-clipper) | [KrillioSokolov/yt-shorts](https://github.com/KrillioSokolov/yt-shorts) |
|---|---|---|
| **授權** | MIT（可以用、可以改，保留作者標示就好） | 沒寫 |
| **平台支援** | README 寫明支援 Windows 10/11 | 有 Windows 用的安裝腳本 `install.ps1` |
| **有沒有人用** | 44 顆星 | 0 顆星 |
| **要你什麼金鑰** | 不需要 API key | 研究時沒有記錄到需要 API key【待講師確認】 |
| 需要裝什麼 | Python 3.9 以上、約 5GB 空間；跟它說「set up the clipper」，它會自己裝 ffmpeg、yt-dlp 和轉逐字稿的模型 | Python 3.10 以上、ffmpeg、yt-dlp、Deno |

先自己想一分鐘，再往下看。

**怎麼判斷**

- **授權是最大的差別。** 沒寫授權，不代表「隨便用」，而是作者沒有明確給你使用和修改的許可。要在作品或工作上用，這會是問題。
- **平台支援**兩個都有顧到 Windows，這點打平。
- **有沒有人用**：44 顆星不多，但代表有人試過；0 顆星代表你可能是第一個。第一個踩雷的人通常沒有人可以問。
- **金鑰**：不需要 API key 的，少一個外洩的風險，也不用另外花錢。

所以比較穩的是 `ai-stream-clipper`。照三級信任，它屬於第二級：先請 AI 讀 README、說明它會裝哪些東西，再決定要不要裝。

**這兩個都不建議在課堂上裝**，因為要額外裝的軟體多，又要從 YouTube 下載影片。課後想試的話，先讀 [../03-video-short/license-check.md](../03-video-short/license-check.md)，確認你要剪的影片授權允許。

把這四個問題記下來，以後看到任何 Skill 都能用：

```
1. 授權是什麼？
2. 支援我的電腦嗎？
3. 有沒有人在用、最近有沒有更新？
4. 它要我的什麼金鑰？為什麼要？
```

也可以直接請 AI 幫你看：

```
請幫我評估這個 skill：<GitHub 網址>
先讀 README 和授權檔，用表格回答四件事：
授權是什麼、支援 Windows 嗎、有多少星星和最近一次更新是什麼時候、需要我提供哪些 API key 或密碼。
最後告訴我有沒有踩到這五個紅旗：同名不同主、要金鑰沒說明、要執行看不懂的指令、名字有 danger 或 bypass、很久沒更新或已封存。
先不要安裝。
```

---

## 清單網站也一樣

skills.sh、awesome-claude-code 這類清單網站，是「目錄」，不是「保證」。從那裡找到的東西，一樣用三級信任判斷。
