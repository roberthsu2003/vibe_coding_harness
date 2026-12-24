<h1 align="center">終端機 AI 開發入門</h1>

<p align="center">
  <strong>從第一次用 AI 寫程式，到同時指揮多個 AI 開發的實作教材</strong>
</p>

<p align="center">
  <a href="#學習路線">學習路線</a> ·
  <a href="#教材總覽">教材總覽</a> ·
  <a href="#核心概念">核心概念</a> ·
  <a href="sdd-tdd/README.md">SDD 與 TDD 開發方式</a> ·
  <a href="harness-extend/README.md">打造自己的 Harness</a>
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
| **3. 讓多個 AI 同時做** | [Worktree 多工篇](worktree/04-why-worktree.md)（第 04～07 站） | 每個 AI 一個資料夾，同時開發互不干擾 | 4 站 |
| | [Herdr](herdr/README.md) | 在同一個終端機管理多個 AI，用燈號掌握狀態 | 7 站＋6 關練習 |
| **全程輔助** | [Yazi](yazi/README.md) | 用鍵盤瀏覽與管理檔案，驗收 AI 改的內容 | 6 站 |
| | [Glow](glow/README.md) | 在終端機裡閱讀排版好的 Markdown 文件 | 4 站 |
| **開發方法** | [SDD 與 TDD 開發方式](sdd-tdd/README.md) | 從需求釐清、測試與 GitHub Spec Kit 到維護既有專案，實作七個版本的學生成績系統 | 5 章（15 頁） |
| **擴充 Harness** | [Rules、Skill、MCP、Permissions、Hook](harness-extend/README.md) | 以寫 Markdown 講義為例，分清五種擴充與權限控制機制的時機與分工，組成可分享的講義寫作助手 | 7 章（17 頁） |
| **說明成果** | [用動態網站說明你的專案](前端動態框架圖鑑/README.md) | 整理專案事實，依情境選用 GSAP、ScrollTrigger、Chart.js 等框架，做出專案說明網站 | 6 頁＋附錄 |


> [!IMPORTANT]
> **需要先會的 Git 基礎**：Branch 與 Worktree 章節假設你已經知道 commit 是什麼。還不熟的話，請先看 [Git 學習筆記](https://github.com/roberthsu2003/git)。

> [!IMPORTANT]
> **Branch 與 Worktree 是連續的同一章**：請從[章節首頁](worktree/README.md)的「開始之前」開始，第 04 站之後的操作都接著前面的 `ml-notes` 資料夾。

## 核心概念

| 名詞 | 一句話說明 |
| :--- | :--- |
| **AI coding agent** | 能直接操作專案的 AI，由模型和 Harness 組成 |
| **Harness** | 把模型接上真實開發環境的那一層，讓 AI 能讀寫檔案、執行指令，並根據結果繼續修正（[深入了解](harness.md)） |
| **Rules（規則）** | 寫在 `AGENTS.md` 的專案規矩，每次對話都載入（[擴充 Harness](harness-extend/README.md)） |
| **Skill** | 某件工作的固定做法，AI 判斷需要時才讀取 |
| **MCP** | Model Context Protocol，讓 AI 接上檔案、資料庫、GitHub 等外部工具的共通規格 |
| **Hook** | 由 Harness 在固定時機自動執行的指令，例如每次執行指令後自動跑測試 |
| **Branch（分支）** | 一條獨立的開發路線，確定沒問題再合併回 main |
| **Worktree** | 讓同一個專案同時有多個工作資料夾，每個資料夾停在各自的分支上 |
| **ADE** | Agentic Development Environment，以 agent 工作流程為中心的開發環境。這類工具還在發展中，介面和標準都尚未定型，本教材以 Herdr 為例 |

延伸實作｜[用 Rules 或自訂 Skill 讓 agy 指揮 OpenCode，切換上課資料夾並驗收 SDD 成果](herdr/07-sdd-workflow/README.md)
