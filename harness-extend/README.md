# Rules、Skill、MCP、Hook、Permissions：打造自己的 Harness

你已經會請 AI 幫你寫 Markdown 講義，卻發現每次開新對話都要重講一次「請用繁體中文」「每章都要有學習目標」；想讓 AI 查詢另一個資料夾的參考教材或外部筆記，它說沒有這個能力；交代過不要動正式課綱檔，或只想讓 AI 改大專案裡的某個指定資料夾，它偶爾還是會越界。只要用好 **Rules、Skill、MCP、Hook、Permissions** 這五種機制，就能徹底解決這些問題，最後組合成一個能分享給組員的「講義寫作助手」。

| 擴充／控制方式 | 生活比喻 | 解決什麼問題 | 誰來執行 |
| :--- | :--- | :--- | :--- |
| **Rules（規則）** | 員工守則 | 每次都要遵守的簡短規矩，不必每次重講 | AI 讀了以後遵守 |
| **Skill（技能）** | 工作手冊 | 特定工作的固定步驟，用到時才翻開 | AI 判斷需要時讀取 |
| **MCP（外部工具）** | 擴充插座 | AI 本來碰不到的外部資料或服務 | AI 呼叫，外部程式執行 |
| **Hook（事件掛鉤）** | 自動閘門 | 一定要發生、不能靠 AI 記得的檢查 | Harness 在固定時機自動執行 |
| **Permissions（權限）** | 門禁卡 | 固定放行安全操作、禁止動重要檔案或鎖定指定工作資料夾 | Harness 依 `allow`／`ask`／`deny` 強制把關 |

---

## 學習路線

![七章學習路線：先看懂全貌與 Session 概念，再依序深入 Rules、Skill、MCP、Hook、Permissions 各自獨立的觀念與實作分頁，最後組合成講義寫作助手](assets/learning-path.svg)

---

## 課程目錄（共 7 章、17 頁，建議依序點開閱讀）

第 02、05、06 章固定分成「**觀念篇**」與「**實作篇**」，第 03、04 章則先安排「**外部體驗篇**」，再進「**觀念篇**」與「**自訂／本機實作篇**」。各章實作篇附有預期結果、驗收清單、卡關排解與自我挑戰，可以照著自學。

### [第 01 章：先看全貌](01-overview/README.md)（入門 ★）
- [1-1　Session、回合與記憶白板](01-overview/01-session-and-memory.md) — 分清一場對話、一回合與 Context Window
- [1-2　四大擴充機制與選擇指南](01-overview/02-four-mechanisms.md) — 出場時機、選擇表與 8 題小練習
- [1-3　擺放位置、名詞區分與盤點練習](01-overview/03-scope-and-audit.md) — 全域 vs 專案、容易搞混的名詞與動手盤點

### [第 02 章：Rules 規則](02-rules/README.md)（進階 ★★）
- [2-1　Rules 規則：三種寫法與好規則原則](02-rules/01-concepts.md) — **觀念篇**：`AGENTS.md`、`GEMINI.md`、`rules/*.md` 比較與長度控制
- [2-2　動手做：建立專案規則並比較規則寫法](02-rules/02-hands-on.md) — **實作篇**：① 建立 `AGENTS.md` 並驗證 ② 模糊 vs 具體規則對照實驗

### [第 03 章：Skill 技能](03-skills/README.md)（進階 ★★）
- [3-1　先體驗外部 Skill：安裝、檢查、實測與移除](03-skills/01-external-skills.md) — **外部體驗篇**：從 GitHub 安裝 `frontend-design` 與 `theme-factory`、檢查、實測與移除
- [3-2　Skill 技能：按需載入的工作手冊](03-skills/02-concepts.md) — **觀念篇**：與 Rules 分工、三層漸進載入、`description` 寫法與安全守則
- [3-3　動手做：打造自己的 Skill（quiz-maker 與 glossary-maker）](03-skills/03-hands-on.md) — **自訂實作篇**：① 過長規則拆成 Skill ② 附範本的 Skill 與「該／不該觸發」測試

### [第 04 章：MCP 外部工具](04-mcp/README.md)（進階 ★★）
- [4-1　先體驗外部 MCP：Remote 與 Local 實戰、檢查、測試與刪除](04-mcp/01-external-mcp.md) — **外部體驗篇**：接上 Remote（`context7`、`github`）與 Local（`playwright`、`ref-docs`），練習檢查、實測與停用刪除
- [4-2　MCP 外部工具：接上資料與安全守則](04-mcp/02-concepts.md) — **觀念篇**：Remote vs Local（與 GitHub 倉庫區分）、白板佔用、四條安全守則與自製骨架
- [4-3　動手做：自己打造 Local MCP Server（三個有感範例）](04-mcp/03-hands-on.md) — **自訂 Local 實作篇**：打造 `handout-stats`、`lesson-notes`、`quiz-bank`，並學習檢查、Inspector 除錯與刪除

### [第 05 章：Hook 事件掛鉤](05-hooks/README.md)（進階 ★★）
- [5-1　Hook 事件掛鉤：由系統保證執行的關卡](05-hooks/01-concepts.md) — **觀念篇**：建議 vs 保證、四大觸發時機與三種作用
- [5-2　動手做：自動掃描「待補充」與擋下修改課綱](05-hooks/02-hands-on.md) — **實作篇**：① `check-todo` 自動回饋 ② `protect-syllabus` 擋下修改

### [第 06 章：Permissions 權限控制](06-permissions/README.md)（進階 ★★）
- [6-1　Permissions 權限控制與限定工作資料夾](06-permissions/01-concepts.md) — **觀念篇**：與 Rules／Hook 分工、優先順序差異與大專案鎖定策略
- [6-2　動手做：設定三層權限與限定大專案指定資料夾](06-permissions/02-hands-on.md) — **實作篇**：① 三層權限驗證 ② 鎖定大專案只動 `chapters/` 與檢查移除

### [第 07 章：組合實戰（講義寫作助手）](07-project/README.md)（深入 ★★★）
- [7-1　組合實戰：規劃分工並打造講義寫作助手](07-project/01-plan-and-build.md) — **實作上半**：設計六項分工並一次建好所有設定
- [7-2　組合實戰：故意踩線驗收與分享給組員](07-project/02-verify-and-share.md) — **實作下半**：A～F 逐項踩線測試與 Git 分享

---

[← 回到專案首頁](../#教材總覽)　｜　[開始閱讀第 1 頁：1-1 Session、回合與記憶白板 →](01-overview/01-session-and-memory.md)
