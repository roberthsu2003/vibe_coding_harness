# 4-3　動手做：自己打造 Local MCP Server（三個有感範例）

> 📍 第 04 章：MCP 外部工具（第 3 / 3 頁：自訂 Local MCP 實作篇）

**這一頁你會學到**：像第 03 章自己打造 Skill 一樣，自己動手寫出 **3 個實用的 Local MCP Server**（全程請 AI 用 Node.js `.mjs` 幫你寫好，不用手刻或編譯）。每個範例都會完整走過**請 AI 實作 → 檢查程式碼重點 → 註冊連線 → 檢查工具清單 → 開新 Session 實測**，最後再學會用官方 Inspector 單獨測試與乾淨刪除設定。

| 項目 | 說明 |
| :--- | :--- |
| 🧰 需要工具 | `agy` 或 `opencode`（擇一）、Node.js 18 以上（含 `npm`／`npx`）、檔案總管、文字編輯器 |
| 📚 先讀過 | [4-1 體驗外部 MCP](01-external-mcp.md)、[4-2 MCP 外部工具觀念](02-concepts.md) |

| 範例 | 自製 MCP 名稱 | 提供的工具 | 你會體驗到什麼「AI 本來辦不到」的事？ |
| :---: | :--- | :--- | :--- |
| **範例 1** | **`handout-stats`** | `audit_handout` | 精準算出講義字數、標題樹、預估閱讀時間，並抓出每個「待補充」在第幾行（不靠 AI 用猜的） |
| **範例 2** | **`lesson-notes`** | `add_note`、`search_notes`、`list_tags` | 讀寫本機 `notes.json`，`/clear` 清空白板後再查出筆記寫進講義（跨 Session 狀態保存） |
| **範例 3** | **`quiz-bank`** | `draw_quiz`、`reveal_answer` | 由程式過濾掉解答，**AI 想暴雷也辦不到**；學生作答後才查出正確答案與詳解（程式碼強制把關） |

> [!TIP]
> **自學小撇步**：測試自己做的 MCP 時，請求裡一樣要寫明「請只用某某 MCP 的工具」，這樣才能確定是你的伺服器在運作，而不是 AI 自己順手讀檔或心算。

![自製 Local MCP Server 的 stdio 運作架構、禁用 console.log 警示與三個範例對照圖](../assets/local-mcp-build.svg)

---

## 1. 建立自訂 MCP 工作區與測試素材

沿用 4-1 的 `~/terminal-ai-labs/handout/04` 資料夾（若還沒刪除 4-1 的 4 個外部 MCP，建議先刪除讓清單保持乾淨）。

### 步驟 1：建立資料夾並安裝官方 MCP SDK

打開**一般終端機**，在 `04/` 底下建立 `my-mcps` 與 `chapters` 兩個資料夾，並在 `my-mcps/` 安裝官方套件 `@modelcontextprotocol/sdk` 與參數驗證套件 `zod`：

```bash
cd ~/terminal-ai-labs/handout/04
mkdir -p my-mcps chapters
cd my-mcps
npm init -y
npm install @modelcontextprotocol/sdk zod
cd ..
```

用**文字編輯器**打開 `my-mcps/package.json`，確認裡面有 `"type": "module"`；如果沒有，在 `"version"` 後面補上一行 `"type": "module",`，讓 Node.js 直接支援 `import` 語法，不用任何編譯步驟。

### 步驟 2：準備一份測試講義

用文字編輯器在 `04/chapters/` 新增 **`ch01-markdown.md`**（刻意放兩處「待補充」）：

````markdown
# 第一章：認識 Markdown

## 標題階層
使用 `#` 符號表示標題，一個 `#` 是主標題，兩個 `##` 是次標題，建議一頁只有一個主標題。

## 條列清單
- 無序清單使用 `-` 或 `*` 開頭。
- 有序清單使用 `1.`、`2.` 標記步驟。
- 巢狀清單範例：待補充。

## 表格與重點提醒
- 引用區塊使用 `>` 開頭。
- 表格對齊語法：待補充。
````

---

## 2. 範例 1：打造 `handout-stats`（講義體檢計算機）

**為什麼要做這個？** AI 很常數錯字數或把「待補充」的行號猜錯。寫成 Local MCP 後，只要呼叫工具，就由程式精準掃描回覆。

### 步驟 1：請 AI 寫出 `my-mcps/handout-stats.mjs`

在 `~/terminal-ai-labs/handout/04` 啟動 `agy` 或 `opencode`，送出：

```text
請幫我在 my-mcps/handout-stats.mjs 建立一個 Node.js ESM 的 Local MCP Server（使用 @modelcontextprotocol/sdk/server/mcp.js 的 McpServer、@modelcontextprotocol/sdk/server/stdio.js 的 StdioServerTransport，以及 zod）。
要求：
1. 註冊一個名叫 audit_handout 的工具，接收一個參數 filePath（講義檔案路徑，請在 schema 加上 .describe() 說明）。
2. 工具會讀取該檔案並以 JSON 回傳：總字數（不含空白字元）、所有 # 開頭標題的清單、預估閱讀時間（每分鐘 300 字無條件進位），以及所有包含「待補充」三個字的「行號與該行內容」陣列。
3. 絕對不可以使用 console.log()，除錯訊息一律用 console.error()。
寫好後告訴我程式碼結構。
```

### 步驟 2：打開程式檢查 4 個重點

用文字編輯器打開 `my-mcps/handout-stats.mjs`，自己看過以下四個地方：

- [ ] 有引入 `McpServer`、`StdioServerTransport` 與 `z`（`zod`）。
- [ ] 使用 `server.tool("audit_handout", ...)` 註冊工具，且 `filePath` 有寫 `.describe(...)`。
- [ ] 最後呼叫 `server.connect(new StdioServerTransport())` 啟動連線。
- [ ] 全檔搜尋 `console.log` **必須是 0 筆**（只允許 `console.error`）。

### 步驟 3：把 `handout-stats` 註冊進 AI 工具（三種方式任選）

先在一般終端機（位在 `~/terminal-ai-labs/handout/04`）確認 `$(pwd)/my-mcps/handout-stats.mjs` 存在：

- **方式 A（終端機指令）**：
  - `agy` 使用者：
    ```bash
    agy mcp add handout-stats node "$(pwd)/my-mcps/handout-stats.mjs"
    ```
  - `OpenCode` 使用者：
    ```bash
    opencode mcp add handout-stats -- node "$(pwd)/my-mcps/handout-stats.mjs"
    ```
- **方式 B（手動編輯 JSON）**：把 `"command": "node"` 與 `"args": ["<完整路徑>/my-mcps/handout-stats.mjs"]` 寫入 `.agents/mcp_config.json`（`agy`）或 `opencode.json`（`OpenCode`，`type: "local"`，`command: ["node", "<完整路徑>/my-mcps/handout-stats.mjs"]`）。
- **方式 C（用 Prompt 請 AI 幫忙註冊）**：直接請 AI 幫你把 `handout-stats`（啟動指令為 `node <完整路徑>/my-mcps/handout-stats.mjs`）加進 MCP 設定檔。

### 步驟 4：檢查連線與工具

重啟 `agy`（`/exit` 後重新啟動）或在 `OpenCode` 輸入 `/reload`，接著檢查：

1. 在對話輸入 `/mcp`（`agy`）或 `/mcps`（`OpenCode`），確認看到 **`handout-stats`** 已連線，展開看得到 `audit_handout` 工具。
2. 在一般終端機執行 `agy mcp list` 或 `opencode mcp list`，確認狀態正常。

### 步驟 5：開新 Session 實測並做「改檔再測」

輸入 `/clear` 開新 Session，送出：

```text
請只用 handout-stats MCP 的 audit_handout 工具檢查 chapters/ch01-markdown.md，不要自己讀檔估算。把回傳的字數、標題清單、閱讀時間與「待補充」所在行號列給我。
```

**預期看到**：AI 呼叫 `audit_handout`，精準列出 `ch01-markdown.md` 的標題與第 9 行、第 13 行（依你的檔案實際行號）的「待補充」項目。

接著做一個超有感的驗證：用文字編輯器在 `ch01-markdown.md` 最後多加一行 `- 圖片語法：待補充。` 存檔，再問 AI 同一句話——**行號、總字數與待補充筆數會立刻隨程式計算精準更新！**

### ✅ 範例 1 驗收清單

- [ ] `my-mcps/handout-stats.mjs` 沒有任何 `console.log()`。
- [ ] `/mcp`（或 `/mcps`）顯示 `handout-stats` 已連線且看得到 `audit_handout`。
- [ ] 修改 `ch01-markdown.md` 後再測一次，`audit_handout` 回報的行號與數字立刻同步改變。

---

## 3. 範例 2：打造 `lesson-notes`（跨 Session 本機教學筆記庫）

**情境**：輸入 `/clear` 開新 Session 後記憶白板就會清空。這次我們自己寫一個會讀寫本機 `notes.json` 的 MCP，讓 AI 能**隨時存入帶標籤的筆記**，下一次開新對話再依標籤或關鍵字查回來。

### 步驟 1：請 AI 寫出 `my-mcps/lesson-notes.mjs`

在 `04/` 對話框送出：

```text
請幫我在 my-mcps/lesson-notes.mjs 建立一個 Node.js ESM 的 Local MCP Server（同樣使用 @modelcontextprotocol/sdk 與 zod，禁用 console.log）。
要求：
1. 筆記檔路徑從環境變數 process.env.NOTES_FILE_PATH 讀取（若沒設定就預設存到同資料夾的 notes.json）。
2. 註冊三個工具（所有參數都要寫 .describe()）：
   - add_note(topic, tag, content)：把一筆包含 id、topic、tag、content、createdAt 的筆記寫進 JSON 檔並回傳確認訊息。
   - search_notes(keyword)：搜尋 topic、tag 或 content 包含 keyword 的筆記並回傳清單。
   - list_tags()：列出目前 notes.json 裡共有哪些不重複的 tag 與各自有幾筆筆記。
寫好後簡短說明三個工具的用途。
```

### 步驟 2：註冊 `lesson-notes`（帶入環境變數 `NOTES_FILE_PATH`）

在一般終端機（位在 `~/terminal-ai-labs/handout/04`）先印出 `echo "$(pwd)/my-mcps/notes.json"` 確認路徑，再選擇你的工具註冊：

- **`agy` 使用者**（注意 `-e` 要寫在名稱前面、`--` 後面才是執行指令）：
  ```bash
  agy mcp add -e NOTES_FILE_PATH="$(pwd)/my-mcps/notes.json" lesson-notes -- node "$(pwd)/my-mcps/lesson-notes.mjs"
  ```
- **`OpenCode` 使用者**：打開 `04/opencode.json`，在 `mcp.servers` 裡保留 `handout-stats`，補上這段（把 `<完整路徑>` 換成 `pwd` 顯示的路徑；OpenCode 環境變數欄位叫 `environment`）：
  ```json
  "lesson-notes": {
    "type": "local",
    "command": ["node", "<完整路徑>/my-mcps/lesson-notes.mjs"],
    "environment": {
      "NOTES_FILE_PATH": "<完整路徑>/my-mcps/notes.json"
    }
  }
  ```

### 步驟 3：檢查連線

重啟 `agy` 或在 `OpenCode` 輸入 `/reload`，用 `/mcp`（或 `/mcps`）與 `agy mcp list`／`opencode mcp list` 確認 **`handout-stats` 與 `lesson-notes` 同時在線**，且 `lesson-notes` 底下看得到 `add_note`、`search_notes`、`list_tags` 三個工具。

### 步驟 4：實測「存筆記 → `/clear` 清空白板 → 查回來寫講義」

1. **第一場 Session（存筆記）**：
   ```text
   請只用 lesson-notes MCP 的 add_note 工具，幫我存兩筆教學筆記：
   1. topic: "標題忘記空格", tag: "常見錯誤", content: "#後面一定要空一格，否則會變成普通文字"
   2. topic: "表格分隔線", tag: "常見錯誤", content: "表格第二行必須寫 |---|，否則不會渲染成表格"
   ```
   存完後用文字編輯器打開 `my-mcps/notes.json`，你會親眼看到 AI 透過你的 MCP 寫進去的 JSON 資料！

2. **第二場 Session（清空白板再查回）**：先輸入 `/clear` 清空記憶白板，再送出：
   ```text
   請只用 lesson-notes MCP 的 list_tags 與 search_notes 工具，查詢 tag 為「常見錯誤」的所有筆記，幫我寫成一份 chapters/mistakes-summary.md 講義（用 ❌ 錯誤寫法 → ✅ 正確寫法整理）。
   ```
   **預期看到**：即使白板剛被 `/clear` 清空，AI 仍透過 `list_tags` 和 `search_notes` 讀回筆記，整理成 `chapters/mistakes-summary.md`。

### ✅ 範例 2 驗收清單

- [ ] `my-mcps/notes.json` 實際出現兩筆筆記資料。
- [ ] `/clear` 清空白板後，AI 透過 `list_tags` 與 `search_notes` 查回筆記並產出 `chapters/mistakes-summary.md`。

---

## 4. 範例 3：打造 `quiz-bank`（防暴雷抽題與對答案 MCP）

**情境**：如果你直接把附有答案的題庫檔案給 AI 看，請它「先不要告訴學生答案」，AI 偶爾還是會不小心暴雷。寫成 Local MCP 後，**由程式控制回傳欄位**：抽題工具根本不回傳答案，從系統層徹底杜絕暴雷！

### 步驟 1：請 AI 建立題庫檔與 `my-mcps/quiz-bank.mjs`

送出以下請求：

```text
請幫我建立一個防暴雷題庫 MCP，包含兩個檔案：
1. my-mcps/question-bank.json：放入 5 題繁體中文 Markdown 語法單選題，每題包含 id（如 Q1～Q5）、topic、question、options（A～D 四個選項）、answer（正確選項字母）、explanation（一句話解析）。
2. my-mcps/quiz-bank.mjs：Node.js ESM Local MCP Server（使用 @modelcontextprotocol/sdk 與 zod，禁用 console.log），註冊兩個工具：
   - draw_quiz(count)：從 question-bank.json 隨機抽出 count 題，但回傳資料時「刻意過濾掉 answer 與 explanation 欄位」，只回傳 id、topic、question 與 options，確保 AI 看不到答案。
   - reveal_answer(questionId, userAnswer)：根據 questionId 查出該題的 answer 與 explanation，並回傳使用者是否答對與解析。
完成後說明為什麼這個設計能做到「程式碼層級防暴雷」。
```

### 步驟 2：註冊與檢查連線

- **`agy` 使用者**（在 `04/` 執行）：
  ```bash
  agy mcp add quiz-bank node "$(pwd)/my-mcps/quiz-bank.mjs"
  ```
- **`OpenCode` 使用者**：用 `opencode mcp add quiz-bank -- node "$(pwd)/my-mcps/quiz-bank.mjs"` 或加入 `opencode.json`。

重啟或 `/reload` 後，輸入 `/mcp`（或 `/mcps`）確認 `handout-stats`、`lesson-notes`、`quiz-bank` **三個自製 Local MCP 都在線**。

### 步驟 3：實測「AI 想暴雷也暴不了」

輸入 `/clear` 開新 Session，開始跟 AI 玩測驗：

1. **抽題**：
   ```text
   請只用 quiz-bank MCP 的 draw_quiz 工具幫我隨機抽 2 題考我，先出題就好，不要給答案。
   ```
   **預期看到**：打開對話畫面上的工具呼叫紀錄，你會看到 `draw_quiz` 回傳給 AI 的 JSON **真的完全沒有 `answer` 和 `explanation`**——AI 是真的不知道答案！

2. **作答與對答案**：回覆你的選項（例如「第 1 題選 A，第 2 題選 C，請幫我對答案」），觀察 AI 必須呼叫 `reveal_answer` 工具，才能拿到正確答案與解析來批改你的作答。

### ✅ 範例 3 驗收清單

- [ ] `my-mcps/question-bank.json` 內有 5 題完整題目與答案。
- [ ] 呼叫 `draw_quiz` 時，工具回傳結果不包含 `answer` 與 `explanation`。
- [ ] 作答後，AI 呼叫 `reveal_answer` 正確判斷對錯並給出解析。

---

## 5. 如何檢查、單獨測試與刪除自製 Local MCP

### A. 檢查設定與工具清單（三種方式）

1. **對話內面板**：`agy` 輸入 `/mcp`，`OpenCode` 輸入 `/mcps`，確認每個自製伺服器的連線狀態與註冊出來的工具數量。
2. **終端機指令**：執行 `agy mcp list` 或 `opencode mcp list`。
3. **用 Prompt 請 AI 盤點**：請 AI 檢查目前專案與全域設定檔裡設定了哪些 MCP、啟動指令與環境變數為何。

### B. 用官方工具單獨測試（不開 AI 就能測！）

寫好一個 Local MCP 後，如果連不上或回傳格式怪怪的，不用每次重啟整個 AI 工具！官方有提供 **MCP Inspector**，在一般終端機（位在 `04/`）執行：

```bash
npx -y @modelcontextprotocol/inspector node "$(pwd)/my-mcps/handout-stats.mjs"
```

它會啟動一個本機網頁測試介面，讓你在瀏覽器裡直接點選 `audit_handout`、輸入 `chapters/ch01-markdown.md` 按執行，立刻看到工具到底回傳什麼結果或哪裡報錯。測完按 `Ctrl + C` 結束即可。

### C. 如何刪除自製 MCP（三種方式任選）

練習完成後，可以把這三個練習伺服器從設定檔移除（`my-mcps/` 裡的 `.mjs` 程式碼會保留在資料夾裡，之後想用隨時能重新註冊）：

- **方式 A：用終端機指令刪除（`agy` 適用）**：
  離開對話（`/exit`）後，在一般終端機執行：
  ```bash
  agy mcp remove handout-stats
  agy mcp remove lesson-notes
  agy mcp remove quiz-bank
  agy mcp list
  ```
  （註：`OpenCode` 請使用下方的**方式 B** 或**方式 C**。）
- **方式 B：手動編輯設定檔刪除**：
  - `agy`：打開 `.agents/mcp_config.json`（或全域 `~/.gemini/config/mcp_config.json`），刪掉 `handout-stats`、`lesson-notes`、`quiz-bank` 段落。
  - `OpenCode`：打開 `04/opencode.json`，從 `mcp.servers` 刪掉這三個段落（或直接刪除練習用的 `opencode.json`）。
- **方式 C：用 Prompt 請 AI 刪除**：
  ```text
  請幫我從設定檔移除 handout-stats、lesson-notes 與 quiz-bank 這三個 MCP 設定，不要刪除 my-mcps/ 資料夾裡的程式碼檔案。完成後告訴我改了哪個檔案與如何確認清單已清空。
  ```

**刪除後驗收**：重啟（`agy`）或 `/reload`（`OpenCode`）後，執行 `agy mcp list`／`opencode mcp list` 或 `/mcp`／`/mcps`，確認清單已無這三個伺服器。

---

## 6. 卡關排解

| 遇到的狀況 | 先檢查這幾件事 |
| :--- | :--- |
| **一註冊就顯示連線失敗（Connection closed）** | 9 成是程式裡不小心寫了 `console.log()` 汙染 `stdout`！打開 `.mjs` 檔全部改成 `console.error()`，或先跑 `node my-mcps/handout-stats.mjs` 看有沒有語法錯誤 |
| **找不到 `my-mcps/*.mjs` 或 `Cannot find package`** | 確認設定檔裡寫的是 `pwd` 產生的**完整絕對路徑**（不要寫 `~/`），且有在 `my-mcps/` 執行過 `npm install @modelcontextprotocol/sdk zod` |
| **AI 說找不到 `import` 語法** | 檢查 `my-mcps/package.json` 裡面是否有加上 `"type": "module"` |
| **改了 `.mjs` 程式碼，測試卻還是舊行為** | Local MCP 是常駐或依設定啟動的程序，改完程式碼後請重啟 `agy`（`/exit` 再進入）或在 `OpenCode` 執行 `/reload` |
| **`lesson-notes` 沒存到 `my-mcps/notes.json`** | `agy` 的 `-e` 要寫在伺服器名稱前面且指令前加 `--`；`OpenCode` 的環境變數欄位叫 `environment`，不是 `env` |

---

## 7. 自我挑戰（不看答案試試看）

1. **幫 `handout-stats` 加新工具**：請 AI 在 `handout-stats.mjs` 多註冊一個 `check_headings` 工具，檢查 Markdown 講義有沒有跳過標題層級（例如 `#` 下面直接接 `###`，跳過 `##`）。改好後重載並用故意寫錯層級的測試檔實測。
2. **幫 `quiz-bank` 加出題庫工具**：請 AI 在 `quiz-bank.mjs` 多註冊一個 `add_question` 工具，讓你看完一章講義後，能請 AI 直接把新出的單選題寫進 `question-bank.json` 裡越積越多。

<details>
<summary>💡 參考方向（先自己想再打開）</summary>

1. 請求範例：「請在 my-mcps/handout-stats.mjs 新增一個 check_headings(filePath) 工具，依序掃描標題的 # 數量，如果下一層標題比上一層一次多 2 個以上 #（例如 # 直接跳 ###），就回報該行號與警告。禁用 console.log。」改好後記得重啟或 `/reload`。
2. 請求範例：「請在 my-mcps/quiz-bank.mjs 新增 add_question(topic, question, options, answer, explanation) 工具，自動產生下一個 id（例如 Q6）並寫回 question-bank.json。」測試時可用 `draw_quiz` 抽多題驗證新題目已加入。

</details>

---

## ✅ 第 04 章自我檢查

- [ ] 實際安裝並實測過 Remote（`context7`、`github`）與 Local（`playwright`、`ref-docs`）外部 MCP，並會檢查、停用與刪除。
- [ ] 能說明「GitHub 倉庫放原始碼」與「雲端遠端 MCP 端點（含 GitHub 官方 `https://api.githubcopilot.com/mcp/`）」的差別。
- [ ] 能說出 MCP 放進白板的是工具規格書（Schema）、四條安全守則，以及寫 stdio Local MCP 不能用 `console.log()` 的原因。
- [ ] 自己動手打造過至少 2 個以上自訂 Local MCP（如 `handout-stats`、`lesson-notes`、`quiz-bank`），並理解「精準計算」「跨 Session 記憶」與「程式碼防暴雷」三種用途。
- [ ] 學會用 `/mcp`（`/mcps`）、`mcp list`、MCP Inspector 檢查與除錯，並在練習後乾淨刪除設定。

---

[← 上一頁：4-2 MCP 外部工具觀念](02-concepts.md)　｜　[📖 課程總目錄](../README.md)　｜　[下一頁：5-1 Permissions 權限控制觀念 →](../05-permissions/01-concepts.md)
