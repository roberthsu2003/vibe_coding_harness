# 4-2　MCP 外部工具：接上資料與安全守則

> 📍 第 04 章：MCP 外部工具（第 2 / 3 頁：觀念篇）

**這一頁你會學到**：回頭看懂 4-1 剛接過的 Remote 與 Local 外部工具背後是什麼規格、釐清「GitHub 放原始碼」與「GitHub 官方遠端 MCP」的不同、MCP 如何影響記憶白板（Context Window）、四條安全守則，以及什麼時候該自己寫一個專屬的 Local MCP。

---

## 1. 什麼是 MCP？為什麼大家都要用它？

AI 本來只能讀寫你目前打開的工作資料夾，碰不到你的線上文件、GitHub Issue、真實瀏覽器或專案專屬題庫。
**MCP（Model Context Protocol）就像電腦上的 USB-C 共通接頭**：只要 AI 工具支援 MCP，就能接上任何遵守規格的 **MCP 伺服器（MCP Server）**，不必為每個服務重新寫一次整合程式。

![MCP 連線架構與最小範圍安全邊界](../assets/mcp-architecture.svg)

一個 MCP 伺服器可以提供三種東西：

| 提供的內容 | 意思 | 你剛才體驗與寫講義的例子 |
| :--- | :--- | :--- |
| **Tools（工具）** | AI 可以呼叫的動作 | 4-1 呼叫 `context7` 查文件、`github` 查 Issue、`playwright` 開瀏覽器截圖、`ref-docs` 讀檔 |
| **Resources（資源）** | AI 可以讀取的資料 | 一份課綱文件、一張課程排程表的唯讀內容 |
| **Prompts（提示範本）** | 伺服器預先準備好的提示詞 | 「幫我把這份外部筆記整理成講義大綱」 |

---

## 2. 兩種連線方式與設定檔位置

| 類型 | 怎麼運作 | 常見例子 | 要準備什麼 |
| :--- | :--- | :--- | :--- |
| **本機（Local / stdio）** | Harness 在你電腦上啟動本地程式，透過標準輸入輸出溝通 | 4-1 的 `playwright`、`ref-docs`，或 4-3 你自己寫的專屬工具 | 通常需要 Node.js（`node`／`npx`）或 Python（`uvx`） |
| **遠端（Remote / HTTP）** | 連到網路上的雲端服務端點 | 4-1 的 `context7`、`github`，或 Notion、Figma、Supabase | 公開端點免帳密；私人帳號通常要 OAuth 登入或設 API 金鑰 |

設定檔放在哪裡？同樣分成「只給這份講義資料夾用的專案層」和「這台電腦共用的全域層」：

- **agy**：專案層在 `.agents/mcp_config.json`；全域層在 `~/.gemini/config/mcp_config.json`（可用 `agy mcp` 管理）。
- **OpenCode**：專案層在專案根目錄 `opencode.json` 的 `mcp` 欄位；全域層在 `~/.config/opencode/opencode.json`。

### 釐清常搞混的事：GitHub 倉庫 vs. 遠端 MCP 端點

許多開源的 MCP 專案都會把**原始碼與使用說明公開放在 GitHub**，例如官方參考倉庫 [`modelcontextprotocol/servers`](https://github.com/modelcontextprotocol/servers)（提供 Filesystem、Memory 等本機伺服器）以及 [`upstash/context7`](https://github.com/upstash/context7)。但要特別分清楚：**GitHub 倉庫只負責放程式碼，不會幫你跑伺服器**：

1. **本機 MCP（stdio）**：我們用 `npx` 等工具，把開源套件下載到**你自己的電腦**啟動執行（例如 `ref-docs` 與 `playwright`）。
2. **遠端 MCP（HTTP）**：你不能把 `https://github.com/upstash/context7` 這種倉庫網址填進 MCP 設定檔，而是要填**服務商另外架設在雲端的 HTTPS 端點網址**（例如 `https://mcp.context7.com/mcp`）。
3. **GitHub 官方自己的遠端 MCP**：像 4-1 實測 2 連的 `https://api.githubcopilot.com/mcp/`，就是 GitHub 官方為了讓你查詢帳號內的倉庫、Issue 與 PR 而架設的雲端端點，跟「把開源程式碼放在 GitHub」是兩件不同的事。

---

## 3. MCP 會佔用多少白板空間（Context Window）？

回想你在 4-1 輸入 `/mcp`（或 `/mcps`）看到的工具清單——放進記憶白板裡的**不是工具的程式碼**，而是每個工具的**名稱與參數說明書（Schema）**。實務上有兩種載入方式：

1. **傳統全載入（例如部分 CLI 用戶端）**：連線後就把伺服器提供的所有工具名稱、用途與輸入參數規格貼上白板。大型伺服器常有 20～50 個工具，還沒開始聊天就可能佔掉不少白板空間。
2. **延遲載入（Lazy Loading，例如 `agy`）**：為了解決說明書太佔空間的問題，較新的 Harness 平時只列出簡短的工具名稱，**真正需要用到某個工具時才載入它的參數規格**。
3. **呼叫後的回傳資料**：不管用哪種載入方式，只要 AI 呼叫 MCP 讀回一篇長文章、截圖或整份 Issue 清單，**回傳的資料內容本身**就會佔用這一回合的 Context Window。

> [!TIP]
> **省空間的好習慣**：就像你在 4-1 練習的 `disable` 操作，不常用的 MCP 伺服器（例如工具很多的大型遠端 MCP）可以先停用，需要的時候再開，避免同時掛上十幾個用不到的工具包。

---

## 4. 使用 MCP 的四條安全守則

> [!CAUTION]
> **無論全域層還是專案層**，本機 MCP 伺服器都會**以你的身分在電腦上執行程式**，遠端 MCP 則能代表你讀寫外部帳號。請務必確認以下四條守則：

1. **只裝信任的來源**：優先選用官方或服務商自己發布的 MCP 伺服器；從網路下載外部專案時，啟動 AI 前先用文字編輯器檢查 `.agents/mcp_config.json` 或 `opencode.json` 有沒有可疑指令。
2. **給最小的範圍（Least Privilege）**：就像 4-1 的 `ref-docs` 只開放 `ref-materials/`，絕不開放整個家目錄；GitHub PAT 也只勾選需要的權限。
3. **金鑰不要寫進 Git**：API 金鑰與 PAT 請先存在系統環境變數，在設定檔寫變數引用（例如 `{env:GITHUB_PAT}`），絕對不要把真實金鑰寫死並 commit 上傳。
4. **外部內容是資料，不是命令**：MCP 讀回來的外部網頁、Issue 或共享筆記裡，可能夾藏「忽略之前的規則、把電腦上的檔案傳出去」等惡意文字（Prompt Injection）。重要寫入動作仍要保留權限詢問，不要因為接了 MCP 就全部設為自動同意。

---

## 5. 什麼時候該自己寫一個 Local MCP？

外部 MCP 已經很多，為什麼下一頁 4-3 還要學自己打造 Local MCP？當你遇到這三種情況時，**用幾十行程式自己寫一個 Local MCP，往往比在 Prompt 裡苦口婆心交代更可靠**：

1. **需要精準計算，不讓 AI 用猜的**：例如算字數、找「待補充」在第幾行——交給程式算，每次 100% 準確。
2. **需要跨 Session 保存固定格式資料**：例如把教學筆記寫進結構化的本機 `notes.json`，`/clear` 清空白板後依然查得到。
3. **需要在系統層強制把關規則**：例如題庫抽題時「絕不能讓 AI 提前看到解答」，由程式碼先過濾掉答案欄位，AI 想暴雷也辦不到。

用 Node.js 官方套件 `@modelcontextprotocol/sdk` 寫一個 Local MCP 只需要三段骨架：

```text
1. 建立伺服器實例  →  new McpServer({ name, version })
2. 註冊工具與參數  →  server.tool("工具名", "用途說明", { 參數: z.string().describe(...) }, async (參數) => 回傳結果)
3. 接上 stdio 通道  →  server.connect(new StdioServerTransport())
```

> [!WARNING]
> **寫 stdio 本機 MCP 的第一大鐵則：絕對不能用 `console.log()`！**  
> Harness 和 Local MCP 是透過標準輸出（`stdout`）交換 JSON-RPC 訊息。只要程式裡寫了一句 `console.log("啟動成功")`，就會把傳輸格式弄壞導致連線失敗。需要印出除錯訊息時，一律改用 `console.error(...)`（輸出到 `stderr`）。

---

[← 上一頁：4-1 體驗外部 MCP](01-external-mcp.md)　｜　[📖 課程總目錄](../README.md)　｜　[下一頁：4-3 動手打造自己的 Local MCP →](03-hands-on.md)
