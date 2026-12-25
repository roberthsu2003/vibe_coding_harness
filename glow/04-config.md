# 04　設定與主題

> [章節首頁](./README.md) ｜ [← 03 搭配人工智慧（AI）與 Herdr](03-ai-workflow.md) ｜ **04 設定與主題** ｜ [參數速查 →](reference.md)

在終端機進入本教材的 `glow` 資料夾，用同一份 `README.md` 比較配色。試用時加上 `-s`，選定後再把喜歡的主題寫進設定檔。

![加上 -s 只影響這次閱讀，省略時使用設定檔的 style](assets/theme.svg)

## 1. 先試試 Tokyo Night

如果你的終端機是深色背景，可以先試這組柔和的藍紫色。

```bash
glow -s tokyo-night -p README.md
```

`-p` 會開啟分頁閱讀模式。按空白鍵往下翻，按 `q` 離開，再換另一款主題。比較看看哪一款最容易分辨標題、連結和指令。

| 主題 | 預覽指令 | 配色特色 |
| --- | --- | --- |
| Tokyo Night | `glow -s tokyo-night README.md` | 柔和藍紫色 |
| Dracula | `glow -s dracula README.md` | 紫色系，對比鮮明 |
| Dark | `glow -s dark README.md` | 經典深色配色 |
| Light | `glow -s light README.md` | 適合淺色背景 |
| Pink | `glow -s pink README.md` | 粉紅色系 |
| ASCII | `glow -s ascii README.md` | 極簡純文字 |

## 2. 把喜歡的主題設為預設值

執行 `glow config` 開啟設定檔。找到 `style: "auto"`，將這一行改成下方內容。若沒有 `style`，就在最外層新增一行。

```yaml
style: "tokyo-night"
```

儲存並關閉編輯器，再依序執行三行指令。觀察第二次和第三次的配色有什麼不同。

```bash
glow README.md             # 使用剛儲存的 Tokyo Night
glow -s dracula README.md  # 這次使用 Dracula
glow README.md             # 回到 Tokyo Night
```

> 想讓 Glow 再次配合終端機背景明暗自動選色？把同一行改回 `style: "auto"` 即可。

| 作業系統 | 常見設定檔位置 |
| --- | --- |
| macOS | `~/Library/Preferences/glow/glow.yml` |
| Linux | `~/.config/glow/glow.yml` |

執行 `glow --help`，查看 `--config` 那一行，就能確認自己電腦上的預設路徑。

<details>
<summary>一起設定分頁、行寬與資料夾瀏覽選項</summary>

在同一份設定檔中更新以下欄位，避免重複加入相同的鍵名。

```yaml
pager: true   # 每次都開啟分頁閱讀
width: 90     # 以 90 欄為換行寬度
all: false    # 瀏覽專案時不顯示隱藏檔
mouse: false  # 關閉滑鼠操作
```

全形中文字通常占兩欄。想先比較較窄的版面，可執行 `glow -w 80 -p README.md`。

</details>

## 3. 自訂繁體中文教材主題

本章附了一份適合深色背景的 [教材主題檔](course.json)，使用 JavaScript 物件表示法（JSON）儲存樣式。用它開啟本章，找找淡紫色的小標題、**暖黃色的重點** 和薄荷綠的 `行內指令`。

```bash
glow -s ./course.json -p 04-config.md
```

想調整配色，可以先複製一份到個人資料夾。下列指令會保留已存在的同名檔案，最後一行會印出可貼進設定檔的完整路徑設定。

```bash
mkdir -p "$HOME/.config/glow"
cp -n ./course.json "$HOME/.config/glow/course.json"
printf 'style: "%s"\n' "$HOME/.config/glow/course.json"
```

用文字編輯器開啟複製出的檔案，試著把 `strong` 裡的 `#FFD580` 改成 `#A6DDDB`。儲存後執行下列指令，看看上方的粗體文字是否變成淺青色。

```bash
glow -s "$HOME/.config/glow/course.json" -p 04-config.md
```

滿意後，執行 `glow config`，用剛才印出的整行取代原本的 `style`。例如，macOS 帳號為 `student` 時會得到以下設定。

```yaml
style: "/Users/student/.config/glow/course.json"
```

<details>
<summary>還可以調整哪些樣式？</summary>

| 想改的部分 | 對應欄位 |
| --- | --- |
| 六層標題的顏色與前綴符號 | `h1` 到 `h6` |
| 粗體、斜體 | `strong`、`emph` |
| 行內程式碼背景、程式碼區塊配色 | `code.background_color`、`code_block.theme` |
| 連結網址、連結文字 | `link`、`link_text` |
| 引用區塊的縮排與直線 | `block_quote` |
| 清單符號與層級縮排 | `item`、`list` |
| 表格分隔線 | `table` |

若修改後無法載入，先確認路徑指向複製出的檔案，再檢查雙引號是否成對、最後一個欄位後方是否多了逗號。

</details>

## 自我檢查

- [ ] 我能用 `-s` 比較兩款主題，並說出下次省略它會使用哪款配色。
- [ ] 我能用 `glow config` 儲存主題，也知道如何恢復自動選色。
- [ ] 我能修改教材主題副本，並用本章確認粗體顏色的變化。

[⬅️ 上一章](03-ai-workflow.md) ｜ [🏠 回總覽](./README.md) ｜ [參數速查與疑難排解 ➔](reference.md)
