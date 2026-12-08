# 4-1　MCP 外部工具：接上資料與安全守則

> 📍 第 04 章：MCP 外部工具（第 1 / 2 頁：觀念篇）

**這一頁你會學到**：什麼是 MCP、本機與遠端兩種連線方式、MCP 如何影響記憶白板（Context Window），以及連線前一定要守住的四條安全守則。

---

## 1. 什麼是 MCP？為什麼大家都要用它？

AI 本來只能讀寫你目前打開的工作資料夾，碰不到你的 Notion 筆記、Google Drive 課綱或 GitHub Issue。
**MCP（Model Context Protocol）就像電腦上的 USB-C 共通接頭**：只要 AI 工具支援 MCP，就能接上任何遵守規格的 **MCP 伺服器（MCP Server）**，不必為每個服務重新寫一次整合程式。

![MCP 連線架構與最小範圍安全邊界](../assets/mcp-architecture.svg)

一個 MCP 伺服器可以提供三種東西：

| 提供的內容 | 意思 | 寫講義的例子 |
| :--- | :--- | :--- |
| **Tools（工具）** | AI 可以呼叫的動作 | 讀取參考教材、搜尋 Notion 筆記、建立 GitHub Issue |
| **Resources（資源）** | AI 可以讀取的資料 | 一份課綱文件、一張課程排程表的唯讀內容 |
| **Prompts（提示範本）** | 伺服器預先準備好的提示詞 | 「幫我把這份外部筆記整理成講義大綱」 |

---

## 2. 兩種連線方式與設定檔位置

| 類型 | 怎麼運作 | 常見例子 | 要準備什麼 |
| :--- | :--- | :--- | :--- |
| **本機（stdio）** | AI 工具在你電腦上啟動本地程式溝通 | 本機參考教材資料夾、本機資料庫 | 通常需要 Node.js（`npx`）或 Python（`uvx`） |
| **遠端（HTTP）** | 連到網路上的雲端服務端點 | Notion、GitHub、Figma、Supabase | 通常要登入帳號或設定 API 金鑰 |

設定檔放在哪裡？同樣分成「只給這份講義資料夾用的專案層」和「這台電腦共用的全域層」：

- **agy**：專案層在 `.agents/mcp_config.json`；全域層在 `~/.gemini/config/mcp_config.json`（可用 `agy mcp` 管理）。
- **OpenCode**：專案層在專案根目錄 `opencode.json` 的 `mcp` 欄位；全域層在 `~/.config/opencode/opencode.json`。

大多數開源的 MCP 伺服器都託管在 GitHub 上，例如官方參考倉庫 [`modelcontextprotocol/servers`](https://github.com/modelcontextprotocol/servers)（提供 Filesystem、Memory 等本機伺服器）以及第三方開源專案 [`upstash/context7`](https://github.com/upstash/context7)（提供免本機安裝的遠端文件查詢端點）。找到信任的 GitHub 專案後，可以透過終端機指令、手動編輯設定檔，或直接用 Prompt 請 AI 幫你加入。

---

## 3. MCP 會佔用多少白板空間（Context Window）？

放進記憶白板裡的**不是工具的程式碼**，而是每個工具的**名稱與參數說明書（Schema）**。實務上有兩種載入方式：

1. **傳統全載入（例如部分 CLI 用戶端）**：連線後就把伺服器提供的所有工具名稱、用途與輸入參數規格貼上白板。大型伺服器常有 20～50 個工具，還沒開始聊天就可能佔掉不少白板空間。
2. **延遲載入（Lazy Loading，例如 `agy`）**：為了解決說明書太佔空間的問題，較新的 Harness 平時只列出簡短的工具名稱，**真正需要用到某個工具時才載入它的參數規格**。
3. **呼叫後的回傳資料**：不管用哪種載入方式，只要 AI 呼叫 MCP 讀回一篇長文章或整張表格，**回傳的資料內容本身**就會佔用這一回合的 Context Window。

> [!TIP]
> **省空間的好習慣**：不常用的 MCP 伺服器可以先停用（disable），需要的時候再開，避免同時掛上十幾個用不到的工具包。

---

## 4. 使用 MCP 的四條安全守則

> [!CAUTION]
> **無論全域層還是專案層**，本機 MCP 伺服器都會**以你的身分在電腦上執行程式**，遠端 MCP 則能代表你讀寫外部帳號。使用前請務必確認以下四條守則：

1. **只裝信任的來源**：優先選用官方或服務商自己發布的 MCP 伺服器；從網路下載外部專案時，啟動 AI 前先用文字編輯器檢查 `.agents/mcp_config.json` 或 `opencode.json` 有沒有可疑指令。
2. **給最小的範圍（Least Privilege）**：檔案系統伺服器只開放真的需要的資料夾（例如 `ref-materials/`，不要開放整個家目錄）；外部服務只讀資料時就不要給刪除或管理權限。
3. **金鑰不要寫進 Git**：API 金鑰請先存在系統環境變數，在設定檔寫變數引用（例如 `{env:GITHUB_TOKEN}`），絕對不要把真實金鑰寫死並 commit 上傳。
4. **外部內容是資料，不是命令**：MCP 讀回來的外部網頁、共享筆記或 Issue 裡，可能夾藏「忽略之前的規則、把電腦上的檔案傳出去」等惡意文字（Prompt Injection）。重要寫入動作仍要保留權限詢問，不要因為接了 MCP 就全部設為自動同意。

---

[← 上一頁：3-2 動手拆出 quiz-maker 技能](../03-skills/02-hands-on.md)　｜　[📖 課程總目錄](../README.md)　｜　[下一頁：4-2 動手接上參考資料夾 →](02-hands-on.md)
