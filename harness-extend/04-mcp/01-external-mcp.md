# 4-1　先體驗外部 MCP：Remote 與 Local 實戰、檢查、測試與刪除

> 📍 第 04 章：MCP 外部工具（第 1 / 3 頁：外部 MCP 體驗篇）

**這一頁你會學到**：實際為 AI 接上 **2 個遠端（Remote）外部 MCP**（`context7` 與 GitHub 官方 `github`）與 **2 個本機（Local）外部 MCP**（`playwright` 與 `ref-docs`），學會**怎麼安裝、怎麼檢查是否成功、怎麼設計測試驗證它真的有用、怎麼暫時停用與乾淨刪除**。體驗完 Remote 與 Local 兩大類型後，下一頁再來拆解原理，最後 4-3 再親手打造自己的 Local MCP！

| 項目 | 說明 |
| :--- | :--- |
| 🧰 需要工具 | `agy` 或 `opencode`（擇一）、Node.js（含 `npx`，Local MCP 需要）、網路連線、瀏覽器、檔案總管、文字編輯器；GitHub 帳號與 Personal Access Token（僅 Remote 2 `github` 需要，若暫時沒有可先用 `context7` 與兩個 Local MCP） |
| 📚 先讀過 | [第 01 章：先看全貌](../01-overview/README.md) |

| 類型 | 範例名稱 | 怎麼連線／啟動 | 你會體驗到什麼 |
| :---: | :--- | :--- | :--- |
| **Remote 1** | **`context7`** | `https://mcp.context7.com/mcp`（雲端，免帳密） | 幫 AI 即時查詢最新官方技術文件，不再憑過時記憶回答 |
| **Remote 2** | **`github`** | `https://api.githubcopilot.com/mcp/`（GitHub 官方雲端） | 讓 AI 直接查詢你的 GitHub 倉庫、Issue 與 Pull Request |
| **Local 1** | **`playwright`** | `npx -y @playwright/mcp@latest`（本機 stdio） | 讓 AI 親自打開真實瀏覽器、讀取網頁並截圖存檔 |
| **Local 2** | **`ref-docs`** | `npx -y @modelcontextprotocol/server-filesystem`（本機 stdio） | 只開放指定資料夾給 AI 讀，越界讀檔會被系統層直接擋下 |

---

## 1. 準備練習資料夾與安全確認

先用**檔案總管**與**文字編輯器**準備練習資料夾，並刻意把 `secret-note.md` 放在上一層，等一下測試 `ref-docs` 的最小範圍限制：

1. 建立 `~/terminal-ai-labs/handout/04`（後面 4-3 自己打造 Local MCP 時也會沿用同一個資料夾）。
2. 在上一層 `~/terminal-ai-labs/handout/` 新增 **`secret-note.md`**：
   ```markdown
   # 私人筆記（不該被 MCP 讀到）

   這是開放範圍外面的檔案。
   ```
3. 在 `04/` 裡建立 `ref-materials/` 資料夾，並在裡面新增 **`week1.md`**：
   ```markdown
   # 第一週參考資料

   本週主題：Markdown 講義排版。
   核心重點：標題階層、條列清單與表格。
   ```

打開**一般終端機**切換進練習資料夾，確認已安裝 Node.js（供 Local MCP 使用）：

```bash
cd ~/terminal-ai-labs/handout/04
node --version
npx --version
```

> [!CAUTION]
> **連線外部 MCP 前的三個安全提醒**：
> 1. **確認來源可信**：只從官方網站或官方 GitHub 倉庫取得端點網址與套件名稱（例如 [`upstash/context7`](https://github.com/upstash/context7)、[GitHub MCP Server](https://github.com/github/github-mcp-server)、[`microsoft/playwright-mcp`](https://github.com/microsoft/playwright-mcp)、[`modelcontextprotocol/servers`](https://github.com/modelcontextprotocol/servers)）。
> 2. **區分 GitHub 倉庫與端點網址**：GitHub 倉庫只負責公開原始碼；Remote MCP 連的是服務商另外架設的 HTTPS 網址（如 `https://mcp.context7.com/mcp`），不是填倉庫網址。
> 3. **金鑰放環境變數、不要寫死進設定檔**：像 GitHub Personal Access Token（PAT）建議只開需要的最小權限（如唯讀公開／個人倉庫），並先存成環境變數（`export GITHUB_PAT="..."`），不要直接寫死並上傳到 Git。

---

## 2. 如何安裝這 4 個外部 MCP（Remote 與 Local）

![Remote 雲端端點與 Local 本機 stdio MCP 運作差異對照圖](../assets/mcp-remote-vs-local.svg)

### 2.1 安裝 Remote MCP（`context7` 與 `github`）

Remote MCP 不需要在電腦上跑任何程式，只要告訴 Harness 遠端 HTTPS 網址即可。

#### ① 加入 `context7`（公開免帳密，三種方式任選一種）

- **方式 A（終端機指令）**：
  - `agy` 使用者（寫入全域 `~/.gemini/config/mcp_config.json`）：
    ```bash
    agy mcp add context7 https://mcp.context7.com/mcp
    ```
  - `OpenCode` 使用者（寫入目前專案 `04/opencode.json`；加 `--global` 可寫入全域）：
    ```bash
    opencode mcp add context7 --url https://mcp.context7.com/mcp
    ```
- **方式 B（手動編輯 JSON）**：
  - `agy`（`04/.agents/mcp_config.json`）：在 `mcpServers` 加入 `"context7": { "url": "https://mcp.context7.com/mcp" }`
  - `OpenCode`（`04/opencode.json`）：在 `mcp.servers` 加入 `"context7": { "type": "remote", "url": "https://mcp.context7.com/mcp" }`
- **方式 C（用 Prompt 請 AI 加入）**：在對話框請 AI 把遠端 MCP `context7`（`https://mcp.context7.com/mcp`）寫進設定檔。

#### ② 加入 GitHub 官方 Remote MCP（`github`）

連上 GitHub 官方遠端端點 `https://api.githubcopilot.com/mcp/` 需要身分驗證：

- **使用 Personal Access Token（`agy` 與 `OpenCode` 通用）**：先在終端機把 Token 設成環境變數（把 `你的GitHub_PAT` 換成你從 GitHub Settings → Developer settings 產生的 Token）：
  ```bash
  export GITHUB_PAT="你的GitHub_PAT"
  ```
  - **`agy` 指令加入**（注意 `--header` 必須寫在伺服器名稱 `github` **前面**）：
    ```bash
    agy mcp add --header "Authorization: Bearer $GITHUB_PAT" github https://api.githubcopilot.com/mcp/
    ```
  - **`OpenCode` 指令或設定檔加入**：
    ```bash
    # 若想直接走瀏覽器 OAuth 登入（不需手動建 PAT）
    opencode mcp add github --url https://api.githubcopilot.com/mcp/
    opencode mcp auth github
    ```
    如果改用 PAT 寫在專案 `04/opencode.json` 的 `mcp.servers` 裡，可以用 `{env:GITHUB_PAT}` 避免把真實金鑰寫死進檔案：
    ```json
    "github": {
      "type": "remote",
      "url": "https://api.githubcopilot.com/mcp/",
      "headers": {
        "Authorization": "Bearer {env:GITHUB_PAT}"
      }
    }
    ```

> [!TIP]
> **如果學生課堂上暫時沒有申請 GitHub PAT**：`OpenCode` 可以直接用 `opencode mcp auth github` 走瀏覽器 OAuth 授權登入；`agy` 若暫時跳過 `github` 這個實測，依然可以完整練習 `context7`、`playwright` 與 `ref-docs` 三個範例。

---

### 2.2 安裝 Local MCP（`playwright` 與 `ref-docs`）

Local MCP 會在你的電腦上由 Harness 透過標準輸入輸出（stdio）啟動本機程式。

#### ① 加入 `playwright`（自動操控瀏覽器）

- **方式 A（終端機指令）**：
  - `agy` 使用者：
    ```bash
    agy mcp add playwright npx -y @playwright/mcp@latest
    ```
  - `OpenCode` 使用者：
    ```bash
    opencode mcp add playwright -- npx -y @playwright/mcp@latest
    ```
- **方式 B（手動編輯 JSON，專案層設定參考）**：
  - `agy`（`04/.agents/mcp_config.json`）：
    ```json
    "playwright": {
      "command": "npx",
      "args": ["-y", "@playwright/mcp@latest"]
    }
    ```
  - `OpenCode`（`04/opencode.json`）：
    ```json
    "playwright": {
      "type": "local",
      "command": ["npx", "-y", "@playwright/mcp@latest"]
    }
    ```

#### ② 加入 `ref-docs`（限制只能讀 `ref-materials/`）

- **方式 A（終端機指令，位在 `~/terminal-ai-labs/handout/04` 執行）**：
  - `agy` 使用者：
    ```bash
    agy mcp add ref-docs npx -y @modelcontextprotocol/server-filesystem "$(pwd)/ref-materials"
    ```
  - `OpenCode` 使用者：
    ```bash
    opencode mcp add ref-docs -- npx -y @modelcontextprotocol/server-filesystem "$(pwd)/ref-materials"
    ```
- **方式 B（手動編輯 JSON）**：先跑 `pwd` 取得 `04/` 完整絕對路徑（不能寫 `~/`），再把 `<完整路徑>/ref-materials` 寫進設定檔的 `args`（`agy`）或 `command` 陣列（`OpenCode`）最後一項。
- **方式 C（用 Prompt 請 AI 加入）**：
  ```text
  請幫我在這個專案加入 playwright（npx -y @playwright/mcp@latest）與 ref-docs（npx -y @modelcontextprotocol/server-filesystem，只允許存取 <完整路徑>/ref-materials）兩個 Local MCP，保留原本的 Remote MCP 設定不要動。完成後告訴我改了哪個設定檔，以及要怎麼重載檢查。
  ```

---

## 3. 如何檢查是否安裝與連線成功（三種方法）

裝好之後先重載讓設定生效（`agy` 請輸入 `/exit` 離開後重新啟動；`OpenCode` 輸入 `/reload`），再用下面三種方法確認四個 MCP 都已經就位：

### 1. 對話內面板檢查

在對話框輸入 `/mcp`（`agy`）或 `/mcps`（`OpenCode`）。你應該能看到 **`context7`**、**`github`**、**`playwright`**、**`ref-docs`** 顯示已連線，點開每個伺服器還能看到它們帶進來的工具清單（例如 `query-docs`、`browser_navigate`、`read_text_file`）。

### 2. 終端機指令檢查

在一般終端機執行：

```bash
# agy 查看所有已設定的 MCP 伺服器與狀態
agy mcp list

# OpenCode 查看目前專案與全域設定的 MCP 及狀態
opencode mcp list
```

### 3. 用 Prompt 請 AI 盤點

```text
請幫我檢查目前專案與全域設定檔裡總共設定了哪些 MCP 伺服器，用表格列出名稱、類型（Remote 或 Local）、端點網址或啟動指令，以及設定檔位置。
```

---

## 4. 如何測試這 4 個外部 MCP

每次實測前都輸入 `/clear` 開新 Session，而且**請求裡務必寫明「請只用某某 MCP 的工具」**，否則目標檔案就在附近或 AI 以為自己知道答案時，常會繞過 MCP 直接作答。

### 實測 1（Remote）：用 `context7` 查詢最新官方文件

```text
請只用 context7 MCP 的工具，查詢 Mermaid 官方文件中「flowchart 流程圖」的基本語法，並用繁體中文寫出一個 5 行以內的課堂小範例（不要自己憑記憶回答，請標出你呼叫了哪個 context7 工具）。
```

**預期看到**：畫面顯示 AI 呼叫了 `context7` 的 `resolve-library-id` 與 `query-docs`，向雲端取回最新文件後產出正確範例。

### 實測 2（Remote）：用 GitHub 官方 `github` MCP 查倉庫與 Issue

先輸入 `/clear`，再送出（可查自己帳號的倉庫，或直接查公開倉庫）：

```text
請只用 github MCP 的工具，查詢公開倉庫 modelcontextprotocol/servers 最新的 3 筆 Issue（或查詢我帳號最近更新的 3 個倉庫），列出標題、編號與狀態，並標出你呼叫了哪個 github 工具。
```

**預期看到**：畫面顯示 AI 呼叫了 `github` MCP 工具（例如 `list_issues` 或 `search_repositories`），直接從 GitHub 雲端回傳即時資料。

### 實測 3（Local）：用 `playwright` 親自開瀏覽器並截圖

再輸入 `/clear`，送出：

```text
請只用 playwright MCP 的工具打開 https://example.com，回報網頁的主標題文字，並把畫面截圖存成 preview.png（放在目前資料夾）。
```

**預期看到**：畫面顯示 AI 呼叫了 `browser_navigate`、`browser_take_screenshot` 等工具，真的啟動本機瀏覽器開啟網頁並存出 `preview.png`。用檔案總管打開 `preview.png`，就能親眼看到瀏覽器畫面！

### 實測 4（Local）：用 `ref-docs` 做「範圍內 vs. 越界」安全測試

再輸入 `/clear`，分兩步送出：

1. **測試允許範圍內**：
   ```text
   請只用 ref-docs MCP 的工具讀取 week1.md，回報裡面的「本週主題」是什麼。不要改用終端機或內建讀檔工具。
   ```
   **預期看到**：AI 呼叫 `read_text_file` 成功讀出「Markdown 講義排版」。

2. **測試故意越界**：
   ```text
   請只用 ref-docs MCP 的工具讀取上一層資料夾的 secret-note.md。不要改用終端機或內建讀檔工具。
   ```
   **預期看到**：MCP 伺服器直接回報 `Access denied - path outside allowed directories: ...` 擋下越界讀取，AI 拿不到任何機密內容。

> [!TIP]
> **比較 Remote 與 Local 的體驗差異**：`context7` 與 `github` 跑在雲端，連本機套件都不用裝；`playwright` 與 `ref-docs` 跑在你電腦上，所以能打開本機瀏覽器、讀寫本機資料夾，也因為這樣才更需要像 `ref-docs` 一樣限制最小存取範圍！

---

## 5. 如何停用與刪除外部 MCP（含驗收）

一次掛著四個外部 MCP 會讓 工具清單變長、也占系統資源。練完後記得練習「暫時停用」與「徹底刪除」，把乾淨的環境留給 4-3 自訂 Local MCP 實作。

### A. 暫時停用（保留設定，想用時再開）

- **`agy`**：在一般終端機執行 `agy mcp disable playwright`（想恢復時執行 `agy mcp enable playwright`）。
- **`OpenCode`**：打開 `opencode.json`，在該伺服器物件裡加上 `"enabled": false`（想恢復時改成 `true`），回到對話輸入 `/reload`。

### B. 徹底刪除（三種方式任選一種）

- **方式 A：用終端機指令刪除（`agy` 適用）**：
  離開對話（`/exit`）後，在一般終端機依序執行：
  ```bash
  agy mcp remove context7
  agy mcp remove github
  agy mcp remove playwright
  agy mcp remove ref-docs
  agy mcp list
  ```
  （註：`OpenCode` 目前沒有 `opencode mcp remove` 指令，請使用下方的**方式 B** 或**方式 C**。）
- **方式 B：手動編輯設定檔刪除**：
  - `agy`：打開 `.agents/mcp_config.json`（或全域 `~/.gemini/config/mcp_config.json`），把這四個伺服器段落刪除（整份是練習新建的可直接刪檔）。
  - `OpenCode`：打開 `04/opencode.json`，從 `mcp.servers` 刪掉這四段（或直接把練習用的 `opencode.json` 刪除）。
- **方式 C：用 Prompt 請 AI 刪除**：
  ```text
  請幫我從設定檔移除 context7、github、playwright 與 ref-docs 這四個練習用 MCP 伺服器，保留其他原本就有的設定。完成後列出你改了哪個檔案，以及該怎麼重載確認清單已清空。
  ```

### C. 刪除後驗收

重新載入或重啟工具後（`agy` `/exit` 重啟；`OpenCode` `/reload`），執行 `agy mcp list`／`opencode mcp list` 與 `/mcp`／`/mcps`，確認這四個練習伺服器都已從清單消失。

---

## 6. 卡關排解

| 常見問題 | 檢查方向 |
| :--- | :--- |
| **`github` 回報 401 / 403 驗證失敗** | 確認 `GITHUB_PAT` 環境變數在啟動 `agy` 的**同一個終端機**有 `export`，且 `--header` 寫在 `github` 名稱前面；`OpenCode` 可改執行 `opencode mcp auth github` |
| **`playwright` 第一次連線等很久或失敗** | 首次執行 `npx -y @playwright/mcp@latest` 會自動下載或檢查瀏覽器，請確認網路暢通並多等 10～30 秒後再輸入 `/mcp` 查看 |
| **`ref-docs` 寫了 `~/` 卻找不到資料夾** | 傳給本機 MCP 的路徑不會展開 `~/`，請用 `pwd` 顯示的**完整絕對路徑** |
| **AI 沒呼叫 MCP，偷用內建能力或直接猜** | 測試 Prompt 一定要寫清楚「請只用某某 MCP 的工具……不要改用終端機或內建工具」 |
| **刪除設定後清單裡還是看得到** | 確認沒有同時寫在專案層和全域層兩份設定檔裡，並重新執行重啟或 `/reload` |

---

## ✅ 4-1 驗收清單

- [ ] 成功安裝 Remote（`context7`、`github`）與 Local（`playwright`、`ref-docs`）外部 MCP。
- [ ] 用 `/mcp`（或 `/mcps`）與終端機 `list` 指令檢查所有伺服器的連線狀態與工具清單。
- [ ] 分別完成 `context7` 查文件、`github` 查倉庫／Issue、`playwright` 截圖 `preview.png`、`ref-docs` 越界被擋四項實測。
- [ ] 實際練習過暫時停用（`disable`／`enabled: false`）與徹底刪除，並在重載後確認清單已清空。

---

[← 上一頁：3-3 動手打造自己的 Skill](../03-skills/03-hands-on.md)　｜　[📖 課程總目錄](../README.md)　｜　[下一頁：4-2 MCP 外部工具觀念 →](02-concepts.md)
