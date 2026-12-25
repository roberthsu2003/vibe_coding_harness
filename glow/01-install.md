# 01　安裝與第一次使用

> ★ 入門　｜　[章節首頁](./README.md)　｜　下一站：[02 四種閱讀方式 →](02-reading.md)

**這一站你會學到**：安裝 Glow，讀第一份文件，並為後續練習選好預設主題。

---

## 1. 安裝

| 作業系統 | 安裝指令 |
| :--- | :--- |
| macOS（Homebrew） | `brew install glow` |
| Windows（WinGet） | `winget install charmbracelet.glow` |
| Windows（Scoop） | `scoop install glow` |
| Arch Linux | `sudo pacman -S glow` |
| Fedora | `sudo dnf install glow` |

<details>
<summary>Ubuntu / Debian 的安裝方式（點我展開）</summary>

```bash
sudo mkdir -p /etc/apt/keyrings
curl -fsSL https://repo.charm.sh/apt/gpg.key | sudo gpg --dearmor -o /etc/apt/keyrings/charm.gpg
echo "deb [signed-by=/etc/apt/keyrings/charm.gpg] https://repo.charm.sh/apt/ * *" | sudo tee /etc/apt/sources.list.d/charm.list
sudo apt update && sudo apt install glow
```

</details>

## 2. 確認安裝成功

```bash
glow --version
```

看到版本號（例如 `glow version 3.0.0`）就成功了。

## 3. 讀第一份文件

進入任何有 `README.md` 的資料夾：

```bash
glow -p README.md
```

| 想做的事 | 按鍵 |
| :--- | :--- |
| 往下 / 往上捲動 | `j` / `k`（或 `↓` / `↑`） |
| 離開，回到終端機 | `q` |

> 比較看看：先執行 `cat README.md`，再執行 `glow -p README.md`，差別一眼就看得出來。

## 4. 選擇預設主題

留在剛才的資料夾，用同一份 `README.md` 比較配色。試用時加上 `-s`，選定後再把喜歡的主題寫進設定檔。

![加上 -s 只影響這次閱讀，省略時使用設定檔的 style](assets/theme.svg)

### 先試試 Tokyo Night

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

### 請人工智慧（AI）幫你設定預設主題

選好配色後，把下方的 **提示詞（Prompt）** 貼給能操作你電腦的 AI 助手，例如 Codex。喜歡 Tokyo Night 可以直接複製。想換成其他主題，只要把第一行的 `tokyo-night` 換成上表中 `-s` 後面的名稱，例如 `dracula`。

```text
請幫我把這台電腦上 Glow 的預設主題設為 tokyo-night。
先用 glow --help 確認設定檔路徑，再檢查目前的設定。
只新增或更新最外層的 style 欄位，保留其他設定與註解。
如果設定檔不存在，請在預設位置建立它。
完成後，請用 glow README.md 驗證，不要加 -s。
請告訴我設定檔位置、修改前後的主題，以及如何還原。
```

完成後，自己執行一次 `glow README.md`，看看配色是否和剛才預覽的一樣。確認後就可以前往 [第 02 章](02-reading.md)。

### 手動設定預設主題

執行 `glow config` 開啟設定檔。找到 `style: "auto"`，將這一行改成你選的主題。以下以 Tokyo Night 為例，若喜歡 Dracula，就填入 `style: "dracula"`。若沒有 `style`，就在最外層新增一行。

```yaml
style: "tokyo-night"
```

儲存並關閉編輯器，依序執行下列指令。第一次和第三次應該都會顯示你選的主題。

```bash
glow README.md             # 使用剛儲存的主題
glow -s dracula README.md  # 這次使用 Dracula
glow README.md             # 回到你選的主題
```

> 想讓 Glow 再次配合終端機背景明暗自動選色？把同一行改回 `style: "auto"` 即可。

| 作業系統 | 常見設定檔位置 |
| --- | --- |
| macOS | `~/Library/Preferences/glow/glow.yml` |
| Linux | `~/.config/glow/glow.yml` |

執行 `glow --help`，查看 `--config` 那一行，就能確認自己電腦上的預設路徑。

> 使用深色背景也可以直接試用 [第 04 章的教材主題](04-config.md#1-自訂繁體中文教材主題)。

---

## ✅ 自我檢查

- [ ] `glow --version` 有顯示版本號
- [ ] 能用 `glow -p README.md` 讀文件，並用 `q` 離開
- [ ] 我能用 `-s` 比較兩款主題，並說出下次省略它會使用哪款配色。
- [ ] 我能用 `glow config` 儲存主題，也知道如何恢復自動選色。
[🏠 回總覽](./README.md) ｜ [下一章：四種閱讀方式 ➔](02-reading.md)
