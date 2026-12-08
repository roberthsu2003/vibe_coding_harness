# 1-3　擺放位置、名詞區分與盤點練習

> 📍 第 01 章：先看全貌（第 3 / 3 頁）

**這一頁你會學到**：擴充設定要放在「全域」還是「專案」、四個常和四大機制搞混的名詞差別，以及親自盤點目前環境載入了哪些設定。

---

## 1. 放在哪裡：全域還是專案？

![全域與專案擺放決策及四個易混名詞區分圖](../assets/scope-and-terms.svg)

所有擴充方式都分成兩層，判斷方法只有一句話：**「換一個資料夾或課程還用得到嗎？」**

| 比較項目 | 全域（只有你這台電腦用） | 專案（放進專案資料夾，可分享給組員） |
| :--- | :--- | :--- |
| **適合放什麼** | 個人習慣：回覆語言、常用的出題 Skill | 講義規矩：命名慣例、固定章節流程、參考教材 MCP |
| **agy 位置** | `~/.gemini/config/` 底下 | 專案根目錄的 `AGENTS.md` 與 `.agents/` |
| **OpenCode 位置** | `~/.config/opencode/` 底下 | 專案根目錄的 `AGENTS.md`、`opencode.json` 與 `.opencode/` |

> [!WARNING]
> **無論全域層或專案層**，MCP 和 Hook 都會在你的電腦上**執行程式**。安裝全域工具前請確認來源可信；從網路 clone 下來的講義或筆記專案，啟動 AI 之前也要先打開 `.agents/`、`.opencode/` 或設定檔看過，確認沒有可疑指令。

---

## 2. 其他容易搞混的名詞

下面四個名詞常和 Rules、Skill、MCP、Hook 一起出現，差別整理如下：

| 名稱 | 和誰容易搞混 | 差別在哪 |
| :--- | :--- | :--- |
| **自訂斜線指令** | Skill | 斜線指令**只有你輸入 `/指令` 才會觸發**；Skill 可以由 AI 自己判斷要不要用（在 agy 裡 Skill 也能用 `/名稱` 呼叫） |
| **Subagent（子代理）** | Skill | Skill 是給**同一個 AI** 看的手冊；Subagent 是**另開一個 AI**，用乾淨的白板做子任務，只把結論交回主對話 |
| **權限（Permissions）** | Hook | 權限是「允許／詢問／禁止」三選一的固定規則；Hook 可以跑任意檢查腳本，做更細的判斷 |
| **Plugin（外掛）** | 以上全部 | Plugin 是**打包方式**，不是新功能。一個外掛可同時包進 Rules、Skill、Subagent、MCP 與 Hook |

---

## 3. 動手做：盤點你目前的擴充設定

全程不需要寫程式。請先用**檔案總管**（Mac Finder / Windows 檔案總管）建立一個空的練習資料夾 `~/terminal-ai-labs/handout/01`，再在**一般終端機**切換進去並啟動 `agy` 或 `opencode`：

```bash
cd ~/terminal-ai-labs/handout/01
```

進入 AI 對話視窗後，送出這段提示詞：

```text
請盤點目前這個對話載入了哪些擴充設定，分成「規則檔、Skill、MCP 伺服器、Hook 或外掛」四類。
每一項寫出名稱、檔案位置，以及屬於全域還是專案。找不到的類別寫「無」。先不要修改任何檔案。
```

再用工具內建的指令自己對照一次：

| 要看的項目 | agy | OpenCode |
| :--- | :--- | :--- |
| Skill | `/skills` | `/skills` |
| MCP | `/mcp` | `/mcps` |
| Hook | `/hooks` | 終端機執行 `opencode plugin list`（OpenCode 的 Hook 寫在外掛裡） |
| 權限（Permissions） | `/permissions` | 終端機執行 `opencode debug config`（看 `permissions` 欄位） |
| 整體狀態 | `/context`（看白板用量） | `/status`（看連線狀態） |

**驗收**：AI 列出的清單與內建指令看到的相同。這個練習資料夾剛建立還是空的，專案層通常都是「無」；若有出現全域項目，代表你先前設定過個人設定，這是正常的。

---

## ✅ 第 01 章自我檢查

- [ ] 能分清楚一場對話（Session）、一回合（Turn）與 Context Window 的差別，知道 `SessionStart Hook` 只在開新 Session 時執行一次。
- [ ] 能說出 Rules、Skill、MCP、Hook 各在工作流程的哪個時機起作用。
- [ ] 知道四種擴充方式各佔多少白板空間，以及為什麼不常用的長流程該放進 Skill 而不是全部寫進 Rules。
- [ ] 能說明「建議」和「保證」的差別，以及保護重要檔案該交給誰。
- [ ] 能分辨全域與專案設定的差別，以及斜線指令、Subagent、權限、Plugin 的不同。

---

[← 上一頁：1-2 四大擴充機制與選擇指南](02-four-mechanisms.md)　｜　[📖 課程總目錄](../README.md)　｜　[下一頁：2-1 Rules 規則觀念 →](../02-rules/01-concepts.md)
