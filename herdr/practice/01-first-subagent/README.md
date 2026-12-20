# 第 1 關：第一次派工

> 🎯 第 1 關／共 6 關　｜　[← 第 0 關](../00-panes/README.md)　｜　[關卡地圖](../README.md)　｜　[第 2 關 →](../02-retry/README.md)　｜　⏱ 約 3 分鐘

## 學習目標

- 第一次請主管 AI **把工作交給助理**，而不是自己做。
- 看懂任務卡的四個部分：**要做什麼、分工、驗收標準、派工指示**。
- 看到主管**親自驗收**，而不是只相信助理說「完成」。

![工作循環](../../assets/practice-loop.svg)

---

## 對 agy 說

在 [Desktop 練習環境](../prepare.md)的 agy 對話框貼上以下需求。

```text
找一個助理幫我寫溫度轉換的程式，攝氏轉華氏，寫完你檢查。
```

## 你會看到什麼

### 1. 任務卡（大約 1 分鐘）

這次任務卡多了兩個重點：

```text
## 分工
  • SubAgent：coder（OpenCode，已確認的模型）
  • 工作目錄：work/temperature/
## 驗收標準
  • 函式正確：0°C → 32°F、100°C → 212°F、-40°C → -40°F
  • 檢查指令：uvx pytest -q checks/temperature/test_converter.py
## 派工指示（我會傳給 SubAgent 的原文）
  你是 SubAgent，只負責完成下面的任務，不要執行 hc 或 herdr 指令……
  請在當前目錄下建立 converter.py，實作 celsius_to_fahrenheit……
```

- agy **還沒派工就先寫好了測試**，放在 `checks/temperature/`。
- 「派工指示」是 agy 替你寫的 prompt。你只說了一句話，它展開成一份清楚的工作說明。

確認沒問題後回覆「好，開始」。

### 2. 畫面變化（大約 1～2 分鐘）

1. 在另一個 Desktop 終端機用 `hc ls --table` 找出 `coder` 的 ID。
2. 透過 `hc read coder` 確認收到的任務和任務卡相符。
3. 回到 agy 看 `uvx pytest` 的結果。助理說「完成」後，還需要主管獨立驗收。

### 3. 回報

```text
• 驗收結果：7 passed
• 成果檔案：work/temperature/converter.py
• 驗收測試：checks/temperature/test_converter.py
• 任務卡：tasks/temperature.md
```

---

## 想一想

1. 打開 `checks/temperature/` 裡的測試檔，agy 訂了哪些檢查？你同意這些標準嗎？
2. 為什麼不讓agy 自己寫，而要交給助理？（提示：費用，以及「由另一個人檢查」的好處）
3. 派工指示的第一句寫著「不要執行 hc 或 herdr 指令」。你猜為什麼要特別交代這句？

<details>
<summary>先自己回答，再看參考答案</summary>

三組數字能檢查冰點、沸點與負數。由另一位 AI 實作，讓主管獨立核對結果。禁止再派工可避免助理又開啟其他助理。

</details>

**過關標準**　主管有附測試結果，0、100、−40°C 分別得到 32、212、−40°F。

**卡住時**　若只有「完成」，請主管用原測試檔重跑並貼出結果。

## 變化題（換句話再做 2～3 次）

- 「找助理幫我寫一個計算 BMI 的程式，輸入體重和身高，寫完你檢查。」
- 「找助理寫一個把分數轉成等第的程式：90 分以上 A、80 分以上 B、其他 C。」
- 看到任務卡後**先不要說好**，試著修改它：「驗收標準再加一條：輸入小數也要算對」，看看 agy 怎麼更新任務卡。

完成後 → [第 2 關：不合格就退回](../02-retry/README.md)

---

<details>
<summary>選讀｜想自己下指令時再展開</summary>

請另外開一般終端機，先核對實際路徑和 ID。若主管正在執行同一件事，等它完成或暫停後再操作。

在另一個 Desktop 終端機建立獨立的練習目錄。若名稱或目錄已被使用，請換一個新名稱。

```bash
cd ~/herdr-lab
hc ls --table
mkdir manual && hc run --bg --name lab-coder --cwd "$PWD/manual" opencode
hc get lab-coder
hc read lab-coder
```

確認是剛才啟動的 OpenCode，且輸入框已就緒，再送出任務。

```bash
hc send --wait --timeout 300 lab-coder '只在目前目錄建立 converter.py，實作 celsius_to_fahrenheit(c)。禁止操作 hc 或再派工。'
hc read --lines 60 lab-coder
```

確認檔案內容後，在同一個 shell 測試三個溫度。

```bash
cd ~/herdr-lab/manual && python3 -c 'from converter import celsius_to_fahrenheit as f; print([f(c) for c in (0, 100, -40)])'
```

預期依序是 32、212、−40。若工作逾時，先查看助理畫面，不要直接重送。

</details>

[關卡地圖](../README.md)　｜　[卡住了](../../help.md)　｜　[下一關 →](../02-retry/README.md)
