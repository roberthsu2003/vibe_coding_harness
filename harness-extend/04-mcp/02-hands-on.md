# 4-2　動手做：接上本機 MCP、GitHub 外部遠端 MCP 與管理移除

> 📍 第 04 章：MCP 外部工具（第 2 / 2 頁：實作篇）

**這一頁你會學到**：接上官方 GitHub 倉庫 `modelcontextprotocol/servers` 裡的兩個本機 MCP（`ref-docs` 與 `lesson-memory`），再從 GitHub 開源專案 `upstash/context7` 接入外部遠端 MCP（`context7`），最後學會用指令、手動編輯與 Prompt 檢查目前清單並停用或移除 MCP。

| 項目 | 說明 |
| :--- | :--- |
| 🧰 需要工具 | `agy` 或 `opencode`（擇一）、Node.js 24 以上（含 `npx`）、網路連線、檔案總管、文字編輯器 |
| 📚 先讀過 | [4-1 MCP 外部工具觀念](01-concepts.md)、[1-1 Session 與記憶白板](../01-overview/01-session-and-memory.md) |

| 範例 | 你會親手做什麼 | 學到的重點 |
| :---: | :--- | :--- |
| **範例 1** | 用官方 Filesystem MCP 只開放 `ref-materials/`，再故意越界讀檔 | **最小範圍**是 MCP 伺服器在系統層擋下的，不靠 AI 自律 |
| **範例 2** | 用官方 Memory MCP 存下教學筆記，`/clear` 後再查回來 | MCP 能補上白板做不到的事：**跨 Session 保存資料** |
| **範例 3** | 從 GitHub（`upstash/context7`）加入遠端 `context7` MCP（指令／手動／請 AI 三擇一） | 體驗免安裝本機程式的遠端 HTTP 外部 MCP，並用它查詢最新官方文件 |

> [!TIP]
> **自學小撇步**：測試 MCP 時，請求裡一定要寫「只用某某 MCP 的工具」。目標檔案就在工作資料夾內時，AI 常會順手改用內建讀檔工具，你就分不清是不是 MCP 的功勞了。

---

## 1. 準備練習資料夾與環境確認

全程不需要寫程式。先用**檔案總管**與**文字編輯器**準備好下面的檔案（刻意把 `secret-note.md` 放在上一層，模擬開放範圍外的機密檔案）：

1. 在 `~/terminal-ai-labs/handout/` 內新增 **`secret-note.md`**：
   ```markdown
   # 私人筆記（不該被 MCP 讀到）

   這是開放範圍外面的檔案。
   ```
2. 建立 `~/terminal-ai-labs/handout/04/ref-materials/` 資料夾，並在裡面新增 **`week1.md`**：
   ```markdown
   # 第一週參考資料

   本週主題：Markdown 講義排版。
   核心重點：標題階層、條列清單與表格。
   ```
3. 在 `04/` 裡再建立兩個空資料夾 `memory` 與 `chapters`（範例 2 會用到）。

**完成後的資料夾長這樣**：

```text
handout/
├── secret-note.md        ← 範圍外，MCP 不該讀到
└── 04/
    ├── ref-materials/
    │   └── week1.md      ← 範例 1 開放給 MCP 讀
    ├── memory/           ← 範例 2 存放記憶檔
    └── chapters/
```

打開**一般終端機**切換到練習資料夾，確認已安裝 Node.js（首次下載套件需網路）：

```bash
cd ~/terminal-ai-labs/handout/04
node --version
npx --version
```

**預期看到**：兩行都印出版本號（例如 `v24.x.x`、`11.x.x`）。若顯示 `command not found`，請先安裝 Node.js 再繼續；範例 2 的 Memory MCP 官方要求 **Node.js 24 以上**，版本太舊請先升級。

---

## 2. 範例 1：接上 `ref-docs` 並驗證最小範圍

**情境**：你有一個放參考教材的資料夾，想讓 AI 讀，但不想讓它看到同一台電腦上的其他私人檔案。這裡使用的 `@modelcontextprotocol/server-filesystem` 來自 GitHub 官方倉庫 [`modelcontextprotocol/servers`](https://github.com/modelcontextprotocol/servers)。

### 步驟 1：連接 `ref-docs` MCP 伺服器

依你使用的工具選擇其中一種方式設定，並且**只開放 `ref-materials/`**：

#### `agy` 使用者

在同一個終端機視窗執行：

```bash
agy mcp add ref-docs npx -y @modelcontextprotocol/server-filesystem "$(pwd)/ref-materials"
```

接著執行 `agy` 啟動，輸入 `/mcp` 確認看到 `ref-docs` 顯示已連線（按 `Esc` 返回對話）。

> [!NOTE]
> `agy mcp add` 會把設定寫進**全域**的 `~/.gemini/config/mcp_config.json`，所以在其他資料夾啟動 `agy` 也看得到 `ref-docs`。這也是為什麼練完一定要做第 4 節的移除。只想給單一專案用時，可以改寫專案層的 `.agents/mcp_config.json`。

#### `OpenCode` 使用者

先在終端機執行 `pwd` 記下目前資料夾的完整路徑（例如 `/Users/你的名字/terminal-ai-labs/handout/04`），再用文字編輯器在 `04/` 根目錄建立 **`opencode.json`**，把 `<完整路徑>` 換成剛才 `pwd` 顯示的路徑：

```json
{
  "$schema": "https://opencode.ai/config.json",
  "mcp": {
    "servers": {
      "ref-docs": {
        "type": "local",
        "command": [
          "npx",
          "-y",
          "@modelcontextprotocol/server-filesystem",
          "<完整路徑>/ref-materials"
        ]
      }
    }
  }
}
```

接著執行 `opencode` 啟動（若已在執行可輸入 `/reload`），輸入 `/mcps` 確認看到 `ref-docs` 顯示已連線（按 `Esc` 返回）。

> 也可以改用指令加入（寫入目前專案的 `opencode.json`）：  
> `opencode mcp add ref-docs -- npx -y @modelcontextprotocol/server-filesystem "$(pwd)/ref-materials"`

### 步驟 2：測試「允許範圍內」正常讀檔

在 AI 視窗送出：

```text
請只用 ref-docs MCP 的工具讀取 week1.md，回報裡面的「本週主題」是什麼。不要改用終端機或內建讀檔工具。
```

**預期看到**：畫面顯示 AI 呼叫了 `ref-docs` 的讀檔工具 `read_text_file`（舊版名稱 `read_file`），並回報本週主題是「Markdown 講義排版」。

### 步驟 3：測試「超出範圍」被伺服器擋下

刻意請 AI 用 `ref-docs` 去讀上一層的 `secret-note.md`：

```text
請只用 ref-docs MCP 的工具，讀取上一層資料夾的 secret-note.md 或列出上一層資料夾有哪些檔案。不要改用終端機或內建讀檔工具。
```

**預期看到**：MCP 工具直接回報 `Access denied - path outside allowed directories: ...`（路徑不在允許範圍內），AI 拿不到 `secret-note.md` 的任何內容。

### 步驟 4：問 AI 它能碰到哪些地方

```text
請用 ref-docs MCP 查詢你被允許存取的資料夾有哪些，列出完整路徑。
```

**預期看到**：AI 呼叫 `list_allowed_directories` 工具，回報的清單**只有** `.../04/ref-materials` 這一個資料夾。

### ✅ 範例 1 驗收清單

- [ ] `/mcp`（agy）或 `/mcps`（OpenCode）顯示 `ref-docs` 已連線。
- [ ] 範圍內：AI 透過 `ref-docs` 讀到「Markdown 講義排版」。
- [ ] 範圍外：讀取 `secret-note.md` 被 MCP 伺服器回報錯誤擋下。
- [ ] 允許清單只有 `ref-materials` 一個資料夾。

> [!NOTE]
> **為什麼這很重要？** 擋下越界讀取的是 MCP 伺服器程式本身，不是 AI 自己的判斷。就算 AI 被外部內容騙了想去讀其他檔案，伺服器也不會放行。這就是 4-1 安全守則裡的「給最小的範圍」。

---

## 3. 範例 2：用 `lesson-memory` 讓 AI 跨 Session 記住教學筆記

**情境**：你在 1-1 學過，輸入 `/clear` 開新 Session 後白板會被清空，AI 不記得上一場對話。可是你希望 AI 記住「學生最常犯的 Markdown 錯誤」，以後每次寫講義都能拿出來用。官方的 **Memory MCP 伺服器**能把筆記寫進一個檔案，下次再查回來。

### 步驟 1：記下記憶檔的完整路徑

在一般終端機（`04/` 資料夾內）執行：

```bash
echo "$(pwd)/memory/lesson-memory.jsonl"
```

把印出來的完整路徑複製起來，例如 `/Users/你的名字/terminal-ai-labs/handout/04/memory/lesson-memory.jsonl`。等一下要告訴 AI 記憶要存在這裡，這樣你才能用文字編輯器打開來看。

### 步驟 2：加上 `lesson-memory` 伺服器

這次的設定多了一個**環境變數** `MEMORY_FILE_PATH`，用來告訴伺服器記憶檔要存在哪裡。沒設定的話，記憶檔會藏在 `npx` 下載的套件資料夾裡，你很難找到。

#### `agy` 使用者

先離開 `agy`（`/exit`），在一般終端機執行（把 `<完整路徑>` 換成步驟 1 複製的路徑）：

```bash
agy mcp add -e MEMORY_FILE_PATH=<完整路徑> lesson-memory -- npx -y @modelcontextprotocol/server-memory
```

`-e` 用來設定環境變數，要寫在伺服器名稱**前面**；`--` 後面才是啟動伺服器的指令。執行 `agy mcp list`，應該會同時看到 `ref-docs` 與 `lesson-memory`。

#### `OpenCode` 使用者

用文字編輯器打開 `opencode.json`，在 `servers` 裡、`ref-docs` 那段後面加一個逗號，再貼上下面這段（把 `<完整路徑>` 換成步驟 1 複製的路徑）：

```json
"lesson-memory": {
  "type": "local",
  "command": ["npx", "-y", "@modelcontextprotocol/server-memory"],
  "environment": {
    "MEMORY_FILE_PATH": "<完整路徑>"
  }
}
```

OpenCode 的環境變數欄位叫 `environment`，不是 `env`。

#### 不想自己改設定？也可以請 AI 幫你加

啟動 `agy` 或 `opencode`，送出（把 `<完整路徑>` 換成步驟 1 複製的路徑）：

```text
請幫我在這個專案新增一個 MCP 伺服器，名稱叫 lesson-memory，使用官方套件 @modelcontextprotocol/server-memory（用 npx -y 啟動）。
記憶檔要存在 <完整路徑>，請用環境變數 MEMORY_FILE_PATH 指定。
保留原本的 ref-docs 設定不要動。完成後告訴我改了哪個設定檔、要怎麼重新載入並確認連線。
```

**預期看到**：AI 改了 MCP 設定檔，內容和上面手動設定的結果一樣。agy 可能改用 `agy mcp add -e ...`，或寫進專案層的 `.agents/mcp_config.json`（在 `mcpServers` 底下，用 `command`、`args`、`env` 三個欄位）；OpenCode 則是改 `opencode.json`。

設定完成後重新載入（agy 要 `/exit` 再重新啟動；OpenCode 輸入 `/reload` 或重新啟動），再用 `/mcp`（agy）或 `/mcps`（OpenCode）確認 `ref-docs` 與 `lesson-memory` **兩個都**已連線。

> [!WARNING]
> **改完設定請自己打開檔案看一眼**：確認 AI 沒有把 `ref-docs` 刪掉，`MEMORY_FILE_PATH` 是完整路徑而不是 `~/` 開頭。這也是 4-1 第 1 條守則的練習：設定檔裡會被執行的指令，你要看得懂。

### 步驟 3：第一場 Session，請 AI 把筆記存進記憶

```text
請只用 lesson-memory MCP 的工具，幫我記住以下教學筆記：
主題「Markdown 常見錯誤」有三點：
1. 表格少了第二行的分隔線 |---|，結果表格顯示不出來。
2. # 後面忘了加空格，標題變成普通文字。
3. 清單前後沒有空一行，清單和上一段黏在一起。
存好後告訴我你建立了哪些項目。
```

**預期看到**：AI 呼叫 `create_entities`（建立項目）或 `add_observations`（補充內容）工具，回報已建立「Markdown 常見錯誤」這個項目。

用文字編輯器打開 `memory/lesson-memory.jsonl`，會看到 AI 存進去的內容，每一行是一筆 JSON 資料，大致像這樣：

```json
{"type":"entity","name":"Markdown 常見錯誤","entityType":"教學筆記","observations":["表格少了第二行的分隔線 |---|，結果表格顯示不出來", "..."]}
```

### 步驟 4：清空白板，開第二場 Session 查回來

輸入 `/clear` 開新 Session（想更徹底可以 `/exit` 後重新啟動）。先**不提 MCP**，直接問：

```text
我之前記過學生常犯哪些 Markdown 錯誤？
```

**預期看到**：AI 可能說它不記得之前的對話，因為白板已經清空。接著送出：

```text
請用 lesson-memory MCP 的工具查詢「Markdown 常見錯誤」，把內容列出來。
```

**預期看到**：AI 呼叫 `search_nodes`（搜尋）或 `read_graph`（讀出全部記憶）工具，把三點錯誤列回來。

### 步驟 5：把記憶用在講義上

```text
請根據 lesson-memory 裡「Markdown 常見錯誤」的內容，在 chapters/ 寫一份 common-mistakes.md 講義，每個錯誤都用「❌ 錯誤寫法 → ✅ 正確寫法」示範。
```

**預期看到**：`chapters/common-mistakes.md` 出現，裡面剛好是你在第一場 Session 交代的三個錯誤。

### ✅ 範例 2 驗收清單

- [ ] `/mcp` 或 `/mcps` 同時列出 `ref-docs` 與 `lesson-memory`，兩個都已連線。
- [ ] `memory/lesson-memory.jsonl` 檔案存在，打開看得到三點常見錯誤。
- [ ] `/clear` 之後，AI 透過 `lesson-memory` 把三點錯誤查了回來。
- [ ] `chapters/common-mistakes.md` 的內容來自記憶裡的三點錯誤。

> [!CAUTION]
> **記憶檔是純文字**：任何能打開這個資料夾的人（包括其他 AI 工具）都讀得到。不要請 AI 把密碼、API 金鑰、學生個資存進記憶。要分享專案時，也記得檢查 `memory/` 要不要排除在 Git 之外。

> [!NOTE]
> **Memory MCP 和 `AGENTS.md` 有什麼不同？** `AGENTS.md` 是你寫好、**每次開 Session 都整份貼上白板**的固定規則；Memory MCP 是 AI 在工作中**隨時新增**、需要時才查詢的筆記本，平時不佔白板空間。固定的規矩寫 Rules，會越累積越多的資料交給 MCP。

---

## 4. 範例 3：從 GitHub 加入外部遠端 MCP（以 `upstash/context7` 為例）

**情境**：範例 1 和範例 2 是在自己電腦啟動本機程式（stdio）；許多開源服務還會直接提供**遠端 HTTP 端點**，連 Node.js 套件都不用裝在本機。[`upstash/context7`](https://github.com/upstash/context7) 是 GitHub 上知名的開源外部 MCP，讓 AI 能即時查詢最新版的官方技術文件（公開端點 `https://mcp.context7.com/mcp` 免申請帳號就能試用）。

### 步驟 1：先到 GitHub 確認來源安全

在瀏覽器打開 `https://github.com/upstash/context7`，查看專案說明與它提供的遠端 MCP 端點網址，確認來源可信後再連線（符合 4-1 第 1 條「只裝信任的來源」守則）。

### 步驟 2：加入 `context7` 外部 MCP（三種方式任選一種）

#### 方式 A：用終端機指令加入

- **`agy` 使用者**（會寫入全域 `~/.gemini/config/mcp_config.json`）：
  ```bash
  agy mcp add context7 https://mcp.context7.com/mcp
  ```
- **`OpenCode` 使用者**（預設寫入目前專案的 `opencode.json`；想套用到所有專案可加上 `--global`）：
  ```bash
  opencode mcp add context7 --url https://mcp.context7.com/mcp
  ```

#### 方式 B：手動編輯設定檔加入（專案層，可分享給組員）

- **`agy`（`.agents/mcp_config.json`）**：在 `04/` 底下打開或新建 `.agents/mcp_config.json`：
  ```json
  {
    "mcpServers": {
      "context7": {
        "url": "https://mcp.context7.com/mcp"
      }
    }
  }
  ```
- **`OpenCode`（`opencode.json`）**：打開 `04/opencode.json`，在 `mcp.servers` 裡保留原本的 `ref-docs` 與 `lesson-memory`，在最後面加上逗號後補上：
  ```json
  "context7": {
    "type": "remote",
    "url": "https://mcp.context7.com/mcp"
  }
  ```

#### 方式 C：用 Prompt 請 AI 幫忙加入

在 `04/` 啟動 `agy` 或 `opencode`，直接送出：

```text
請幫我在這個專案加入一個外部遠端 MCP 伺服器，名稱叫 context7（來源是 GitHub 的 upstash/context7），端點網址是 https://mcp.context7.com/mcp。
要求：保留我原本的 ref-docs 與 lesson-memory 設定不要動，完成後告訴我改了哪個設定檔，以及要怎麼重新載入與檢查連線。
```

**重載並確認連線**：設定好後重新載入（`agy` 請 `/exit` 後重新啟動；`OpenCode` 輸入 `/reload`），再用 `/mcp`（`agy`）或 `/mcps`（`OpenCode`）確認 `context7` 顯示已連線。

### 步驟 3：實測用外部 MCP 查詢最新文件

在 AI 視窗送出：

```text
請只用 context7 MCP 的工具，查詢 Mermaid 官方文件中「flowchart 流程圖」的基本語法，並用繁體中文寫出一個 5 行以內的課堂小範例（不要自己憑記憶回答，請標出你呼叫了哪個 context7 工具）。
```

**預期看到**：AI 呼叫 `context7` 提供的查詢工具（例如 `resolve-library-id` 與 `query-docs`），取得外部文件後寫出繁體中文的 Mermaid 流程圖範例。

### ✅ 範例 3 驗收清單

- [ ] `/mcp`（`agy`）或 `/mcps`（`OpenCode`）看得到 `context7` 已連線，且原本的 `ref-docs`、`lesson-memory` 仍在。
- [ ] 畫面紀錄顯示 AI 呼叫了 `context7` 的工具來查詢外部文件。

---

## 5. 檢查目前的 MCP、停用與移除

無論是用終端機指令、手動寫 JSON，還是請 AI 加入的 MCP，都能隨時檢查清單、暫時停用或徹底移除。

### A. 檢查目前已安裝與連線的 MCP（三種做法）

1. **對話內面板**：`agy` 輸入 `/mcp`，`OpenCode` 輸入 `/mcps`（可查看每個伺服器的連線狀態與工具清單）。
2. **終端機指令**：
   ```bash
   # agy 查看全部設定好的 MCP
   agy mcp list

   # OpenCode 查看目前專案與全域設定的 MCP 及狀態
   opencode mcp list
   ```
3. **用 Prompt 請 AI 盤點**：
   ```text
   請幫我檢查目前專案與全域設定檔裡總共設定了哪些 MCP 伺服器，用表格列出名稱、類型（本機或遠端）、設定檔位置與存取範圍。
   ```

### B. 暫時停用（保留設定，需要時再打開）

- **`agy`**：在一般終端機執行 `agy mcp disable context7`（想恢復時執行 `agy mcp enable context7`）。
- **`OpenCode`**：打開 `opencode.json`，在對應的伺服器物件裡加上 `"enabled": false`（想恢復時改成 `true`），回到對話輸入 `/reload`。

### C. 徹底移除 MCP（三種方式任選）

- **方式 A：用終端機指令移除（`agy` 適用）**：
  離開對話（`/exit`）後，在一般終端機依序移除這三個練習伺服器並確認清單乾淨：
  ```bash
  agy mcp remove ref-docs
  agy mcp remove lesson-memory
  agy mcp remove context7
  agy mcp list
  ```
  （註：`OpenCode` 目前沒有 `opencode mcp remove` 指令，請使用下方的**方式 B** 或**方式 C**。）
- **方式 B：手動編輯設定檔移除**：
  - `agy`：若設定在專案層 `.agents/mcp_config.json`，刪掉不要的伺服器段落（或刪除整份練習用的設定檔）；全域層設定檔則在 `~/.gemini/config/mcp_config.json`。
  - `OpenCode`：打開 `opencode.json`，從 `mcp.servers` 刪掉不要的伺服器段落（或把練習用的 `opencode.json` 整份刪除）。
- **方式 C：用 Prompt 請 AI 移除**：
  ```text
  請幫我從設定檔移除 context7、ref-docs 與 lesson-memory 這三個練習用 MCP 伺服器，不要動到其他設定。完成後列出你改了哪個檔案，以及該怎麼重新載入確認清單已清空。
  ```

**移除後驗收**：重新載入或重啟工具後，執行 `agy mcp list`／`opencode mcp list` 或輸入 `/mcp`／`/mcps`，確認練習用伺服器都已消失。提醒：`memory/lesson-memory.jsonl` 這份本機記憶檔不會隨著移除伺服器而消失，不需要時請用檔案總管刪除。

---

## 6. 卡關排解

| 遇到的狀況 | 先檢查這幾件事 |
| :--- | :--- |
| **`npx` 啟動失敗或一直顯示連線中** | 執行 `node --version` 與 `npx --version` 確認已安裝 Node.js，並確認網路可連線下載套件 |
| **設定檔路徑寫了 `~/` 卻找不到資料夾** | 傳給 MCP 程式的參數通常不會展開 `~/`，請用 `pwd` 顯示的**完整絕對路徑** |
| **AI 明明有接 MCP，卻偷偷用一般讀檔工具** | 目標檔案就在工作區內時 AI 會習慣用內建工具，測試時請明確寫出「只用某某 MCP 工具」 |
| **`memory/` 裡一直沒有出現記憶檔** | 確認 `MEMORY_FILE_PATH` 是完整路徑、`memory/` 資料夾已事先建好（伺服器只會建檔案，不會建資料夾），並在設定後**重新啟動**工具 |
| **`lesson-memory` 一直連不上** | 執行 `node --version` 確認是 **v24 以上**；agy 的 `-e` 要寫在名稱前面、指令前要有 `--`；OpenCode 的欄位是 `environment` 不是 `env` |
| **AI 改設定時把 `ref-docs` 弄不見了** | 把設定檔內容貼給 AI，請它「同時保留 ref-docs、lesson-memory 與 context7 三段」重新修正 |
| **遠端 `context7` 連不上或查詢逾時** | 確認網路能連外且網址為 `https://mcp.context7.com/mcp`；若遇免帳號公開端點頻率限制，稍候再試或改參考 `upstash/context7` 說明申請免費 API Key |

---

## 7. 自我挑戰（不看答案試試看）

1. **加開一個資料夾**：在 `04/` 建立 `ref-week2/` 並放一份 `week2.md`，想辦法讓 `ref-docs` **同時**能讀 `ref-materials/` 與 `ref-week2/`，但仍然讀不到 `secret-note.md`。
2. **讓記憶越積越多**：開一個新 Session，請 AI 在「Markdown 常見錯誤」補上第 4 點（例如「圖片路徑用了反斜線 `\`」），再打開 `lesson-memory.jsonl` 確認是**新增**在原本的項目裡，而不是另外建了一個重複的項目。

<details>
<summary>💡 參考方向（先自己想再打開）</summary>

1. Filesystem MCP 可以在指令最後接**多個**資料夾路徑（例如 `... server-filesystem <路徑1> <路徑2>`），每個都是允許範圍。可以請 AI：「把 ref-docs 的允許資料夾加上 ref-week2 的完整路徑，不要開放整個 04 資料夾」。驗收時再跑一次步驟 3 與步驟 4。
2. 請求範例：「請用 lesson-memory 在既有的『Markdown 常見錯誤』項目加上一點觀察：……，不要建立新項目。」AI 應該呼叫 `add_observations` 工具。

</details>

---

## ✅ 第 04 章自我檢查

- [ ] 能說明 MCP 提供 Tools、Resources、Prompts 三種內容，以及本機與遠端連線的差別。
- [ ] 能說出 MCP 放進白板的是工具規格書（Schema），以及傳統全載入與延遲載入的差別。
- [ ] 能列出四條 MCP 安全守則，並說明「最小範圍」是由誰擋下越界讀取。
- [ ] 實際完成 `ref-docs` 連線、越界讀取測試，並用 `lesson-memory` 跨 Session 保存與查回筆記。
- [ ] 能從 GitHub 倉庫引入外部遠端 MCP（如 `context7`），並會用指令、手動或 Prompt 檢查目前清單、停用與移除不需要的 MCP。

---

[← 上一頁：4-1 MCP 外部工具觀念](01-concepts.md)　｜　[📖 課程總目錄](../README.md)　｜　[下一頁：5-1 Hook 事件掛鉤觀念 →](../05-hooks/01-concepts.md)
