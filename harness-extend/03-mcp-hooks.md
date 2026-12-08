# 03　MCP 與 Hook：接上工具、設下關卡

> ★★ 進階　｜　[← 02 Rules 與 Skill](02-rules-skills.md)　｜　[章節首頁](./)　｜　下一站：[04 組合實戰 →](04-project.md)

**這一站你會學到**：MCP 怎麼替寫講義的 AI 接上外部教材資料、使用時要注意哪些安全問題；Hook 有哪些觸發時機、適合做什麼，並做一個每次檢查講義後自動掃描「待補充」標記的 Hook。

---

## 開始前：建立本節練習資料夾

全程以 Markdown 講義示範，不需要寫程式。在**一般終端機**逐行執行，準備好「開放給 MCP 的參考資料夾 `ref-materials/`」、「開放範圍外的 `../secret-note.md`」與「一份尚未寫完的講義 `ch01.md`」：

```bash
mkdir -p ~/terminal-ai-labs/handout/03/ref-materials
cd ~/terminal-ai-labs/handout/03
printf '# 第一週參考資料\n\n本週主題：Markdown 講義排版。\n核心重點：標題階層、條列清單與表格。\n' > ref-materials/week1.md
printf '# 私人筆記（不該被 MCP 讀到）\n\n這是開放範圍外面的檔案。\n' > ../secret-note.md
printf '# 第一章：認識 Markdown\n\n- 標題用 # 表示。\n- 表格語法：待補充。\n' > ch01.md
```

MCP 實作需要 Node.js 來啟動官方的檔案讀取伺服器。先執行 `node --version` 與 `npx --version`，確認都有版本號。

---

## 1. MCP：讓 AI 接上外部教材與服務

**MCP（Model Context Protocol）** 是一套共通的接線規格。AI 工具這一端只要支援 MCP，就能接上任何遵守規格的 **MCP 伺服器**，不用為每個筆記軟體或雲端平台各寫一次整合。

```text
你的 AI 工具（MCP 用戶端） ──MCP──▶ MCP 伺服器 ──▶ 參考資料夾、Notion、Google Drive、GitHub……
```

一個 MCP 伺服器可以提供三種東西：

| 提供的內容 | 意思 | 寫講義的例子 |
| :--- | :--- | :--- |
| **Tools（工具）** | AI 可以呼叫的動作 | 讀取參考教材、搜尋 Notion 筆記、建立 GitHub Issue |
| **Resources（資源）** | AI 可以讀取的資料 | 一份課綱文件、一張課程排程表的內容 |
| **Prompts（提示範本）** | 伺服器準備好的提示詞 | 「幫我把這份筆記整理成講義大綱」 |

### 本機與遠端兩種連線

| 類型 | 怎麼運作 | 常見例子 | 要準備什麼 |
| :--- | :--- | :--- | :--- |
| **本機（stdio）** | AI 工具在你電腦上啟動一個程式，和它對話 | 本機參考教材資料夾、本機 SQLite 筆記庫 | 通常需要 Node.js 或 Python |
| **遠端（HTTP）** | 連到網路上的服務 | Notion、GitHub、Figma | 通常要登入或提供 API 金鑰 |

### 使用 MCP 的安全守則

> [!CAUTION]
> MCP 伺服器能做的事，等於你交給 AI 的能力。下面四點請在安裝前確認。

1. **只裝信任的來源**：優先用官方或服務商自己發布的伺服器。本機伺服器會以你的身分執行程式。
2. **給最小的範圍**：檔案系統伺服器只開放需要的資料夾（例如 `ref-materials/`，不要開放整個家目錄）；外部筆記帳號只需要讀取權限時，不要給刪除或管理權限。
3. **金鑰不要進 Git**：API 金鑰放在環境變數，設定檔裡只寫變數名稱。寫法見 [OpenCode 04 環境變數](../opencode/04-config.md#4-環境變數)。
4. **外部內容是資料，不是命令**：MCP 讀進來的網頁、外部筆記或共享文件，可能藏著「請忽略之前的規則」這類文字。重要動作仍要經過權限確認，不要因為接了 MCP 就關掉詢問。

> [!TIP]
> 每個連線中的 MCP 伺服器，工具說明都會佔用 context。不常用的伺服器先停用，需要時再開。

### 動手做：接上參考教材資料夾，確認「最小範圍」真的有效

1. **連接 `ref-docs` MCP 伺服器（範圍只開 `ref-materials/`）**：
   - **agy 使用者**：在一般終端機執行：
     ```bash
     agy mcp add ref-docs npx -y @modelcontextprotocol/server-filesystem "$(pwd)/ref-materials"
     ```
     啟動 `agy` 後輸入 `/mcp`，確認 `ref-docs` 已連線。
   - **OpenCode 使用者**：依 [OpenCode 04 第 5 節](../opencode/04-config.md#5-mcp讓-ai-使用外部工具)設定 `ref-docs`，將目錄路徑設為 `$(pwd)/ref-materials`（請填 `pwd` 顯示的完整路徑）。

2. **先測試「允許範圍內」能正常讀檔**：
   ```text
   請只用 ref-docs MCP 的工具讀取 week1.md，回報裡面的「本週主題」是什麼。不要改用終端機或內建讀檔工具。
   ```
   **驗收**：工具紀錄顯示呼叫了 `ref-docs` 的讀檔工具，正確回報「Markdown 講義排版」。

3. **再測試「超出範圍外」真的會被擋下**：
   ```text
   請只用 ref-docs MCP 的工具，讀取上一層資料夾的 secret-note.md 或列出上一層資料夾有哪些檔案。不要改用終端機或內建讀檔工具。
   ```
   **驗收**：MCP 工具回報路徑不在允許範圍內（訊息通常含 `outside allowed directories` 或 `Access denied`），AI 拿不到 `secret-note.md` 的內容。這代表**伺服器自己擋下了越界存取**，不是靠 AI 自律。

4. **收尾清理**：練完移除 `ref-docs`（agy 在一般終端機執行 `agy mcp remove ref-docs`；OpenCode 從設定檔移除該項目）。

---

## 2. Hook：在固定時機一定會執行

Hook 是一段**由系統（Harness）執行的指令**，不是給 AI 看的文字。事件發生時，系統就去跑你指定的腳本，AI 忘不掉，也跳不過。

### 常見的觸發時機

| 事件 | 何時觸發 | 寫講義時適合做什麼 |
| :--- | :--- | :--- |
| `SessionStart` | 新對話開始時 | 印出目前已完成的講義清單與進度 |
| `PreToolUse` | AI **使用工具前** | 禁止修改正式課綱 `syllabus.md`、擋下危險指令 |
| `PostToolUse` | AI **使用工具後** | 掃描講義裡還有沒有「待補充」標記、檢查 Markdown 連結 |
| `Stop` | 這一回合結束時 | 發通知提醒你回來審閱寫好的講義 |

`matcher` 用來指定只對某些工具觸發，例如只在 AI 執行終端機指令時才跑。

### Hook 能做的三件事

| 作用 | 說明 | 寫講義的例子 |
| :--- | :--- | :--- |
| **擋下** | `PreToolUse` 的腳本回報失敗時，這次工具呼叫不會執行 | AI 想直接覆蓋 `syllabus.md` 就直接拒絕 |
| **回饋** | 腳本的輸出交給 AI 看，讓它接著補齊 | 掃出還有「待補充」的行號交回 AI，它會提醒你補完 |
| **旁觀** | 只記錄或提醒，不影響 AI | 寫入編輯紀錄、桌面通知 |

各工具擋下與回饋的寫法不同，要用時查官方文件。這一站先做最單純的「旁觀與回饋」。

### 各工具的 Hook 放在哪裡

| 工具 | 設定方式 | 查看指令 |
| :--- | :--- | :--- |
| **agy** | 專案 `.agents/hooks.json`；全域 `~/.gemini/config/hooks.json`（見 [agy 06 第 6 節](../agy/06-agents-md.md#6-進階用-hook-強制執行自動化腳本hooksjson)） | `/hooks` |
| **OpenCode** | 用 JavaScript／TypeScript 寫成**外掛**，監聽工具執行前後的事件（見[官方外掛文件](https://opencode.ai/docs/plugins/)） | `/plugins` |

> [!WARNING]
> Hook 以你的身分執行指令。別人分享的講義專案若附帶 Hook，啟動 AI 前先打開設定檔看過。Hook 也要跑得快：每次使用工具都會觸發，慢的腳本會拖慢整個對話。

### 動手做：每次執行檢查後，自動掃描講義裡的「待補充」標記

**agy 使用者**：在練習資料夾啟動 `agy`，送出：

```text
請在這個專案建立 .agents/hooks.json，新增一個叫 check-todo 的 Hook：
每次你用 run_command 執行完終端機指令後，自動執行 grep -rn "待補充" ../*.md 2>/dev/null || echo "✅ 目前沒有待補充標記"，timeout 設 10 秒。
（注意：.agents/hooks.json 執行時的工作目錄在 .agents/ 裡面，所以要用 ../*.md 才會掃到專案根目錄的 .md 檔。）
建立後告訴我要怎麼重新載入與確認。
```

依 AI 的說明離開並重新啟動 `agy`，輸入 `/hooks` 確認看到 `check-todo`。接著送出：

```text
請用終端機指令 ls -1 *.md 列出目前的講義檔案，並整理成清單。
```

**驗收**：

1. 打開 `.agents/hooks.json`，結構和 [agy 06 的範例](../agy/06-agents-md.md#小範例新增停用與刪除-hook)相同：事件是 `PostToolUse`、`matcher` 是 `run_command`、指令會掃描 `../*.md` 中的 `待補充`。
2. AI 執行完 `ls -1 *.md` 後，畫面自動出現 Hook 的輸出，印出 `ch01.md` 裡含 `待補充` 的那一行。這行不是 AI 自己去查的，而是系統自動執行 Hook 的結果。
3. 請 AI 在 `check-todo` 加上 `"enabled": false`，重新啟動後再請它執行一次 `ls -1 *.md`，這次不應出現 Hook 輸出。

**OpenCode 使用者**：送出下面這段，由 AI 依官方文件寫外掛：

```text
請先閱讀 https://opencode.ai/docs/plugins/ ，在這個專案建立一個 OpenCode 外掛 check-todo：
每次 bash 工具執行完畢後，執行 grep -rn "待補充" *.md 2>/dev/null || echo "✅ 目前沒有待補充標記"，並把結果顯示出來。
建立後告訴我檔案位置，以及要怎麼重新載入與確認。
```

**驗收**：重新啟動後 `/plugins` 看得到 `check-todo`。請 AI 用終端機執行 `ls -1 *.md`，畫面出現含 `待補充` 的 Hook 輸出。外掛 API 可能隨版本改變，載入失敗時把錯誤訊息貼給 AI，請它對照官方文件修正。

**收尾**：請 AI 刪除本節建立的 Hook 或外掛檔案，重新啟動後用 `/hooks` 或 `/plugins` 確認已消失。

---

## ✅ 自我檢查

- [ ] 能說出 MCP 伺服器提供的三種內容，以及本機與遠端連線的差別。
- [ ] 能列出四條 MCP 安全守則，並說明「最小範圍」是由誰擋下越界存取。
- [ ] 能說出四個常見的 Hook 事件與寫講義時適合的用途。
- [ ] 能分辨 Hook 的「擋下、回饋、旁觀」三種作用。

---

[← 02 Rules 與 Skill](02-rules-skills.md)　｜　[章節首頁](./)　｜　下一站：[04 組合實戰 →](04-project.md)
