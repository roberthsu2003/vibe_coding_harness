# Antigravity CLI (agy)：在終端機裡和 AI 代理協同開發

**Antigravity CLI (`agy`)** 是 Google Antigravity 的終端機 AI coding agent。它直接在終端機中執行，能讀懂專案、修改程式碼並執行指令。

- **說中文就能用**：用繁體中文說出需求，它會規劃任務、修改檔案並驗證成果。
- **斜線指令**：`/plan`、`/diff`、`/goal` 等快捷功能，一個指令完成常見操作。
- **可以調成你的樣子**：用設定檔、規則和 Skill，讓 AI 照你的方式做事。
- **多種模型可選**：支援 Gemini、Claude 等模型，可隨時切換。
- **Orchestrator 自動協調模型**：規劃模型搭配 Hydrogen 執行修改與測試，詳見 [模型選擇教學](01-install.md#orchestrator自動搭配規劃與執行模型)。

---

## 開始實作

先看[課堂練習準備](../practice/README.md)，下載素材並確認 Git、Python 與 AI 工具。每章開頭都能建立獨立練習專案，單獨選章也能操作，不必先有自己的程式。所有操作依「準備 → 輸入 → 驗收」進行；設定、子代理與 Skill 範例也包含載入與收尾步驟。

## 學習路線

![agy 學習路線](assets/learning-path.svg)

| 站 | 主題 | 難度 | 你會學到 |
| :---: | :--- | :---: | :--- |
| 01 | [安裝與登入](01-install.md) | ★ | 安裝 agy、登入帳號、切換模型與 Orchestrator |
| 02 | [基本操作](02-basics.md) | ★ | 啟動與離開、輸入方式、執行模式、快捷鍵 |
| 03 | [斜線指令](03-slash-commands.md) | ★ | 常用斜線指令，每個都有小範例 |
| 04 | [環境配置](04-config.md) | ★★ | 設定檔位置、常用設定、個人規則、MCP |
| 05 | [Skill 配置](05-skills.md) | ★★ | 建立、使用和管理自己的 Skill |
| 06 | [專案規範與規則](06-agents-md.md) | ★★ | 用 AGENTS.md 讓 AI 遵守專案規範 |
| 07 | [Subagent 子代理](07-subagents.md) | ★★★ | 主代理與子代理分工、`/swarm` 平行協作團隊 |
| 08 | [權限設定與沙盒](08-permissions.md) | ★★★ | 權限規則、終端機沙盒、工具授權 |
| 09 | [指令模式與 Herdr](09-cli-run.md) | ★★★ | `agy -p` 一行指令執行、搭配 Herdr 多工 |
| 10 | [實戰情境](10-scenarios.md) | ★★ | 中斷任務、壓縮對話、Plan 模式、修復失敗測試 |

> [!TIP]
> **時間不多或想先懂觀念？** 讀完 01～03 就能開始用；學 **04～06 站**（個人規則、Skill、MCP、Hook）前，**強烈建議先看 [Rules、Skill、MCP、Hook 共通觀念](../harness-extend/README.md)**——這四項幾乎是現代所有 AI Harness 都具備的共同能力，先用寫 Markdown 講義的零程式碼範例弄懂分工，再回來看 `agy` 的設定檔位置與操作會更容易吸收！07～09 是進階的自動化與團隊工作流程；10 整理常見的實戰應對與 Prompt 寫法。

---

## 📚 參考資料

| 文件 | 用途 |
| :--- | :--- |
| [維護指令與疑難排解](reference.md) | 常用 CLI 子指令、設定檔位置與常見問題排解 |
| [Rules、Skill、MCP、Hook 共通觀念](../harness-extend/README.md) | 學習第 04～06 站前建議先看，用寫 Markdown 講義的範例先掌握跨工具共通觀念 |
| [官方文件](https://antigravity.google/docs) | Google Antigravity 官方技術文件 |
| [官方 CLI Reference](https://antigravity.google/docs/cli/reference/) | 完整的斜線指令、設定項目與命令列參數 |
| [搭配 Herdr 多工環境](../herdr/README.md) | 在同一個終端機同時跑多個 AI 與測試 |

← [回到專案首頁](../README.md)
