# 05　Hook 事件掛鉤：由系統保證執行的關卡

> ★★ 進階　｜　[← 04 MCP 外部工具](04-mcp.md)　｜　[章節首頁](./)　｜　下一站：[06 組合實戰 →](06-project.md)

**這一站你會學到**：為什麼有了 Rules 還需要 Hook、Hook 與權限（Permissions）的差別、Hook 四大觸發時機如何對應到「一個 Session 內的各個回合（Turn）」、Hook 能做的三件事，以及如何親手做一個每次檢查檔案後自動掃描「待補充」標記的 Hook。

> `agy` 的 `hooks.json` 完整語法與欄位範例，可再搭配閱讀 [agy 06 第 6 節](../agy/06-agents-md.md#6-進階用-hook-強制執行自動化腳本hooksjson)；OpenCode 的外掛事件 API 見 [OpenCode 官方外掛文件](https://opencode.ai/docs/plugins/)。

---

## 開始前：建立本節練習資料夾

全程以 Markdown 講義示範，不需要寫程式。先用**檔案總管**建立練習資料夾 `~/terminal-ai-labs/handout/05`，並用文字編輯器在裡面建立一份留有「待補充」標記的 **`ch01.md`**：

```markdown
# 第一章：認識 Markdown

- 標題用 `#` 表示。
- 表格語法：待補充。
```

先不要啟動 AI，先看完觀念再進第 5 節實作。

---

## 1. 為什麼有了 Rules，還需要 Hook？

| 比較項目 | **Rules（`AGENTS.md`）** | **權限（Permissions）** | **Hook（事件掛鉤）** |
| :--- | :--- | :--- | :--- |
| **本質** | 寫給 AI 看的文字規範 | 系統內建的「允許／詢問／禁止」清單 | **由系統（Harness）在固定時機自動執行的指令** |
| **誰來執行** | AI 自己讀了以後遵守 | Harness 依靜態規則比對攔截 | Harness 直接觸發執行 |
| **可靠度** | **「建議」**：對話太長或規則太多時可能忘記 | **「保證」**：符合規則一定擋下或詢問 | **「保證」**：事件一發生一定執行，AI 跳不過也忘不掉 |
| **佔用 Context？** | 會（一直貼在白板上） | 不會 | 幾乎為零（除非把輸出結果塞回給 AI 看） |
| **最擅長做什麼** | 語言風格、命名慣例、專案介紹 | 固定禁止修改某個檔案、或允許特定指令 | 跑動態檢查腳本、改完檔自動掃描、回合結束前做最後把關 |

> [!TIP]
> **一句話記住差別**：Rules 靠 AI 的「記憶與自制力」，Hook 靠系統的「自動門機制」。只要某件事**「每次一定都要發生、不能賭 AI 記不記得」**，就該交給 Hook！

---

## 2. Hook 的四大觸發時機（對應 Session 與回合）

還記得[第 01 站](01-overview.md#1-先分清楚session一場對話回合turn與-context-window)學過的 **Session（一場對話）** vs **Turn（每一回合）** 嗎？
把這四個常見的 Hook 事件對照進去，觸發時機就會一目了然：

| Hook 事件 | 什麼時候觸發？ | 寫講義時適合做什麼？ |
| :--- | :--- | :--- |
| **`SessionStart`** | **開一個全新 Session 時**（例如剛啟動或 `/clear`） | 印出目前已完成的講義清單、顯示專案進度摘要 |
| **`PreToolUse`** | 同一個回合內，AI **呼叫某個工具之前** | 檢查目標是不是正式課綱 `syllabus.md`，若是就擋下；阻擋危險指令 |
| **`PostToolUse`** | 同一個回合內，AI **呼叫某個工具完成之後** | 掃描講義裡還有沒有「待補充」標記、顯示 `git status` 變更 |
| **`Stop`** | **每一回合（Turn）結束**，AI 做完並準備停下來等你講下一句時 | 發通知提醒你回來看、或再檢查一次任務是否真的達標 |

### 用一個具體例子驗證：一場 5 回合的 Session，各 Hook 觸發幾次？

假設你在同一個 Session（同一場會議）裡，陸續對 AI 送出了 **5 個要求（5 個回合）**：

| 事件 | 總共觸發幾次？ | 為什麼？ |
| :--- | :---: | :--- |
| **`SessionStart`** | **1 次** | 只在剛開這場新 Session 時執行，後續第 2～5 回合不會重跑 |
| **`PreToolUse` / `PostToolUse`** | **看工具呼叫次數** | 某回合 AI 改檔或跑指令 3 次，就觸發 3 次；純文字聊天沒用工具就 0 次 |
| **`Stop`** | **5 次** | 在**每一個回合結束、準備把輸入框還給你時**各觸發 1 次（**不是**等 `/exit` 關閉整個 Session 才觸發！） |

### 用 `matcher` 指定只盯哪個工具

在 `PreToolUse` 與 `PostToolUse` 中，可以用 `matcher` 過濾只在特定工具執行時才觸發（例如 `"matcher": "run_command"` 代表只有執行終端機指令時才觸發；`"matcher": "*"` 代表所有工具都觸發），避免沒事也跑一次腳本。

---

## 3. Hook 能做的三件事

Hook 腳本跑完後，對 AI 工作流程可以產生三種不同力道的影響：

| 作用 | 怎麼運作？ | 寫講義的例子 |
| :--- | :--- | :--- |
| **1. 擋下（Block）** | `PreToolUse` 檢查不通過時直接回傳拒絕，這次工具呼叫根本不會執行 | AI 想覆蓋 `syllabus.md` 時立刻被擋下 |
| **2. 回饋（Feedback / Continue）** | 把腳本的檢查結果送回給 AI 看；或是在 `Stop Hook` 發現未達標時回傳 `continue`，叫 AI **先別停下來，補完再交卷** | 掃出 `ch01.md` 還留著「待補充」，AI 看到輸出後主動提醒或繼續補齊 |
| **3. 旁觀（Observe）** | 只在畫面印出訊息、寫操作紀錄或送桌面通知，不干擾 AI 運作 | 印出目前有異動的檔案清單、完成回合時發出系統提示音 |

這一站的動手實作先從最直覺的「旁觀與印出檢查結果」開始！

---

## 4. 各工具的 Hook 放在哪裡與安全注意事項

| 工具 | 設定方式與檔案位置 | 查看已載入的 Hook |
| :--- | :--- | :--- |
| **`agy`** | 用 JSON 設定：專案 `.agents/hooks.json`；全域 `~/.gemini/config/hooks.json` | 在對話框輸入 `/hooks` |
| **`OpenCode`** | 用 JavaScript／TypeScript 寫成**外掛（Plugin）**，監聽工具前後的事件（見[官方外掛文件](https://opencode.ai/docs/plugins/)） | 在對話框輸入 `/plugins` |

> [!WARNING]
> **無論全域層還是專案層**，Hook 都會**以你的身分在電腦上直接執行指令**。安裝全域設定前請確認來源可信；從網路 clone 下來的外部講義專案，啟動 AI 前也要先打開 `.agents/hooks.json` 或 `.opencode/` 檢查過沒有可疑指令。另外 Hook 腳本要盡量簡短快速，因為每次使用工具都會觸發，跑太慢會讓對話卡住。

---

## 5. 完整動手實作：每次執行檢查後，自動掃描「待補充」標記

我們在 `~/terminal-ai-labs/handout/05` 裝一個名叫 `check-todo` 的 Hook：只要 AI 執行完終端機指令，系統就會自動掃描 `.md` 檔裡還有沒有「待補充」，並直接把結果印出來。

### `agy` 使用者實作步驟

1. **請 AI 建立 `.agents/hooks.json`**：在一般終端機執行 `cd ~/terminal-ai-labs/handout/05` 並啟動 `agy`，送出：
   ```text
   請在這個專案建立 .agents/hooks.json，新增一個叫 check-todo 的 Hook：
   每次你用 run_command 執行完終端機指令後，自動執行 grep -rn "待補充" ../*.md 2>/dev/null || echo "✅ 目前沒有待補充標記"，timeout 設 10 秒。
   （注意：.agents/hooks.json 執行時的工作目錄在 .agents/ 裡面，所以要用 ../*.md 才會掃到專案根目錄的 .md 檔。）
   建立後告訴我要怎麼重新載入與確認。
   ```
2. **重新啟動並確認已載入**：離開（`/exit`）後重新輸入 `agy` 啟動，輸入 **`/hooks`** 確認清單裡有 `check-todo`（按 `Esc` 返回）。
3. **觸發 Hook 並驗收**：在對話框送出：
   ```text
   請用終端機指令 ls -1 *.md 列出目前的講義檔案，並整理成清單。
   ```
   **驗收重點**：
   - 用文字編輯器打開 `.agents/hooks.json`（Mac Finder 按 `Cmd + Shift + .`、Windows 檔案總管勾選「顯示隱藏的項目」可看到 `.agents/`），確認結構為 `PostToolUse`、`matcher` 是 `run_command`。
   - AI 跑完 `ls -1 *.md` 後，畫面上會**自動印出 Hook 的輸出**，指出 `ch01.md` 裡面有一行「`表格語法：待補充。`」。這行不是 AI 自己去查的，而是系統執行 Hook 的結果！
4. **測試暫時停用 Hook**：請 AI 在 `.agents/hooks.json` 的 `check-todo` 加上 `"enabled": false`，重啟 `agy` 後再請它執行一次 `ls -1 *.md`，確認這次不再出現 Hook 輸出。
5. **收尾清理**：請 AI 刪除 `.agents/hooks.json`，重啟後輸入 `/hooks` 確認已清空。

### `OpenCode` 使用者實作步驟

1. **請 AI 依官方文件建立外掛**：在練習資料夾啟動 `opencode`，送出：
   ```text
   請先閱讀 https://opencode.ai/docs/plugins/ ，在這個專案建立一個 OpenCode 外掛 check-todo：
   每次 bash 工具執行完畢後，執行 grep -rn "待補充" *.md 2>/dev/null || echo "✅ 目前沒有待補充標記"，並把結果顯示出來。
   建立後告訴我檔案位置，以及要怎麼重新載入與確認。
   ```
2. **重啟與驗收**：離開並重啟 `opencode`，輸入 `/plugins` 確認看到 `check-todo`，再請 AI 用終端機執行 `ls -1 *.md`，確認畫面出現含 `待補充` 的 Hook 輸出。外掛 API 可能隨版本改變，若載入失敗就把錯誤訊息貼給 AI 請它對照官方文件修正。
3. **收尾清理**：請 AI 刪除剛建立的外掛檔案，重啟後輸入 `/plugins` 確認已消失。

---

## 6. 常見問題排解

| 遇到的狀況 | 先檢查這幾件事 |
| :--- | :--- |
| **建好 `.agents/hooks.json` 卻沒有執行** | 1. 修改 `hooks.json` 後需重啟 `agy`，再用 `/hooks` 確認狀態為啟用<br>2. 確認 `matcher` 有對上工具名稱（例如執行終端機指令是 `run_command`） |
| **在 `agy` 裡掃不到根目錄的 `.md` 檔** | `.agents/hooks.json` 執行的工作目錄是 `.agents/` 資料夾本身，記得路徑要用 `../` 回到專案根目錄（例如 `../*.md` 或 `../chapters/`） |
| **每次用工具都等很久才繼續** | Hook 是同步執行的，請把耗時動作改為精簡指令，並設定合理的 `timeout`（如 `10` 秒） |

---

## ✅ 自我檢查

- [ ] 能說明「建議（Rules）」和「保證（Hook、權限）」的差別。
- [ ] 能分辨 `SessionStart`、`PreToolUse`、`PostToolUse`、`Stop` 四種時機，並說出為什麼一場 5 回合的 Session 中 `SessionStart` 只跑 1 次而 `Stop` 會跑 5 次。
- [ ] 能說出 Hook 的「擋下、回饋、旁觀」三種作用。
- [ ] 實際建立過 `check-todo` Hook 並驗證觸發、停用與移除流程。

---

[← 04 MCP 外部工具](04-mcp.md)　｜　[章節首頁](./)　｜　下一站：[06 組合實戰 →](06-project.md)
