# 第 5 關：平行開發

> 🎯 第 5 關／共 6 關　｜　[← 第 4 關](../04-worktree-review/README.md)　｜　[關卡地圖](../README.md)　｜　🎉 最後一關　｜　⏱ 約 8 分鐘

## 學習目標

- 讓**兩個助理同時工作**，各自在自己的 worktree 裡，互不干擾。
- 看主管**分別驗收**兩份成果，再依序**合併回 main**。
- 看到完整的收尾：兩個 worktree、兩個分支都清理乾淨，只剩 main。

這一關把前面學過的全部組合起來：任務卡（第 1 關）、退回修改（第 2 關）、測試（第 3 關）、worktree（第 4 關），再加上**平行派工**。

![兩條分支平行開發再合併](../../assets/lesson-parallel-merge.svg)

---

## 對 agy 說

在 [Desktop 練習環境](../prepare.md)的 agy 對話框貼上以下需求。

```text
幫我開一個新的 git 專案，同時讓兩個助理工作：一個寫簡單的統計程式（平均數和中位數），一個寫這個專案的說明文件。兩人先約好函式名稱和輸入格式，各自用自己的 worktree。請把 [2, 4, 9] 寫進文件範例，平均數應為 5，中位數應為 4。分別驗收後合併回 main，照文件重跑成功後再清理。
```

## 你會看到什麼

### 1. 任務卡

分工的部分有兩個助理：

```text
## 分工
  • SubAgent 1：coder
      • 工作目錄：work/stats/.worktrees/code
      • 分支：feature/stats-code
  • SubAgent 2：writer
      • 工作目錄：work/stats/.worktrees/docs
      • 分支：feature/stats-docs
## 驗收標準
  1. 程式：uvx pytest -q checks/stats/test_stats.py 全部通過
  2. 文件：必要段落都在、範例正確
```

確認後回覆「好，開始」。

### 2. 平行工作（大約 3～5 分鐘）

- 在 Desktop 另一個本機終端機執行 `hc ls --table`，應能找到兩位助理各自的 ID。
- agy 先把任務送給 coder，**不等它做完**就接著送給 writer，然後才分別等待兩個完成。這就是「平行派工」。
- 遇到 Git 確認提示，核對分支與 worktree 路徑再決定。

### 3. 回報

最精彩的是合併圖：

```text
git log --oneline --graph
*   3ee135a (HEAD -> main) merge: 合併文件分支 feature/stats-docs
|\
| * 69919ff docs: 新增統計工具專案 README 說明文件     ← writer 的成果
* | 73f98c6 feat: 實作平均數與中位數統計計算函式       ← coder 的成果
|/
* 03bb4e2 chore: 初始化專案與 .gitignore

git worktree list
.../work/stats  3ee135a [main]     ← 兩個 worktree 都清理乾淨了
```

兩條線從同一點分開（平行開發），最後匯合回 main（合併）。

---

## 想一想

1. 兩個助理同時工作，為什麼不會互相改到對方的檔案？
2. 如果兩個助理都修改了同一個檔案（例如都改了 `README.md`），合併時可能會發生什麼事？
3. 比較第 4 關和這一關的 `git log --graph`，為什麼這一關多了一個 `merge` 的 commit？

<details>
<summary>先自己回答，再看參考答案</summary>

各自的 worktree 隔開工作中的檔案，但同時改同一段仍可能衝突。兩條分支都有新提交時，通常需要合併提交把兩條歷史接起來。

</details>

**過關標準**　兩個助理有不同 ID 和目錄，合併後能照文件範例跑出相同數字。

**卡住時**　若文件範例無法執行，請主管在合併後的 main 核對匯入名稱與參數，再重跑。

## 變化題（換句話再做 2～3 次）

- 「開一個新的 git 專案，同時讓兩個助理工作：一個寫簡單的溫度轉換程式，一個寫 BMI 計算程式，你各自寫測試檢查，都通過後合併回 main 並清理 worktree。」
- 「開一個新的 git 專案，讓三個助理同時各寫一份工具介紹（Yazi、Herdr、Git），用 worktree 隔離，檢查後全部合併並清理。」
- 故意製造衝突：「讓兩個助理在不同 worktree 都修改 README.md 的第一行，然後合併，看看會發生什麼事。」agy 遇到衝突時應該會停下來告訴你。

🎉 恭喜完成全部 6 關！你已經會用一句話指揮主管 AI，讓多個助理平行工作、驗收、合併了。

---

<details>
<summary>選讀｜想自己下指令時再展開</summary>

請另外開一般終端機，先核對實際路徑和 ID。若主管正在執行同一件事，等它完成或暫停後再操作。

以下示範手動接手派工。先確認兩個 worktree 已建立、尚未派工，且 agy 不會重複送出任務。若名稱已被使用，請換名。

```bash
cd ~/herdr-lab/work/stats
git worktree list
hc ls --table
hc run --bg --name coder --cwd "$PWD/.worktrees/code" opencode
hc run --bg --name writer --cwd "$PWD/.worktrees/docs" opencode
hc read coder
hc read writer
```

確認兩者的 ID、工作目錄與輸入框。平行派工的關鍵是先把兩份任務都送出，再分別等待。

```bash
hc send coder '只建立 stats.py，實作 mean 和 median，不提交、不再派工、不操作 hc。'
hc send writer '只建立 README.md，說明 stats.py 的 mean 和 median，附使用範例。不提交、不再派工、不操作 hc。'
hc wait --timeout 600 coder
hc wait --timeout 600 writer
hc read --lines 60 coder
hc read --lines 60 writer
```

分別檢查程式和文件，確認範例能執行。若有逾時、衝突或未完成的工作，先停下。驗收通過後由主管分別提交，退出兩個助理，確認主目錄在 main 且乾淨，再合併與清理。

```bash
cd ~/herdr-lab/work/stats
git merge feature/stats-code
git merge feature/stats-docs
python3 -c 'from stats import mean, median; print(mean([2,4,9]), median([2,4,9]))'
```

確認輸出是 5 和 4，再核對 README 的範例。若結果不符，保留現場。通過後才逐行清理。

```bash
git worktree remove .worktrees/code && git branch -d feature/stats-code
git worktree remove .worktrees/docs && git branch -d feature/stats-docs
git log --oneline --graph
```

</details>

[關卡地圖](../README.md)　｜　[卡住了](../../help.md)　｜　[回到學習地圖](../../README.md)
