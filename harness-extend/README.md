# Rules、Skill、MCP、Hook：打造自己的 Harness

你已經會請 AI 寫程式，卻發現每次開新對話都要重講一次「請用繁體中文」「改完要跑測試」；想讓 AI 查資料庫，它說沒有這個能力；交代過不准刪檔，它偶爾還是忘記。這些問題都不用換模型，只要用好 **Rules、Skill、MCP、Hook** 這四種擴充方式就能解決。這一章會把它們放在一起比較，最後組成一個能分享給組員的「作業助手」。

| 擴充方式 | 生活比喻 | 解決什麼問題 | 誰來執行 |
| :--- | :--- | :--- | :--- |
| **Rules（規則）** | 員工守則 | 每次都要遵守的規矩，不必每次重講 | AI 讀了以後遵守 |
| **Skill（技能）** | 工作手冊 | 某件工作的固定做法，用到時才翻開 | AI 判斷需要時讀取 |
| **MCP（Model Context Protocol）** | 擴充插座 | AI 本來碰不到的外部工具與資料 | AI 呼叫，外部程式執行 |
| **Hook（掛鉤）** | 門口的自動閘門 | 一定要發生、不能靠 AI 記得的檢查 | Harness 在固定時機自動執行 |

> [!NOTE]
> 本章重點是**分工與搭配**。各工具的設定檔語法，已經分別寫在 [OpenCode](../opencode/) 與 [Antigravity CLI](../agy/) 的第 04～08 站，本章需要時會直接連過去。

## 開始實作

- **一般終端機**用來建立練習資料夾與檢查檔案。練習專案由[課堂練習準備](../practice/)的 `prepare.py` 建立。
- **AI 視窗**選你已學過的工具即可。安裝與連線見 [Antigravity CLI 第 01 站](../agy/01-install.md)或 [OpenCode 第 01 站](../opencode/01-install.md)。
- 建議先讀完所選工具的第 05 站（Skill）與第 06 站（規則），再來看這一章比較容易對照。

---

## 學習路線

![四站學習路線：先看懂四種擴充方式的分工，再寫好規則與 Skill，接著接上 MCP 並用 Hook 把關，最後組成作業助手](assets/learning-path.svg)

| 站 | 主題 | 難度 | 你會學到 |
| :---: | :--- | :---: | :--- |
| 01 | [全貌：四種擴充方式怎麼分工](01-overview.md) | ★ | 各自在什麼時機起作用、佔多少 context，盤點自己目前的設定 |
| 02 | [Rules 與 Skill：寫給 AI 看的文字](02-rules-skills.md) | ★★ | 規則該寫什麼、什麼要拆成 Skill，把過長的規則瘦身 |
| 03 | [MCP 與 Hook：接上工具、設下關卡](03-mcp-hooks.md) | ★★ | MCP 的安全守則、Hook 的觸發時機，做一個自動檢查的 Hook |
| 04 | [組合實戰：打造作業助手](04-project.md) | ★★★ | 四種方式加上權限一起用，逐項驗收後 commit 給組員 |

> [!TIP]
> **時間不多？** 先讀第 01 站的「該用哪一種」決策表，之後遇到需求時再回來查。

## 其他也很重要的擴充點

Rules、Skill、MCP、Hook 之外，下面幾項常和它們一起出現。第 01 站會說明它們和四大項的關係。

| 名稱 | 一句話說明 | 詳細教學 |
| :--- | :--- | :--- |
| **自訂斜線指令** | 把常打的一段話存成 `/指令`，由你主動觸發 | [OpenCode 03](../opencode/03-slash-commands.md)、[agy 03](../agy/03-slash-commands.md) |
| **Subagent（子代理）** | 另開一個有獨立 context 的 AI 處理子任務，只把結果交回 | [OpenCode 07](../opencode/07-subagents.md)、[agy 07](../agy/07-subagents.md) |
| **權限（Permissions）** | 決定哪些動作直接做、先問你或禁止 | [OpenCode 08](../opencode/08-permissions.md)、[agy 08](../agy/08-permissions.md) |
| **Plugin（外掛）** | 把 Skill、Subagent、MCP、Hook 打包成一份，一次安裝 | [agy 05](../agy/05-skills.md) |

---

## 參考資料

| 文件 | 用途 |
| :--- | :--- |
| [AGENTS.md](https://agents.md/) | 跨工具通用的專案規則檔格式 |
| [Agent Skills](https://agentskills.io/) | `SKILL.md` 的開放格式說明 |
| [Model Context Protocol](https://modelcontextprotocol.io/) | MCP 官方文件與伺服器清單 |
| [OpenCode 外掛文件](https://opencode.ai/docs/plugins/) | OpenCode 用外掛實作 Hook 的方式 |
| [Harness 是什麼](../harness.md) | 回顧 Harness 的五大職責 |

← [回到專案首頁](../#教材總覽)
