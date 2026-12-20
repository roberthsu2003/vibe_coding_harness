# 準備篇　用 Herdr Desktop 建立練習環境

[關卡地圖](./README.md)　｜　[第 0 關 →](00-panes/README.md)

在 **Herdr.app 的本機終端機** 做以下設定。看到 `%` 或 `$` 時輸入 shell 指令，啟動 agy 後才貼中文需求。

## 1. 確認工具

第 0 關先確認 Herdr、agy 和 Python。從第 1 關起準備 OpenCode 與 uv，第 4 關起再檢查 Git。第一次使用 `uvx pytest` 可能需要網路下載。

| 工具 | 用途 | 確認指令 |
| :--- | :--- | :--- |
| **Herdr Desktop** | 啟動和查看助理終端機 | `hc --version`、`hc ls --table` |
| **agy**（Antigravity CLI） | 主管 AI（Supervisor），負責理解你的需求、派工、驗收 | `agy --version` |
| **OpenCode** | 助理 AI（SubAgent），負責實際寫程式、寫文件 | `opencode --version` |
| **uv** | 執行 Python 測試（`uvx pytest`），不用另外安裝 pytest | `uv --version` |
| **Git** | 第 4、5 關管理分支與合併 | `git --version` |
| **Python 3** | 執行程式與檢查程式 | `python3 --version` |

安裝方式：

- Herdr Desktop：見 [01 安裝與啟動](../01-install.md)。
- agy：見 [Antigravity CLI 教學](../../agy/README.md)。
- OpenCode：見 [OpenCode 操作指南](../../opencode/README.md)。
- uv：macOS 已有 Homebrew 時可用 `brew install uv`
- Git、Python：macOS 可用 `brew install git python`。

## 2. 確認兩位 AI 可以回答（只做第 0 關可跳過 OpenCode）

1. 輸入 `agy`，依畫面登入，請它「只回覆 OK」。收到回答後退出 agy。
2. 輸入 `opencode`，選擇課堂指定或你已確認可以使用的模型，做相同測試後退出。
3. 回到 shell 執行 `hc --skill`，找出 `hc run`、`hc send` 和 `hc read`。這份說明讓主管知道如何傳送任務。

模型的費用和額度依帳號而定。若只打算使用免費模型，請先核對供應商和模型名稱。

## 3. 複製桌面版主管手冊

練習放在獨立的 `~/herdr-lab`，避免改到教材原檔。若這個資料夾已有其他作品，先換新名稱，後續路徑同步替換。

**只有網頁版教材**　先在一般終端機執行下面兩行，再開啟[主管手冊](GEMINI.md)，複製完整原始文字（GitHub 可用 Raw）。在文字編輯器以純文字存成 `~/herdr-lab/GEMINI.md`，確認副檔名沒有多出 `.txt`，然後跳到第 4 步。

```bash
mkdir -p ~/herdr-lab/tasks ~/herdr-lab/checks ~/herdr-lab/work
cd ~/herdr-lab
```

**已下載整份教材**　在教材專案根目錄逐行執行。第一行請換成自己的專案路徑。

```bash
cd ~/Documents/GitHub/vibe_coding_harness
mkdir -p ~/herdr-lab/{tasks,checks,work}
cp -n herdr/practice/GEMINI.md ~/herdr-lab/GEMINI.md
cd ~/herdr-lab
grep -n 'hc run' GEMINI.md
```

- **第一次練習**　最後一行應顯示 `hc run`。沒有本機教材時，可將[這份手冊](GEMINI.md)的原文儲存為 `~/herdr-lab/GEMINI.md`。
- **以前練過 TUI**　`cp -n` 會保留既有檔案。若手冊還在用 `herdr pane` 或 `herdr agent`，先備份舊檔，再將新版手冊與個人規則合併，重開 agy。

## 4. 啟動主管

```bash
cd ~/herdr-lab
agy
```

在 **agy 對話框** 貼上這段話。

```text
請讀取本目錄的 GEMINI.md，這段對話都依照它處理後續任務。請說明你會如何用 hc 派工、何時等我確認，
以及如何驗收。這次只說明，不建立任務卡、不派工、不改檔。
```

- [ ] 主管知道要等你確認任務卡才派工。
- [ ] 主管能說明用 `hc` 啟動、傳話與讀回結果。
- [ ] 遇到權限提示時，你能核對即將執行的指令、目錄和檔案範圍。

重新開啟 agy 時，請再貼一次上面的提示詞，確認這一輪有讀到手冊。

## 5. 從哪裡看進度？（開始派工後再試）

保留 agy 對話，另開一個 Desktop 本機終端機，執行 `hc ls --table`。找到助理的實際 ID 後，將下面的 `t7` 換成該 ID。

```bash
hc get t7
hc read --lines 60 t7
```

若有登入或權限提示，先讀清楚再決定。逾時時先看畫面，避免重複派工。兩個終端機的位置不影響派工。

[開始第 0 關 →](00-panes/README.md)
