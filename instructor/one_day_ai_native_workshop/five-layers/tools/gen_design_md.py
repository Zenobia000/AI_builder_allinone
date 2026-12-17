"""Write DESIGN.md for each style in 02-website/_archive/library-v1/starter/library/styles.

Section layout follows the DESIGN.md idea (google-labs-code/design.md draft):
overview, colors, typography, shape & elevation, components, do / don't.
Values must match the sibling tokens.css.
"""
from pathlib import Path
import sys

ROOT = Path(sys.argv[1])

STYLES = {
    "01-minimal": dict(
        name="極簡", feel="留白多、元素少，黑字白底，安靜又有自信。",
        fits="想讓商品或照片自己說話的店；設計師、攝影師作品集。",
        colors=[("bg", "#ffffff", "頁面底色"), ("surface", "#f5f1e8", "卡片、照片底"), ("text", "#111111", "內文"), ("muted", "#7a7a7a", "次要文字"), ("accent", "#111111", "按鈕：黑底白字")],
        type="標題 Inter 300（細），內文 Inter 400；中文用 Noto Sans TC。大標題字距略收。",
        shape="直角（圓角 0），1px 細線，不用陰影。",
        comps="按鈕是黑色長方塊，字距拉開；卡片只靠留白分隔，不加框。",
        do=["區塊之間留很大的空白", "一頁只用黑、白、一種淺米色", "照片給足空間"],
        dont=["漸層、陰影、圓角", "超過兩種字重", "一次塞很多小圖示"],
        source="inspiration.html（講師 UI 風格模板包 01-minimalism）"),
    "02-neubrutal": dict(
        name="新粗獷", feel="粗黑框、鮮豔色塊、硬陰影，很有個性、有點調皮。",
        fits="年輕品牌、活動頁、想被記住的小店。",
        colors=[("bg", "#fff8e7", "頁面底色"), ("surface", "#ffe66d", "卡片（黃）"), ("text", "#000000", "內文、框線"), ("accent", "#ff6b6b", "按鈕（珊瑚紅）"), ("extra", "#a8e6cf / #4ecdc4", "第 2、3 張卡片輪替色")],
        type="Space Grotesk 粗體；中文 Noto Sans TC 900。標題要大、要重。",
        shape="圓角 10px，3px 黑框，6px 6px 0 黑色硬陰影（不模糊）。",
        comps="按鈕、卡片、照片都有黑框加硬陰影；卡片顏色輪替。",
        do=["每個色塊都加黑框", "顏色用平塗，不用漸層", "標題字重拉到最粗"],
        dont=["柔和的模糊陰影", "低對比的灰字", "細線條和細字"],
        source="inspiration.html（講師 UI 風格模板包 38-neubrutalism）"),
    "03-organic": dict(
        name="自然有機", feel="大地色、圓潤形狀、襯線大標題，溫暖、慢、手作感。",
        fits="咖啡、烘焙、植物、手作、身心靈類的店。",
        colors=[("bg", "#f5f1e8", "米色底"), ("surface", "#e8e0d0", "卡片"), ("text", "#3e4a32", "深橄欖綠字"), ("muted", "#6b7a5a", "次要文字"), ("accent", "#5d6b4d", "按鈕（橄欖綠）")],
        type="標題 Cormorant Garamond 600＋Noto Serif TC（明體）；內文 Nunito＋Noto Sans TC。",
        shape="圓角 24px，按鈕是膠囊形；柔和大範圍陰影。",
        comps="卡片圓角、無框；照片略帶暖色調。",
        do=["大量米色留白", "標題用明體", "照片選暖光、自然材質"],
        dont=["螢光色、純黑", "直角硬邊", "科技感圖示"],
        source="inspiration.html（講師 UI 風格模板包 42-organic-biophilic）"),
    "04-swiss": dict(
        name="瑞士現代主義", feel="嚴格格線、超大粗體標題、黑白加一個紅，理性、俐落。",
        fits="想看起來專業、有條理的品牌；設計、建築、顧問。",
        colors=[("bg", "#ffffff", "白底"), ("surface", "#f2f2f2", "淺灰卡片"), ("text", "#000000", "黑字、分隔線"), ("muted", "#555555", "次要文字"), ("accent", "#dc2626", "唯一的強調色：紅")],
        type="Inter 900，字距收緊（-0.04em）；小標全大寫、紅色、字距拉開。",
        shape="直角，2px 黑色分隔線，不用陰影；區塊之間用黑線切開。",
        comps="按鈕是紅色方塊；照片轉黑白，讓紅色更跳。",
        do=["對齊格線", "標題極大、內文小", "紅色只用在一兩個地方"],
        dont=["圓角、陰影、漸層", "第二種強調色", "置中排版"],
        source="inspiration.html（講師 UI 風格模板包 50-swiss-modernism）"),
    "05-paper": dict(
        name="電子紙", feel="像在讀一本紙本書，安靜、對比柔和、適合慢慢看。",
        fits="文字多的頁面：書店、文章、講座、個人簡介。",
        colors=[("bg", "#f5f1eb", "紙色"), ("surface", "#ebe5da", "卡片"), ("text", "#1a1a1a", "墨色字"), ("muted", "#5c5a55", "次要文字"), ("accent", "#1a1a1a", "按鈕：墨色")],
        type="Newsreader＋Noto Serif TC（全頁明體），小標用 JetBrains Mono 等寬字。內文稍大（1.125rem）。",
        shape="圓角 2px，1px 細線；照片轉成接近黑白。",
        comps="閱讀欄寬較窄（900px），像書頁。",
        do=["內文字放大、行距寬", "照片去飽和", "用細線分段"],
        dont=["鮮豔色", "大面積色塊", "動畫"],
        source="inspiration.html（講師 UI 風格模板包 56-e-ink-paper）"),
    "06-editorial": dict(
        name="雜誌感", feel="細襯線大標題、米色紙頁、大照片，像翻一本生活風格雜誌。",
        fits="餐酒館、咖啡、選物店、旅宿；有好照片的店。",
        colors=[("bg", "#f5f1e8", "米色底"), ("surface", "#ebe4d6", "卡片"), ("text", "#221d17", "深咖啡黑"), ("muted", "rgba(34,29,23,.58)", "次要文字"), ("line", "rgba(34,29,23,.16)", "細分隔線")],
        type="標題 Cormorant Garamond 400（細、很大）＋Noto Serif TC；內文 Jost 300/400＋Noto Sans TC。",
        shape="直角、1px 細線、無陰影。",
        comps="按鈕是透明底、細框、全大寫；小標字距很開。",
        do=["標題做到非常大", "照片滿版或大面積", "只用細線分隔"],
        dont=["粗體標題", "實心色塊按鈕", "圓角卡片"],
        source="inspiration/（CRU Lite，Mike Smith Design，授權見資料夾內 LICENSE.md）"),
    "07-dark": dict(
        name="深色", feel="接近全黑的底、暖琥珀色強調，沉穩、有夜晚氣氛。",
        fits="酒吧、夜間營業、深色調照片多的店；科技產品。",
        colors=[("bg", "#0d0c0b", "近黑底"), ("surface", "#1a1816", "卡片"), ("text", "#f2ede6", "米白字"), ("muted", "#a39a8f", "次要文字"), ("accent", "#f0a23b", "按鈕（琥珀）")],
        type="DM Sans＋Noto Sans TC，標題 700。",
        shape="圓角 14px，用 1px 細框代替陰影。",
        comps="照片略壓暗，讓文字和按鈕跳出來。",
        do=["只用一個亮色", "照片挑暗背景的", "確認灰字在黑底上還讀得到"],
        dont=["純白大色塊", "多種亮色", "對比太低、看不清楚的灰字（頁尾小字用次要文字色可以）"],
        source="參考講師 UI 風格模板包 07-dark-mode-oled（https://github.com/Zenobia000/webDesign_awesome_template）"),
    "08-soft-clay": dict(
        name="軟黏土", feel="膨膨的圓角卡片、柔和雙層陰影、暖色系，親切可愛。",
        fits="甜點、親子、寵物、給年輕族群的服務。",
        colors=[("bg", "#fdf3e7", "奶油底"), ("surface", "#ffffff", "卡片"), ("text", "#3b2f2a", "可可色字"), ("muted", "#8a776c", "次要文字"), ("accent", "#e07a5f", "按鈕（陶土橘）")],
        type="Nunito 800＋M PLUS Rounded 1c（圓體）。",
        shape="圓角 28px，按鈕膠囊形；雙層陰影（右下暖色、左上白光）做出立體感。",
        comps="卡片像一塊塊黏土浮在底色上；按鈕有內陰影。",
        do=["每個元素都圓", "用暖色系", "陰影要柔"],
        dont=["直角、細線", "冷色系", "硬陰影"],
        source="參考講師 UI 風格模板包 09-claymorphism（https://github.com/Zenobia000/webDesign_awesome_template）"),
}

TEMPLATE = """# DESIGN.md：{slug}（{name}）

> 這份檔案告訴 AI「這個風格長什麼樣子、什麼不能做」。實際數值在同一個資料夾的 `tokens.css`，兩份要一致。
> 只換 `tokens.css` 不改 HTML，整個網站就會換成這個風格。

## 感覺

{feel}

**適合：** {fits}

## 顏色

| 角色 | 值 | 用在哪 |
|---|---|---|
{colors}

## 字體

{type}

## 形狀與陰影

{shape}

## 元件

{comps}

## 要做

{do}

## 不要做

{dont}

## 來源

{source}
"""


def main():
    for slug, d in STYLES.items():
        out = TEMPLATE.format(
            slug=slug, name=d["name"], feel=d["feel"], fits=d["fits"],
            colors="\n".join(f"| `--{r}` | `{v}` | {u} |" for r, v, u in d["colors"]),
            type=d["type"], shape=d["shape"], comps=d["comps"],
            do="\n".join(f"- {x}" for x in d["do"]),
            dont="\n".join(f"- {x}" for x in d["dont"]),
            source=d["source"])
        (ROOT / slug / "DESIGN.md").write_text(out, encoding="utf-8", newline="\n")
        print("wrote", slug)


if __name__ == "__main__":
    main()
