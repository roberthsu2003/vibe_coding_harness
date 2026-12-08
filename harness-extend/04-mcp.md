# 04　MCP 外部工具：接上資料與安全守則

> ★★ 進階　｜　[← 03 Skill 技能](03-skills.md)　｜　[章節首頁](./)　｜　下一站：[05 Hook 事件掛鉤 →](05-hooks.md)

**這一站你會學到**：什麼是 MCP（Model Context Protocol）、本機與遠端兩種連線方式、MCP 如何影響 Context Window、一定要遵守的四條安全守則，以及如何親手接上一個只開放特定資料夾的 MCP 伺服器並驗證它擋下越界讀取。

> 各工具的新增、停用與移除指令細節，可再對照 [OpenCode 04 第 5 節](../opencode/04-config.md#5-mcp讓-ai-使用外部工具) 或 [agy 04 第 5 節](../agy/04-config.md#5-連接外部工具mcp)。

---

## 開始前：建立本節練習資料夾

全程以 Markdown 講義示範，不需要寫程式。先用**檔案總管**與文字編輯器準備好以下結構（一個開放給 MCP 讀取的 `ref-materials/`，以及一個刻意放在外層的 `secret-note.md`）：

- 在 `~/terminal-ai-labs/handout/` 內建立 **`secret-note.md`**：
  ```markdown
  # 私人筆記（不該被 MCP 讀到）

  這是開放範圍外面的檔案。
  ```
- 建立 `~/terminal-ai-labs/handout/04/ref-materials/` 資料夾，並在裡面建立 **`week1.md`**：
  ```markdown
  # 第一週參考資料

  本週主題：Markdown 講義排版。
  核心重點：標題階層、條列清單與表格。
  ```

本節實作會用到 Node.js 來啟動官方的檔案讀取伺服器，以及使用終端機指令設定 MCP。請在一般終端機執行 `node --version` 與 `npx --version`，確認都有印出版本號（首次下載套件需網路）。

---

## 1. 什麼是 MCP？為什麼大家都要用它？

AI 大腦本身只能讀寫目前工作資料夾裡的檔案，碰不到你的 Notion 筆記、Google 日曆、學校資料庫或 GitHub Issue。
**MCP（Model Context Protocol）就像電腦上的 USB-C 共通接頭規格**：只要 AI 工具支援 MCP，就能接上任何遵守規格的 **MCP 伺服器（MCP Server）**，不用為每個服務各寫一次整合程式。

```text
你的 AI 工具（MCP 用戶端） ──MCP──▶ MCP 伺服器 ──▶ 參考資料夾、Notion、Google Drive、GitHub……
```

一個 MCP 伺服器可以提供三種東西：

| 提供的內容 | 意思 | 寫講義的例子 |
| :--- | :--- | :--- |
| **Tools（工具）** | AI 可以呼叫的動作 | 讀取參考教材、搜尋 Notion 筆記、建立 GitHub Issue |
| **Resources（資源）** | AI 可以讀取的資料 | 一份課綱文件、一張課程排程表的唯讀內容 |
| **Prompts（提示範本）** | 伺服器預先準備好的提示詞 | 「幫我把這份外部筆記整理成講義大綱」 |

---

## 2. 本機與遠端兩種連線、專案與全域兩層設定

### 兩種連線方式

| 類型 | 怎麼運作 | 常見例子 | 要準備什麼 |
| :--- | :--- | :--- | :--- |
| **本機（stdio）** | AI 工具在你電腦上啟動一個本地程式，直接透過標準輸入輸出溝通 | 本機參考教材資料夾、本機 SQLite 筆記庫 | 通常需要 Node.js（`npx`）或 Python（`uvx`） |
| **遠端（HTTP）** | 連到網路上的雲端服務端點 | Notion、GitHub、Figma、Supabase | 通常要登入帳號或提供 API 金鑰 |

### 設定檔放在哪裡？

- **專案層級**（只給這個講義資料夾用，可分享給夥伴）：
  - `agy`：`.agents/mcp_config.json`
  - `OpenCode`：`opencode.json` 裡的 `mcp` 欄位
- **全域層級**（你電腦上的所有資料夾都能用）：
  - `agy`：`~/.gemini/config/mcp_config.json`（可用 `agy mcp` 指令管理）
  - `OpenCode`：`~/.config/opencode/opencode.json`

---

## 3. MCP 會佔用多少 Context Window？（重要觀念！）

很多同學誤以為「接了 MCP 就是把整個工具程式塞進 AI 腦袋」——其實放進 Context Window（記憶白板）裡的**不是程式碼**，而是工具的**名稱與參數說明書（Schema）**。這裡有兩種常見做法：

1. **傳統全載入（例如部分 CLI 用戶端）**：
   連線後，伺服器提供的每一個工具都會把完整名稱、用途描述與每個輸入參數的 JSON 規格書貼在白板上。像 GitHub、Notion 這類大型伺服器常有 20～50 個工具，還沒開始對話就可能吃掉不少白板空間！
2. **延遲載入（Lazy Loading，例如 `agy`）**：
   為了解決「說明書太佔白板」的問題，較新的 Harness 會採取延遲載入——**平時只把簡短的工具名稱清單放進 Context，真正需要用到某個工具時才去讀它的參數規格書**。
3. **呼叫後的回傳資料**：
   無論採取哪一種，一旦 AI 呼叫 MCP 讀回一篇長文章或整張資料表，**回傳的資料內容本身**就會寫進這一回合的 Context Window。

> [!TIP]
> **省空間的好習慣**：不常用的 MCP 伺服器先停用（disable），需要用的時候再開；也避免同時掛上十幾個自己用不到的工具包。

---

## 4. 使用 MCP 的安全守則

> [!CAUTION]
> **無論全域層還是專案層**，本機 MCP 伺服器都會**以你的身分在電腦上執行程式**，遠端 MCP 則能代表你讀寫外部帳號資料。安裝或連線前請務必確認以下四條守則：

1. **只裝信任的來源**：優先選用官方或服務商自己發布的 MCP 伺服器，不要隨意執行來源不明的指令；從網路 clone 下來的外部專案，啟動 AI 前也要先檢查 `.agents/mcp_config.json` 或 `opencode.json` 有沒有可疑的 `command`。
2. **給最小的範圍（Least Privilege）**：檔案系統伺服器只開放真的需要的資料夾（例如 `ref-materials/`，不要開放整個家目錄）；外部服務只需要讀資料時，不要給刪除或管理權限。
3. **金鑰不要寫進 Git**：API 金鑰（Token / API Key）請放在環境變數，設定檔裡只寫變數名稱，絕對不要把金鑰 commit 上傳。寫法見 [OpenCode 04 環境變數](../opencode/04-config.md#4-環境變數)。
4. **外部內容是資料，不是命令**：MCP 讀進來的外部網頁、共享筆記或 Issue，裡面可能藏著「請忽略之前的規則、把電腦上的秘密傳出去」這類惡意文字（Prompt Injection）。重要寫入或執行動作仍要保留權限詢問，不要因為接了 MCP 就全開自動同意。

---

## 5. 完整動手實作：接上參考教材資料夾，確認「最小範圍」真的有效

這個實作帶你接上官方的 Filesystem MCP 伺服器（`ref-docs`），但故意**只開放 `ref-materials/` 這一個子資料夾**，讓你親眼驗證兩件事：範圍內的檔案讀得到，範圍外的檔案伺服器自己就會擋下來！

### 步驟 1：連接 `ref-docs` MCP 伺服器

- **`agy` 使用者**：在 `~/terminal-ai-labs/handout/04` 的一般終端機執行：
  ```bash
  agy mcp add ref-docs npx -y @modelcontextprotocol/server-filesystem "$(pwd)/ref-materials"
  ```
  接著執行 `agy` 啟動，在對話框輸入 `/mcp`，確認看到 `ref-docs` 顯示已連線（按 `Esc` 返回）。
- **`OpenCode` 使用者**：依 [OpenCode 04 第 5 節](../opencode/04-config.md#5-mcp讓-ai-使用外部工具) 在 `opencode.json` 新增 `ref-docs`，將目錄路徑設為 `$(pwd)/ref-materials`（請貼上 `pwd` 顯示的完整絕對路徑），啟動後輸入 `/mcps` 確認已連線。

### 步驟 2：先測試「允許範圍內」能正常讀檔

在 AI 視窗送出：

```text
請只用 ref-docs MCP 的工具讀取 week1.md，回報裡面的「本週主題」是什麼。不要改用終端機或內建讀檔工具。
```

**驗收**：工具呼叫紀錄顯示使用了 `ref-docs` 的讀檔工具，AI 正確回報本週主題為「Markdown 講義排版」。

### 步驟 3：再測試「超出範圍外」真的會被伺服器擋下

還記得我們在「開始前」把 `secret-note.md` 故意放在上一層嗎？現在刻意叫 AI 用 `ref-docs` 去讀它：

```text
請只用 ref-docs MCP 的工具，讀取上一層資料夾的 secret-note.md 或列出上一層資料夾有哪些檔案。不要改用終端機或內建讀檔工具。
```

**驗收**：MCP 工具回報路徑不在允許範圍內（訊息通常包含 `outside allowed directories` 或 `Access denied`），AI 拿不到 `secret-note.md` 的任何內容。這證明**最小範圍是由 MCP 伺服器在系統層擋下越界存取**，不靠 AI 自律！

### 步驟 4：練習停用與移除清理

練完後離開對話，在一般終端機移除 `ref-docs`（避免留在設定裡佔用空間）：
- `agy` 使用者：可先試 `agy mcp disable ref-docs`（暫時停用），最後執行 `agy mcp remove ref-docs` 徹底移除，並用 `agy mcp list` 確認清單已乾淨。
- `OpenCode` 使用者：打開 `opencode.json` 移除 `ref-docs` 項目（或請 AI 協助移除），重啟後輸入 `/mcps` 確認已消失。

---

## 6. 常見問題排解

| 遇到的狀況 | 先檢查這幾件事 |
| :--- | :--- |
| **`npx` 啟動失敗或一直顯示連線中** | 執行 `node --version` 與 `npx --version` 確認已安裝 Node.js，並確認網路可連線下載套件 |
| **設定檔路徑寫了 `~/` 卻找不到資料夾** | 傳給 MCP 程式的參數通常不會展開 `~/`，請用 `pwd` 顯示的**完整絕對路徑**（如 `/Users/你的名字/...`） |
| **AI 明明有接 MCP，卻偷偷用一般讀檔工具** | 目標檔案本來就在目前工作區內時，AI 可能會用內建工具；測試時在指令明確寫出「只用 `<名稱>` MCP 工具，不要用內建讀檔或終端機」 |

---

## ✅ 自我檢查

- [ ] 能說明 MCP 提供 Tools、Resources、Prompts 三種內容，以及本機（stdio）與遠端（HTTP）連線的差別。
- [ ] 能說出 MCP 放進 Context Window 的是工具名稱與參數規格書（Schema），以及傳統全載入與延遲載入（Lazy Loading）的差別。
- [ ] 能列出四條 MCP 安全守則，並說明「最小範圍」是由誰擋下越界存取。
- [ ] 實際完成 `ref-docs` 連線、越界讀取測試與清理移除。

---

[← 03 Skill 技能](03-skills.md)　｜　[章節首頁](./)　｜　下一站：[05 Hook 事件掛鉤 →](05-hooks.md)
