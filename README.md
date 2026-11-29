<h1 align="center">終端機 AI 開發入門</h1>

<p align="center">
  <strong>從第一次用 AI 寫程式，到同時指揮多個 AI 開發的實作教材</strong>
</p>

<p align="center">
  <a href="#學習路線">學習路線</a> ·
  <a href="#教材總覽">教材總覽</a> ·
  <a href="#核心概念">核心概念</a> ·
  <a href="#sdd-與-tdd-開發方式">SDD 與 TDD 開發方式</a>
</p>

這是一份寫給終端機初學者的操作手冊。內容以實際操作為主，帶你安裝工具、學會指揮 AI coding agent，再用 Git 隔開每個 AI 的工作，逐步建立一套可以重複使用的開發流程。

## 學習路線

![學習路線：先讓一個 AI 動手做，再用 Branch 放心地改程式，最後用 Worktree 和 Herdr 讓多個 AI 同時開發](assets/roadmap.svg)

## 先準備實作素材

[課堂練習準備](practice/README.md)提供 agy 與 OpenCode 各章可重建的練習專案，內含程式、筆記、測試與初始 Git commit。每章都附建立指令、操作步驟和驗收方式，沒有自己的專案也能開始。

## 教材總覽

| 階段 | 教材 | 你會學到 | 內容 |
| :--- | :--- | :--- | :--- |
| **1. 讓一個 AI 動手做** | [OpenCode](opencode/README.md) | 開源的 AI coding agent，可使用免費模型 | 10 站 |
| | [Antigravity CLI (agy)](agy/README.md) | Google Antigravity 的終端機 agent，可切換 Gemini、Claude 等模型 | 10 站 |
| **2. 放心地改程式** | [Branch 分支篇](worktree/README.md)（第 01～03 站） | 開分支、合併、解決衝突，AI 改壞了也不影響 main | 準備步驟＋3 站 |
| **3. 讓多個 AI 同時做** | [Worktree 多工篇](worktree/README.md#學習路線)（第 04～07 站） | 每個 AI 一個資料夾，同時開發互不干擾 | 4 站 |
| | [Herdr](herdr/README.md) | 在同一個終端機管理多個 AI，用燈號掌握狀態 | 6 站＋6 關練習 |
| **全程輔助** | [Yazi](yazi/README.md) | 用鍵盤瀏覽與管理檔案，驗收 AI 改的內容 | 6 站 |
| | [Glow](glow/README.md) | 在終端機裡閱讀排版好的 Markdown 文件 | 4 站 |
| **開發方法** | [SDD 與 TDD 開發方式](#sdd-與-tdd-開發方式) | 先定義規格，再用測試逐步實作與驗收 | Spec Kit 範例 |

> [!NOTE]
> 每一章都從入門排到進階，並標示難度（★～★★★）。遇到問題時，可以查閱各章附的速查表與疑難排解。

> [!TIP]
> Agent 工具選一個學就好，兩者的章節安排相近。Branch 與 Worktree 章節不限定 AI 工具。

> [!IMPORTANT]
> **需要先會的 Git 基礎**：Branch 與 Worktree 章節假設你已經知道 commit 是什麼。還不熟的話，請先看 [Git 學習筆記](https://github.com/roberthsu2003/git)。

> [!IMPORTANT]
> **Branch 與 Worktree 是連續的同一章**：請從[章節首頁](worktree/README.md)的「開始之前」開始，第 04 站之後的操作都接著前面的 `ml-notes` 資料夾。

## 核心概念

| 名詞 | 一句話說明 |
| :--- | :--- |
| **AI coding agent** | 能直接操作專案的 AI，由模型和 Harness 組成 |
| **Harness** | 把模型接上真實開發環境的那一層，讓 AI 能讀寫檔案、執行指令，並根據結果繼續修正（[深入了解](harness.md)） |
| **Branch（分支）** | 一條獨立的開發路線，確定沒問題再合併回 main |
| **Worktree** | 讓同一個專案同時有多個工作資料夾，每個資料夾停在各自的分支上 |
| **ADE** | Agentic Development Environment，以 agent 工作流程為中心的開發環境。這類工具還在發展中，介面和標準都尚未定型，本教材以 Herdr 為例 |

## SDD 與 TDD 開發方式

把功能交給 AI coding agent 時，可以用 **SDD** 確定功能要做到什麼，再用 **TDD** 把其中可自動驗證的行為逐一做出來。

### SDD（Spec-Driven Development，規格驅動開發）

先用 `spec.md` 記下功能目標、範圍、預期行為與驗收條件，再以這份規格規劃、實作和驗收。

1. **寫規格**。請 AI 根據需求草擬規格，列出有歧義的地方，由你確認。例如，課堂的密碼檢查練習規定至少 8 個字元，並且至少包含一個大寫字母、一個小寫字母和一個數字。`Abcdefg1` 應通過，`Abcdef1`（只有 7 個字元）與 `Abcdefgh`（缺少數字）應拒絕。
2. **規劃與實作**。請 AI 根據確認後的規格列出修改步驟，再依計畫實作。需求變更時，先更新規格，再調整計畫和程式。
3. **依規格驗收**。逐項核對結果，例如測試剛好 8 個字元的情況，再分別檢查缺少大寫、小寫或數字時的行為。

### GitHub Spec Kit

GitHub Spec Kit 是 GitHub 的開源 SDD 工具組，提供範本與 agent 指令，把需求整理成規格、計畫與任務清單。[GitHub 專案 `github/spec-kit`](https://github.com/github/spec-kit)

在終端機用 `uv tool install specify-cli` 安裝 Spec Kit，接著依你使用的工具選一條指令建立練習專案。[Spec Kit 安裝說明](https://github.com/github/spec-kit/blob/main/docs/installation.md)

| 工具 | 在終端機初始化 | 整合說明 |
| :--- | :--- | :--- |
| Antigravity CLI（`agy`，v1.0.0 以上） | `specify init sdd-demo --integration agy` | [Antigravity 整合](https://github.github.com/spec-kit/integrations/agy.html) |
| OpenCode | `specify init sdd-demo --integration opencode` | [OpenCode 整合](https://github.github.com/spec-kit/integrations/opencode.html) |

在終端機執行 `cd sdd-demo`，再啟動 `agy` 或 `opencode`。以下斜線指令在 agent 的對話框輸入。每完成一步，先確認結果再繼續。

| 步驟 | Antigravity CLI | OpenCode |
| :--- | :--- | :--- |
| 1. 設定專案共用的開發原則，通常每個專案一次 | `/speckit-constitution` | `/speckit.constitution` |
| 2. 描述功能需求，起草 `spec.md` 並確認驗收條件 | `/speckit-specify` | `/speckit.specify` |
| 3. 根據規格建立實作計畫 `plan.md` | `/speckit-plan` | `/speckit.plan` |
| 4. 把計畫拆成可逐項執行的 `tasks.md` | `/speckit-tasks` | `/speckit.tasks` |
| 5. 依任務清單實作功能 | `/speckit-implement` | `/speckit.implement` |
| 6. 對照規格、計畫與任務檢查實作結果 | `/speckit-converge` | `/speckit.converge` |

### TDD（Test-Driven Development，測試驅動開發）

每次選一項新行為，先寫自動化測試，再讓程式通過測試。這個循環稱為 **Red → Green → Refactor**。[Kent Beck 的 TDD 說明](https://newsletter.kentbeck.com/p/canon-tdd)

1. **Red（紅燈）**。先寫測試，例如驗證 `Abcdefg1` 會通過密碼檢查。執行測試，確認它因為預期行為還沒實作而失敗。
2. **Green（綠燈）**。補上讓新測試通過所需的最少程式碼，並執行既有測試，確認原本的功能仍然正常。
3. **Refactor（重構）**。在測試全數通過時，視需要改善命名或簡化程式結構，再跑一次測試，確認行為仍符合預期。

下一輪再加一個案例，例如驗證 `Abcdefgh` 缺少數字時會被拒絕。

### 在同一個任務中搭配使用

先請 AI 把需求寫成 `spec.md`，由你確認驗收條件。實作時，每輪選一個條件寫成測試，請 AI 回報測試先失敗、後通過的結果。完成後再回到規格逐項驗收，檢查是否還有條件沒有被測到。[Herdr 練習：測試當裁判](herdr/practice/03-test-loop/README.md)
