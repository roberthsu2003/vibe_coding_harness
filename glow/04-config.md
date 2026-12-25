# 04　自訂主題與閱讀設定

> [章節首頁](./README.md) ｜ [← 03 搭配人工智慧（AI）與 Herdr](03-ai-workflow.md) ｜ **04 自訂主題與閱讀設定** ｜ [參數速查 →](reference.md)

想更換內建配色或恢復自動選色，請看 [第 01 章的預設主題設定](01-install.md#4-選擇預設主題)。本章會示範如何自己調色，以及調整分頁與行寬。

## 1. 自訂繁體中文教材主題

請先在終端機進入本教材的 `glow` 資料夾，確認能看到 `course.json` 和 `04-config.md`。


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

## 2. 調整分頁、行寬與資料夾瀏覽選項

執行 `glow config`，在設定檔中更新以下欄位，避免重複加入相同的鍵名。

```yaml
pager: true   # 每次都開啟分頁閱讀
width: 90     # 以 90 欄為換行寬度
all: false    # 瀏覽專案時不顯示隱藏檔
mouse: false  # 關閉滑鼠操作
```

全形中文字通常占兩欄。想先比較較窄的版面，可執行 `glow -w 80 -p README.md`。

## 自我檢查

- [ ] 我能設定預設分頁與行寬。
- [ ] 我能修改教材主題副本，並用本章確認粗體顏色的變化。

[⬅️ 上一章](03-ai-workflow.md) ｜ [🏠 回總覽](./README.md) ｜ [參數速查與疑難排解 ➔](reference.md)
