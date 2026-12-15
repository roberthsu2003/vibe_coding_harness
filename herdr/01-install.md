# 01　先讓兩個 AI 都能回答你

[學習地圖](README.md)　｜　[卡住了](help.md)　｜　[開店 →](02-basics.md)

**第 01～07 章全程使用 Herdr Desktop。本課以 macOS 示範。** 已經能從 Dock 開啟 Herdr.app 的同學，直接做第 2 步。原有的終端機版可以保留。

## 1. 安裝視窗版

選一種方式即可。

- **macOS（Apple Silicon）**　到 [Herdr 官網](https://herdr.dev/) 下載 Mac 版，開啟磁碟映像檔，把 Herdr 拖到「應用程式」。
- **macOS 已裝 Homebrew**　在「終端機」執行下方的 [Homebrew 安裝指令](https://formulae.brew.sh/cask/herdr-app)。
- **Linux 或 Windows**　請從[官方下載頁](https://herdr.dev/) 選擇對應平台。後面的練習使用 macOS 的 shell 語法。

```bash
brew install --cask herdr-app
```

## 2. 開啟 Desktop，確認能控制終端機

1. 從「應用程式」開啟 **Herdr**。
2. 選本機，開啟一般終端機。看到 `%` 或 `$` 提示字元後，逐行輸入下列指令。

```bash
hc --version
hc ls --table
```

- [ ] 第一行顯示 `hc` 的版本號，代表能找到控制工具。
- [ ] 第二行列出終端機，代表工具能連上背景服務。

**找不到 hc？** 先重新開一個本機終端機，執行 `command -v hc`。如果仍然沒有路徑，請核對[桌面版與 Core 安裝說明](desktop.md)。

**看到 herdr.sock 的錯誤？** 請確認使用的是 `hc ls --table`。單獨輸入 `herdr` 會啟動另一套終端機版。


## 3　準備兩位 AI

在 Herdr.app 的一般終端機逐行檢查。看到版本或使用說明，就表示能找到工具。若某一行出現 `command not found`，只需要補裝那一項。

| 輸入 | 用途 | 找不到時 |
| --- | --- | --- |
| `herdr-app --skill` | 讓 AI 學會操作視窗 | [桌面版設定](desktop.md) |
| `agy --version` | 稍後負責派工的主管 | [安裝 agy](../agy/01-install.md) |
| `opencode --version` | 稍後負責製作成品的助理 | [安裝 OpenCode](../opencode/01-install.md) |

先確認帳號選用的模型與費用。接下來的練習可能多次呼叫模型。第 07 章才會用到 Python、uv 和 Git。

1. 輸入 `agy`，完成登入。進入對話後說「請只回答收到」。等它回答，再用該工具的退出功能回到一般終端機。
2. 輸入 `opencode`，依提示選好可用的模型，問同一句話。看到「收到」後退出。

**過關**　兩邊都真的回過話，而且你知道怎麼回到一般終端機。若看得到版本卻沒有回答，先看[登入與模型問題](help.md)。

---

[學習地圖](README.md)　｜　[卡住了](help.md)　｜　[開店 →](02-basics.md)
