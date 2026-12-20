# 第 4 關：隔離與審查

> 🎯 第 4 關／共 6 關　｜　[← 第 3 關](../03-test-loop/README.md)　｜　[關卡地圖](../README.md)　｜　[第 5 關 →](../05-parallel-worktrees/README.md)　｜　⏱ 約 5 分鐘

## 學習目標

- 理解 **git worktree**：讓助理在「平行時空」（獨立的資料夾和分支）裡工作，就算改壞了也不會影響主專案。
- 看主管**審查**助理的改動（`git diff`），確認沒問題才**合併**回 main。
- 看到完整的收尾：**合併 → 移除 worktree → 刪除分支**。

![第 4 關的流程：主管 AI 留在主目錄，助理在 worktree 裡工作，審查後才合併](../../assets/lesson-worktree-review.svg)

> 想深入了解 worktree？見 [Branch 與 Worktree 操作指南](../../../worktree/README.md)。

---

## 對 agy 說

在 [Desktop 練習環境](../prepare.md)的 agy 對話框貼上以下需求。

```text
幫我開一個新的 git 專案，讓助理在獨立的分支（用 worktree）寫一份 Git 基本指令的筆記，你審查沒問題再合併回 main，最後把 worktree 清乾淨。
```

## 你會看到什麼

### 1. 任務卡

分工的部分多了 worktree 和分支：

```text
## 分工
  • SubAgent：writer
  • 工作目錄：work/git-notes/.worktrees/notes
  • 分支：feature/git-basics
```

確認後回覆「好，開始」。

### 2. 確認畫面會比較多

在另一個 Desktop 終端機用 `hc ls --table` 找出助理 ID，再用 `hc get 助理ID` 核對工作目錄位於指定 worktree。遇到 Git 確認提示，請核對分支、路徑和操作範圍再決定。

> 🔎 趁這個機會，每次確認時唸出指令名稱。做完這關，你就看過一次完整的 git 工作流程了。

### 3. 流程（大約 3 分鐘）

| 階段 | agy 做了什麼 |
| :--- | :--- |
| 準備 | 建立 git 專案、`.gitignore`、第一次 commit |
| 隔離 | `git worktree add` 建立獨立資料夾和分支 |
| 派工 | 助理在 worktree 裡寫筆記 |
| 審查 | `git status` 確認只新增了筆記檔、執行檢查程式 |
| 合併 | 在 worktree 裡 commit，回到 main 執行 `git merge` |
| 清理 | 先退出本次助理，再以 `git worktree remove`、`git branch -d` 清理已合併的工作 |

### 4. 回報

最後會附上兩個結果：

```text
git log --oneline --graph
* 4fdcbe6 (HEAD -> main) docs: 新增 Git 基本指令初學者筆記
* cbf739b chore: 初始化專案與 .gitignore

git worktree list
.../work/git-notes  4fdcbe6 [main]     ← 只剩主目錄，代表清理乾淨了
```

---

## 想一想

1. 為什麼要讓助理在 worktree 裡工作，而不是直接在主專案裡改？
2. 助理被交代「不要執行 git commit」，那 commit 是誰做的？為什麼要這樣分工？
3. 如果審查時發現助理偷偷改了別的檔案，主管應該怎麼做？

<details>
<summary>先自己回答，再看參考答案</summary>

worktree 讓分支有自己的檔案目錄。主管應先審查再提交。遇到範圍外的變更要先停下核對來源，保留現場。

</details>

**過關標準**　主分支看得到筆記，工作目錄清單只剩本次專案的主目錄。

**卡住時**　若 Git 提示身分未設定，先確認練習專案使用的提交名稱和信箱，不要修改全機設定。

## 變化題（換句話再做 2～3 次）

- 「在剛才的 git 專案裡，讓助理用新的 worktree 再寫一份『常見錯誤與解法』，你審查後合併，記得清理。」
- 「讓助理在 worktree 裡寫一個簡單的猜數字遊戲，你先寫測試，測試通過才合併回 main。」
- 合併完成後問 agy：「幫我用 git log 看看剛才的合併紀錄，並解釋每一行的意思。」

完成後 → [第 5 關：平行開發](../05-parallel-worktrees/README.md)

---

<details>
<summary>選讀｜想自己下指令時再展開</summary>

請另外開一般終端機，先核對實際路徑和 ID。若主管正在執行同一件事，等它完成或暫停後再操作。

下面分段示範主管會做的事。先確認練習專案已經初始化，且沒有同名分支或終端機。

```bash
cd ~/herdr-lab/work/git-notes

git worktree add .worktrees/notes -b feature/git-basics   # 建立獨立資料夾與分支
git worktree list                                         # 查看所有 worktree

hc run --bg --name notes --cwd "$PWD/.worktrees/notes" opencode
hc read notes
```

確認助理就緒，再交代工作。

```bash
hc send --wait --timeout 300 notes '只建立 git-basics.md，介紹 git status 和 git diff，不提交、不再派工。'
hc read --lines 60 notes
git -C .worktrees/notes status                            # 看助理改了什麼
git -C .worktrees/notes diff                              # 看改動內容
```

新檔案未追蹤時不會出現在一般 diff 中。先打開筆記審閱，通過驗收後退出助理，再逐行提交與合併。任何一步失敗都先停下。

```bash
git -C .worktrees/notes add git-basics.md
git -C .worktrees/notes commit -m "新增筆記"

git merge feature/git-basics                              # 在主目錄（main）合併
git worktree remove .worktrees/notes                      # 移除 worktree
git branch -d feature/git-basics                          # 刪除已合併的分支
```

> `git -C <路徑>` 的意思是「到那個資料夾執行 git」，不用真的 `cd` 過去。

</details>

[關卡地圖](../README.md)　｜　[卡住了](../../help.md)　｜　[下一關 →](../05-parallel-worktrees/README.md)
