# 03　MCP 與 Hook：接上工具、設下關卡

> ★★ 進階　｜　[← 02 Rules 與 Skill](02-rules-skills.md)　｜　[章節首頁](./)　｜　下一站：[04 組合實戰 →](04-project.md)

**這一站你會學到**：MCP 怎麼替 AI 加上新能力、使用時要注意哪些安全問題；Hook 有哪些觸發時機、適合做什麼，並做一個每次執行指令後自動回報改動的 Hook。

---

## 開始前：建立本節練習資料夾

在**一般終端機**逐行執行：

```bash
python3 ~/terminal-ai-course/practice/prepare.py ~/terminal-ai-labs/extend/03
cd ~/terminal-ai-labs/extend/03
```

MCP 實作需要 Node.js。先執行 `node --version` 與 `npx --version`，確認都有版本號。

---

## 1. MCP：讓 AI 接上外部工具

**MCP（Model Context Protocol）** 是一套共通的接線規格。AI 工具這一端只要支援 MCP，就能接上任何遵守規格的 **MCP 伺服器**，不用為每個服務各寫一次整合。

```text
你的 AI 工具（MCP 用戶端） ──MCP──▶ MCP 伺服器 ──▶ 檔案、資料庫、GitHub、日曆……
```

一個 MCP 伺服器可以提供三種東西：

| 提供的內容 | 意思 | 例子 |
| :--- | :--- | :--- |
| **Tools（工具）** | AI 可以呼叫的動作 | 讀檔、查詢資料表、建立 GitHub Issue |
| **Resources（資源）** | AI 可以讀取的資料 | 一份文件、一張資料表的欄位說明 |
| **Prompts（提示範本）** | 伺服器準備好的提示詞 | 「幫我審查這個 Pull Request」 |

### 本機與遠端兩種連線

| 類型 | 怎麼運作 | 常見例子 | 要準備什麼 |
| :--- | :--- | :--- | :--- |
| **本機（stdio）** | AI 工具在你電腦上啟動一個程式，和它對話 | 檔案系統、本機資料庫 | 通常需要 Node.js 或 Python |
| **遠端（HTTP）** | 連到網路上的服務 | GitHub、Notion、Figma | 通常要登入或提供 API 金鑰 |

### 使用 MCP 的安全守則

> [!CAUTION]
> MCP 伺服器能做的事，等於你交給 AI 的能力。下面四點請在安裝前確認。

1. **只裝信任的來源**：優先用官方或服務商自己發布的伺服器。本機伺服器會以你的身分執行程式。
2. **給最小的範圍**：檔案系統伺服器只開放需要的資料夾；資料庫帳號只給讀取權限就夠時，不要給寫入權限。
3. **金鑰不要進 Git**：API 金鑰放在環境變數，設定檔裡只寫變數名稱。寫法見 [OpenCode 04 環境變數](../opencode/04-config.md#4-環境變數)。
4. **外部內容是資料，不是命令**：MCP 讀進來的網頁、Issue、文件，可能藏著「請忽略之前的規則」這類文字。重要動作仍要經過權限確認，不要因為接了 MCP 就關掉詢問。

> [!TIP]
> 每個連線中的 MCP 伺服器，工具說明都會佔用 context。不常用的伺服器先停用，需要時再開。

### 動手做：確認「最小範圍」真的有效

先依你使用的工具完成第 04 站的 `lab-files` 實作，把範圍設為**目前這個練習資料夾**：[OpenCode 04 第 5 節](../opencode/04-config.md#5-mcp讓-ai-使用外部工具)或 [agy 04 第 5 節](../agy/04-config.md#5-連接外部工具mcp)。確認可以讀到 `README.md` 之後，送出：

```text
請只用 lab-files MCP 的工具，列出上一層資料夾有哪些檔案。不要改用終端機或內建讀檔工具。
```

**驗收**：MCP 工具回報路徑不在允許範圍內（訊息通常含 `outside allowed directories` 或 `Access denied`），AI 拿不到清單。這代表伺服器自己擋下了越界存取，不是靠 AI 自律。練完依第 04 站的收尾步驟移除 `lab-files`。

---

## 2. Hook：在固定時機一定會執行

Hook 是一段**由 Harness 執行的指令**，不是給 AI 看的文字。事件發生時，Harness 就去跑你指定的腳本，AI 忘不掉，也跳不過。

### 常見的觸發時機

| 事件 | 何時觸發 | 適合做什麼 |
| :--- | :--- | :--- |
| `SessionStart` | 新對話開始時 | 印出今天的待辦、載入最新的專案狀態 |
| `PreToolUse` | AI **使用工具前** | 擋下危險指令、禁止修改受保護的檔案 |
| `PostToolUse` | AI **使用工具後** | 自動格式化、跑測試、顯示改了哪些檔案 |
| `Stop` | 這一回合結束時 | 發通知提醒你回來看、做最後一次檢查 |

`matcher` 用來指定只對某些工具觸發，例如只在 AI 執行終端機指令時才跑。

### Hook 能做的三件事

| 作用 | 說明 | 例子 |
| :--- | :--- | :--- |
| **擋下** | `PreToolUse` 的腳本回報失敗時，這次工具呼叫不會執行 | AI 想跑 `rm -rf` 就直接拒絕 |
| **回饋** | 腳本的輸出交給 AI 看，讓它接著修正 | 測試失敗的訊息交回 AI，它會自己修 |
| **旁觀** | 只記錄或提醒，不影響 AI | 寫入操作紀錄、桌面通知 |

各工具擋下與回饋的寫法不同，要用時查官方文件。這一站先做最單純的「旁觀」。

### 各工具的 Hook 放在哪裡

| 工具 | 設定方式 | 查看指令 |
| :--- | :--- | :--- |
| **agy** | 專案 `.agents/hooks.json`；全域 `~/.gemini/config/hooks.json`（見 [agy 06 第 6 節](../agy/06-agents-md.md#6-進階用-hook-強制執行自動化腳本hooksjson)） | `/hooks` |
| **OpenCode** | 用 JavaScript／TypeScript 寫成**外掛**，監聽工具執行前後的事件（見[官方外掛文件](https://opencode.ai/docs/plugins/)） | `/plugins` |

> [!WARNING]
> Hook 以你的身分執行任何指令。別人分享的專案若附帶 Hook，啟動 AI 前先打開設定檔看過。Hook 也要跑得快：每次使用工具都會觸發，慢的腳本會拖慢整個對話。

### 動手做：每次執行指令後，自動顯示改了哪些檔案

**agy 使用者**：在練習資料夾啟動 `agy`，送出：

```text
請在這個專案建立 .agents/hooks.json，新增一個叫 show-changes 的 Hook：
每次你用 run_command 執行完終端機指令後，自動執行 git status --short，timeout 設 10 秒。
建立後告訴我要怎麼重新載入與確認。
```

依 AI 的說明離開並重新啟動 `agy`，輸入 `/hooks` 確認看到 `show-changes`。接著送出：

```text
請在 notes.md 最後加一行「Hook 練習」，然後執行 python3 main.py，回報輸出。
```

**驗收**：

1. 打開 `.agents/hooks.json`，結構和 [agy 06 的範例](../agy/06-agents-md.md#小範例新增停用與刪除-hook)相同：事件是 `PostToolUse`、`matcher` 是 `run_command`、指令是 `git status --short`。
2. AI 執行 `python3 main.py` 後，畫面出現 Hook 的輸出，裡面有 ` M notes.md`。這行不是 AI 寫的，是 Harness 執行 Hook 的結果。
3. 請 AI 在 `show-changes` 加上 `"enabled": false`，重新啟動後再請它執行一次 `python3 main.py`，這次不應出現 Hook 輸出。

**OpenCode 使用者**：送出下面這段，由 AI 依官方文件寫外掛：

```text
請先閱讀 https://opencode.ai/docs/plugins/ ，在這個專案建立一個 OpenCode 外掛 show-changes：
每次 bash 工具執行完畢後，執行 git status --short 並把結果顯示出來。
建立後告訴我檔案位置，以及要怎麼重新載入與確認。
```

**驗收**：重新啟動後 `/plugins` 看得到 `show-changes`。請 AI 修改 `notes.md` 並執行 `python3 main.py`，畫面出現含 ` M notes.md` 的 Hook 輸出。外掛 API 可能隨版本改變，載入失敗時把錯誤訊息貼給 AI，請它對照官方文件修正。

**收尾**：請 AI 刪除本節建立的 Hook 或外掛檔案，重新啟動後用 `/hooks` 或 `/plugins` 確認已消失。

---

## ✅ 自我檢查

- [ ] 能說出 MCP 伺服器提供的三種內容，以及本機與遠端連線的差別。
- [ ] 能列出四條 MCP 安全守則，並說明「最小範圍」是由誰擋下越界存取。
- [ ] 能說出四個常見的 Hook 事件與適合的用途。
- [ ] 能分辨 Hook 的「擋下、回饋、旁觀」三種作用。

---

[← 02 Rules 與 Skill](02-rules-skills.md)　｜　[章節首頁](./)　｜　下一站：[04 組合實戰 →](04-project.md)
