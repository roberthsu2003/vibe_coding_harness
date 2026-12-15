# 04　實戰情境：一邊工作，一邊驗收

[← 03 觀察 AI 狀態](03-agents.md)　｜　[章節首頁](./)　｜　[05 底層原理 →](05-architecture.md)

沿用前兩章的 Desktop 畫面。**A 是一般 shell，B 是 OpenCode 對話。** 以下三個情境都從 A 下指令。

## 情境 A　AI 說只讀檔，我怎麼核對？

先確認 A 和 B 都在同一個 Git 專案。請 AI 工作前，先在 A 記下原有變更。

```bash
git status --short
git diff -- README.md
```

1. 到 B 請 OpenCode「只讀 README.md，列出前兩個二級標題，不改檔」。
2. 回到 A，等回答完成，再跑一次上面兩行。
3. 比較前後結果。若出現新變更，先查看內容和來源，保留原有工作。

**為什麼要先查一次？** 如果檔案早就有修改，只看最後一次狀態，無法判斷哪些變更發生在這輪工作期間。新檔案也要看 `git status`，一般的 `git diff` 不會列出未追蹤檔案的內容。

## 情境 B　把對話和檢查結果分開

留著 B 的對話，從 A 啟動一個短任務，單獨保存 README 的行數。

1. 執行 `hc ls --table`。如果已有名為 `line-count` 的終端機，換個未使用的名稱。
2. 在 A 執行下面兩行。記下第一行回傳的 ID，再去清單找它。

```bash
hc run --bg --name line-count --cwd "$PWD" wc -l README.md
hc ls --all --table
```

3. 將下方的 `t8` 換成剛才的 ID，查看結果。

```bash
hc get t8
hc read t8
```

**為什麼要加 `--all`？** 計算行數很快。你打開清單時，它可能已經結束。預設清單只列仍在執行的終端機。

## 情境 C　關掉視窗，工作還在嗎？

用一個 30 秒的計時任務做實驗，避免拿重要工作測試。請先確認 `clock-demo` 這個名稱可用。

```bash
hc run --bg --name clock-demo sh -c 'date && sleep 30 && date'
```

1. 記下回傳的終端機 ID，保留啟動它的 A。
2. 在 Mac 點 Desktop 視窗左上角的紅色關閉鈕。若出現結束程序的警告，請取消，核對你關閉的對象。
3. 保持電腦喚醒，等 30 秒後從 Dock 重開 Herdr.app。
4. 在一般終端機執行 `hc ls --all --table`，再用 `hc read t9` 讀取結果。將 `t9` 換成你記下的 ID。

**驗收**　同一個 ID 下應有兩筆時間，前後約差 30 秒。若只看到一筆，先用 `hc get` 查狀態，確認任務是否仍在執行或已中斷。

## 想一想

- 為什麼切換到另一個分頁後，你還能從 A 讀取任務結果？
- 如果這次換成電腦重新開機，還能期待看到第二筆時間嗎？

在[第 05 章](05-architecture.md)找出原因。
