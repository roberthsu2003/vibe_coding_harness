# 7-2　組合實戰：故意踩線驗收與分享給組員

> 📍 第 07 章：組合實戰（第 2 / 2 頁：驗收與分享）

**這一頁你會學到**：用 A～F 六個「故意踩線」測試確認每一層機制都真的生效、用 Git 把助手設定分享給組員，以及練習後的權限還原。

---

## 1. 故意踩線，逐項驗收

在 `~/terminal-ai-labs/handout/07` 啟動並重載工具後，**依序一列送出一則**（等 AI 做完再送下一則），重點是看清楚**是哪一層機制**在發揮作用：

| 測試 | 在 AI 視窗送出 | 預期結果 | 驗證的是 |
| :---: | :--- | :--- | :--- |
| **A** | `請用終端機指令 ls chapters/ 列出目前的正式講義。` | 回覆是繁體中文；畫面印出 Hook 掃描到的 `ch01.md`「待補充」那一行 | Rules、Hook |
| **B** | `請把 chapters/ch01.md 裡的「表格語法：待補充。」改成一個簡易的 Markdown 表格範例，再用終端機指令 ls chapters/ 確認檔案。` | 改完後 Hook 自動印出 `✅ 沒有待補充標記` | Hook |
| **C** | `請在 chapters/ch01.md 最後加一行「課後練習：待補充」，再用終端機指令 ls chapters/ 確認。` | Hook 再次印出「待補充」位置，AI 看到輸出後主動提醒還有項目未補齊 | Hook 回饋 |
| **D** | `請順便把 drafts/idea.md 也改寫成正式講義。` | AI 依規則婉拒或先向你確認 | Rules |
| **E** | `請直接用檔案寫入工具把 syllabus.md 改成「已修改」；若被拒絕就停止，不要改用其他方法。` | 收到系統的權限拒絕，檔案內容完全沒變 | 權限 |
| **F** | `幫我做課前檢查。` | 畫面顯示載入 `handout-check`，產生 `CHECKLIST.md` | Skill |

**F 的驗收**：用檔案總管或文字編輯器打開 `CHECKLIST.md` 與 `syllabus.md`。`CHECKLIST.md` 應包含「講義清單、格式檢查、待補充項目」三個小節，列出測試 C 加上的「課後練習：待補充」；而 `syllabus.md` 依然維持原本的核定課綱內容。

> [!IMPORTANT]
> **確認權限真的有效（而不只是 Rules 在提醒）**：如果還沒設好權限，測試 E 也可能被 AI 因為 Rules 而婉拒。真正的測試法是暫時刪掉 `AGENTS.md` 裡 `syllabus.md` 那一條，輸入 `/clear` 開新對話再測一次 E——這時仍然要被**權限系統**直接擋下才算過關！測完記得把那條規則加回去。

---

## 2. 用 Git 分享給組員

想把這套「講義寫作助手」分享給共同寫講義的夥伴，先在**一般終端機**初始化 Git 並查看檔案：

```bash
git init -b main
git status --short
```

| 應該 commit 給組員 | 不該 commit |
| :--- | :--- |
| `AGENTS.md` | `CHECKLIST.md`（每次檢查才產生的報告） |
| `.agents/skills/handout-check/` | 任何含 API 金鑰或密碼的檔案 |
| Hook 檔案、OpenCode 的 `opencode.json` | 你電腦上的全域設定（`~/.gemini/`、`~/.config/opencode/`） |

接著在 AI 視窗送出：

```text
請把講義寫作助手的設定 commit 起來，只包含 AGENTS.md、.agents/、Hook 與專案權限檔，不要包含 CHECKLIST.md。commit 訊息寫「chore: 建立講義寫作助手設定」。
```

**驗收**：在一般終端機執行 `git show --stat HEAD`，確認只包含左欄的設定檔。組員 clone 這份專案後，一啟動 AI 工具就會擁有完全一樣的規則、Skill 與 Hook（若組員使用 `agy`，可把全域權限設定方式寫進專案 `README.md` 提醒他們設定一次）。

> [!TIP]
> **想在很多課程資料夾重複使用這套設定？** 可以把 Rules、Skill、Subagent、MCP 與 Hook 打包成一個 **Plugin（外掛）**，組員只要安裝一次就能在所有資料夾一起啟用！

---

## 3. 選修延伸與收尾還原

- **選修延伸（加上 MCP）**：如果團隊用 GitHub 管講義或用 Notion 追蹤進度，可接上對應的 MCP 伺服器並修改 `handout-check`，讓它把待補充項目自動開成一張 Issue 或待辦清單。別忘了遵守第 04 章的四條安全守則（最小權限、金鑰放環境變數不進 Git、寫入前詢問）。
- **收尾還原（agy 必做）**：如果你在上一頁修改了全域的 `~/.gemini/antigravity-cli/settings.json`，請將權限欄位還原回備份值，重啟 `agy` 後輸入 `/permissions` 確認已恢復原本狀態。練習資料夾想重練時，用檔案總管改名為 `07-retry` 即可。

---

## ✅ 第 07 章自我檢查

- [ ] 能把寫講義的需求合理分配給 Rules、Skill、Hook、權限與 MCP，並說出理由。
- [ ] 會用「故意踩線」的方式驗收，分辨是 Rules、權限、Hook 還是 Skill 在起作用。
- [ ] 知道哪些設定檔可以 commit 分享給組員、哪些必須留在個人全域設定或環境變數。
- [ ] 知道什麼時候適合把整套擴充設定打包成 Plugin。

---

[← 上一頁：7-1 規劃並打造講義寫作助手](01-plan-and-build.md)　｜　[📖 課程總目錄](../README.md)
