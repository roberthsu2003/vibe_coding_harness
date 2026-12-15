# 01　安裝與第一次啟動

[章節首頁](./)　｜　[下一站：02 基本操作 →](02-basics.md)

**第 01～07 章全程使用 Herdr Desktop。** 已經能從 Dock 開啟 Herdr.app 的同學，直接做第 2 步。原有的終端機版可以保留。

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

## 3. 開始第一個操作練習

保留剛才開啟的 Desktop 視窗。下一章會用同一個視窗再開一個終端機，練習在兩邊切換。

[下一站：02 基本操作 →](02-basics.md)

> 以前使用過 `herdr` 的同學可查閱[兩個版本的差異](desktop.md)。本課只需要 Desktop 和 `hc`。
