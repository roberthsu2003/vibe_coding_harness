# 5-2　動手做：自動掃描「待補充」標記

> 📍 第 05 章：Hook 事件掛鉤（第 2 / 2 頁：實作篇）

**這一頁你會學到**：建立一個名叫 `check-todo` 的 Hook，讓系統每次在 AI 執行完終端機指令後自動掃描講義裡的「待補充」標記，並練習停用與清理。

---

## 1. 準備練習資料夾

全程以寫 Markdown 講義示範，不需要寫程式。先用**檔案總管**建立練習資料夾 `~/terminal-ai-labs/handout/05`，再用**文字編輯器**在裡面建立一份故意留著「待補充」的測試講義 **`ch01.md`**：

```markdown
# 第一章：認識 Markdown

- 標題用 `#` 表示。
- 表格語法：待補充。
```

---

## 2. `agy` 使用者實作步驟

1. **請 AI 建立 `.agents/hooks.json`**：在一般終端機切換進資料夾並啟動 `agy`，送出：
   ```bash
   cd ~/terminal-ai-labs/handout/05
   ```
   ```text
   請在這個專案建立 .agents/hooks.json，新增一個叫 check-todo 的 Hook：
   每次你用 run_command 執行完終端機指令後，自動執行 grep -rn "待補充" ../*.md 2>/dev/null || echo "✅ 目前沒有待補充標記"，timeout 設 10 秒。
   （注意：.agents/hooks.json 執行時的工作目錄在 .agents/ 裡面，所以要用 ../*.md 才會掃到專案根目錄的 .md 檔。）
   建立後告訴我要怎麼重新載入與確認。
   ```
2. **重啟並確認載入**：輸入 `/exit` 離開後再執行 `agy` 啟動，輸入 `/hooks` 確認清單裡有 `check-todo`（按 `Esc` 返回）。
3. **觸發 Hook 並驗收**：送出以下請求（這會觸發 AI 使用終端機工具）：
   ```text
   請用終端機指令 ls -1 *.md 列出目前的講義檔案，並整理成清單。
   ```
   - 用文字編輯器打開 `.agents/hooks.json`（Mac Finder 按 `Cmd + Shift + .`、Windows 檔案總管勾選「顯示隱藏的項目」可看到 `.agents/`），確認結構包含 `PostToolUse` 與 `"matcher": "run_command"`。
   - AI 跑完 `ls -1 *.md` 後，畫面上會**自動印出 Hook 的輸出**，指出 `ch01.md` 裡的「`表格語法：待補充。`」——這不是 AI 自己去查的，而是系統自動執行的結果！
4. **測試暫時停用**：請 AI 在 `.agents/hooks.json` 的 `check-todo` 加上 `"enabled": false`，重啟 `agy` 後再執行一次 `ls -1 *.md`，確認不再出現 Hook 輸出。
5. **收尾清理**：用檔案總管把 `.agents/hooks.json` 刪除，重啟 `agy` 後輸入 `/hooks` 確認清單已清空。

---

## 3. `OpenCode` 使用者實作步驟

1. **請 AI 建立外掛**：在一般終端機切換進 `~/terminal-ai-labs/handout/05` 並啟動 `opencode`，送出：
   ```text
   請先閱讀 https://opencode.ai/docs/plugins/ ，在這個專案建立一個 OpenCode 外掛 check-todo：
   每次 bash 工具執行完畢後，執行 grep -rn "待補充" *.md 2>/dev/null || echo "✅ 目前沒有待補充標記"，並把結果顯示出來。
   建立後告訴我檔案位置，以及要怎麼重新載入與確認。
   ```
2. **重啟與驗收**：離開並重啟 `opencode`，輸入 `/plugins` 確認看到 `check-todo`，再請 AI 執行 `ls -1 *.md`，確認畫面出現含 `待補充` 的 Hook 輸出。若外掛載入失敗，將錯誤訊息貼給 AI 請它對照文件修正。
3. **收尾清理**：請 AI 協助移除剛建立的外掛檔案（或用檔案總管刪除），重啟後輸入 `/plugins` 確認已消失。

---

## 4. 常見問題排解

| 遇到的狀況 | 先檢查這幾件事 |
| :--- | :--- |
| **建好 `.agents/hooks.json` 卻沒有執行** | 修改後需重啟 `agy`，再用 `/hooks` 確認狀態為啟用，且 `matcher` 對上 `run_command` |
| **在 `agy` 裡掃不到根目錄的 `.md` 檔** | `.agents/hooks.json` 的工作目錄是 `.agents/` 本身，路徑要用 `../` 回到專案根目錄 |
| **每次用工具都等很久才繼續** | Hook 是同步執行的，指令要精簡快速並設定合理的 `timeout`（如 `10` 秒） |

---

## ✅ 第 05 章自我檢查

- [ ] 能說明「建議（Rules）」和「保證（Hook、權限）」的差別。
- [ ] 能分辨 `SessionStart`、`PreToolUse`、`PostToolUse`、`Stop` 四種時機，並說出 5 回合對話中各觸發幾次。
- [ ] 能說出 Hook 的「擋下、回饋、旁觀」三種作用。
- [ ] 實際建立過 `check-todo` Hook 並驗證觸發、停用與移除流程。

---

[← 上一頁：5-1 Hook 事件掛鉤觀念](01-concepts.md)　｜　[📖 課程總目錄](../README.md)　｜　[下一頁：6-1 規劃並打造講義寫作助手 →](../06-project/01-plan-and-build.md)
