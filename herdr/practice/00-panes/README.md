# 第 0 關：主管如何讀回另一個終端機的結果？

> 🎯 第 0 關／共 6 關　｜　[← 準備篇](../prepare.md)　｜　[關卡地圖](../)　｜　[第 1 關 →](../01-first-subagent/)　｜　⏱ 約 2 分鐘

完成[準備篇](../prepare.md)後，在 Desktop 的 `~/herdr-lab` 啟動 `agy`。

這一關只查檔案清單和 Python 版本。先把「控制終端機」和「請模型寫程式」分開練習，你就能看清楚哪些事只靠 `hc` 就能完成。

![主管用 hc 啟動查詢和讀回結果](../../assets/lesson-pane-control.svg)

## 對 agy 說

```text
請用 hc 另開一個終端機，列出目前練習目錄的檔案和 Python 版本。
不用啟動 OpenCode。先給我任務卡，等我確認再查詢。
完成後請附上終端機 ID、原始輸出和用過的指令。
```

## 怎麼驗收？

1. 確認任務卡只查詢練習目錄，不修改成果檔，再回答「好，開始」。
2. 在 Desktop 另開本機終端機，輸入 `hc ls --all --table`。查詢可能瞬間完成，`--all` 才會包含已結束的紀錄。
3. 找到主管回報的 ID，核對清單、Python 版本與原始輸出。若找不到 Python，應回報錯誤，不能猜版本。

## 想一想

- 為什麼這一關不用 OpenCode？
- 若同時有兩個終端機執行相同的指令，哪個欄位能區分它們？

## 變化題

- 請主管改查練習目錄的完整路徑和日期。
- 請主管分別查詢 Git 和 Python 版本，列出兩次查詢的 ID。

## 🔧 進階：自己下指令（選修）

在 Desktop 的一般 shell 執行。先確認 `inspect` 沒有人使用，若已使用就換名。

```bash
cd ~/herdr-lab
hc ls --table
hc run --bg --name inspect --cwd "$PWD" sh -c 'ls -a && python3 --version'
hc ls --all --table
```

把下面的 `t7` 換成剛才取得的 ID。第一行看退出狀態，第二行看實際輸出。

```bash
hc get t7
hc read t7
```
