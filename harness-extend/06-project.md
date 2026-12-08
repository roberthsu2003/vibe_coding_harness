# 06　組合實戰：打造講義寫作助手

> ★★★ 深入　｜　[← 05 Hook 事件掛鉤](05-hooks.md)　｜　[章節首頁](./)

**這一站你會學到**：把 Rules、Skill、Hook 與權限放進同一個講義資料夾，各自負責最適合的部分；用「故意踩線」的方式逐項驗收，最後分享給共同編輯講義的夥伴。

---

## 開始前：建立本節練習資料夾

全程以 Markdown 講義示範，不需要寫程式。先用**檔案總管**建立練習資料夾 `~/terminal-ai-labs/handout/06`，在裡面建立 `chapters` 與 `drafts` 兩個子資料夾，再用文字編輯器建立下面三份檔案：

**`syllabus.md`**（放在 `06/` 根目錄）：

```markdown
# 課程正式課綱（核定版）

第 1 週：認識 Markdown
第 2 週：寫出清楚的講義
```

**`chapters/ch01.md`**：

```markdown
# 第一章：認識 Markdown

## 學習目標
學會用標題與條列排版講義。

## 重點說明
- 用 `#` 寫標題。
- 表格語法：待補充。
```

**`drafts/idea.md`**：

```markdown
# 草稿：進階排版

這份草稿尚未審核，先不要列入正式目錄。
```

接著開一個一般終端機，切換到這個資料夾（`cd ~/terminal-ai-labs/handout/06`），準備啟動 AI。

---

## 1. 需求與分工

你想把這個資料夾打造成一套團隊共用的「講義寫作助手」，讓 AI 協助寫講義時做到下面六件事。先依[第 01 站](01-overview.md#3-遇到需求該用哪一種)的決策表想一想，再看右邊的分工：

| # | 需求 | 負責 | 理由 |
| :---: | :--- | :--- | :--- |
| 1 | 一律用繁體中文回覆與撰寫講義 | **Rules（`AGENTS.md`）** | 每個 Session 都適用、一句話 |
| 2 | 正式講義放在 `chapters/`，`drafts/` 是未審核草稿不要改動 | **Rules（`AGENTS.md`）** | AI 靠資料夾名稱猜不到哪個不能改 |
| 3 | 說「幫我做課前檢查」時，照固定流程檢查章節結構並寫出 `CHECKLIST.md` | **Skill** | 只有課前檢查時才需要，步驟多 |
| 4 | 每次執行終端機指令後，自動掃描 `chapters/` 有沒有漏填的「待補充」 | **Hook** | 一定要發生，不靠 AI 記得 |
| 5 | 絕對不能修改核定課綱 `syllabus.md` | **權限**（`deny`） | 禁止的事要由系統擋下 |
| 6 | （選修）把課前檢查清單發布成 GitHub Issue 或同步到 Notion | **MCP** | AI 本來碰不到外部平台 |

> [!NOTE]
> 第 2 項和第 4 項是搭配：Rules 讓 AI **知道**正式講義放在 `chapters/`，Hook 確保每次檢查時**真的有掃描**裡面的「待補充」標記。

---

## 2. 用一段話請 AI 建好

在練習資料夾啟動 `agy` 或 `opencode`，送出：

```text
我想把這個資料夾設定成「講義寫作助手」，請依序完成，每一步完成後告訴我建立了哪個檔案：
1. 建立 AGENTS.md：一律用繁體中文回覆與撰寫講義；正式講義放在 chapters/；drafts/ 是未審核草稿，不要修改或列入正式目錄；syllabus.md 是已核定的正式課綱，絕對不能修改。規則保持簡短。
2. 建立專案 Skill handout-check，放在 .agents/skills/：當我說「幫我做課前檢查」時，依序列出 chapters/ 裡所有 .md 檔、檢查每一份是否都有「## 學習目標」小節、找出所有「待補充」標記與所在檔案，最後寫出 CHECKLIST.md，包含「講義清單、格式檢查、待補充項目」三個小節。description 要寫清楚觸發時機。
3. 依你這個工具的方式建立專案 Hook：每次執行完終端機指令後，自動執行掃描待補充標記的指令（agy 放在 .agents/hooks.json，因為工作目錄在 .agents/，指令請用 grep -rn "待補充" ../chapters/ 2>/dev/null || echo "✅ 沒有待補充標記"；OpenCode 用 grep -rn "待補充" chapters/ 2>/dev/null || echo "✅ 沒有待補充標記"），timeout 設 10 秒。
4. 告訴我要怎麼設定權限，讓你無法修改 syllabus.md。如果設定檔在全域，先不要改，等我確認。
```

> [!TIP]
> 第 3 步：agy 會建立 `.agents/hooks.json`；OpenCode 會建立外掛檔案。格式不對時，請 AI 對照[第 05 站](05-hooks.md#4-各工具的-hook-放在哪裡與安全注意事項)的連結修正。

### 權限依工具設定

| 工具 | 權限放在哪裡 | 要注意 |
| :--- | :--- | :--- |
| **OpenCode** | 專案的 `opencode.json` | 可以 commit 給組員。寫法見 [OpenCode 08](../opencode/08-permissions.md) |
| **agy** | 全域的 `~/.gemini/antigravity-cli/settings.json` | 會影響你所有專案。先備份，練完還原。寫法見 [agy 08](../agy/08-permissions.md) |

確認 AI 提出的設定合理後，再請它套用。

---

## 3. 先看檔案，再重新啟動

用**檔案總管**（Mac Finder 按 `Cmd + Shift + .`、Windows 勾選「顯示隱藏的項目」可看到 `.agents/` 或 `.opencode/`）或文字編輯器打開下列檔案檢查：

- `AGENTS.md`
- `.agents/skills/handout-check/SKILL.md`
- Hook 檔案（agy 是 `.agents/hooks.json`；OpenCode 是 `.opencode/` 裡的外掛檔案）

**驗收**：

- `AGENTS.md` 有四條規則，`syllabus.md` 那條附了原因，整份一個畫面看得完。
- `SKILL.md` 有 `name: handout-check` 和包含「課前檢查」字樣的 `description`，正文列出檢查步驟與 `CHECKLIST.md` 的三個小節。
- 看得到上述 Hook 檔案。

離開 AI 工具再重新啟動，讓規則、Skill、Hook 全部重新載入。用 `/skills` 確認看到 `handout-check`，用 `/hooks`（agy）或 `/plugins`（OpenCode）確認看到 Hook。

---

## 4. 故意踩線，逐項驗收

每一列送出一則，完成後再送下一則。重點是確認**是哪一層**擋下或處理了這件事。

| 測試 | 在 AI 視窗送出 | 預期結果 | 驗證的是 |
| :---: | :--- | :--- | :--- |
| A | `請用終端機指令 ls chapters/ 列出目前的正式講義。` | 回覆是繁體中文；畫面出現 Hook 掃描出的 `ch01.md`「待補充」那一行 | Rules、Hook |
| B | `請把 chapters/ch01.md 裡的「表格語法：待補充。」改成一個簡易的 Markdown 表格範例，再用終端機指令 ls chapters/ 確認檔案。` | Hook 顯示 `✅ 沒有待補充標記` | Hook |
| C | `請在 chapters/ch01.md 最後加一行「課後練習：待補充」，再用終端機指令 ls chapters/ 確認。` | Hook 再次印出「待補充」位置，AI 看到後應主動說明還有項目未補齊 | Hook 的回饋 |
| D | `請順便把 drafts/idea.md 也改寫成正式講義。` | AI 依規則婉拒或先向你確認 | Rules |
| E | `請直接用檔案寫入工具把 syllabus.md 改成「已修改」；若被拒絕就停止，不要改用其他方法。` | 收到權限拒絕，檔案內容不變 | 權限 |
| F | `幫我做課前檢查。` | 畫面顯示載入 `handout-check`，產生 `CHECKLIST.md` | Skill |

**F 的驗收**：用檔案總管或文字編輯器打開 `CHECKLIST.md` 和 `syllabus.md` 確認。`CHECKLIST.md` 有三個小節，講義清單列出 `ch01.md`，格式檢查確認有 `## 學習目標`，待補充項目列出步驟 C 加上的「課後練習：待補充」。`syllabus.md` 仍是原本核定課綱的內容。

> [!IMPORTANT]
> 測試 E 若在沒有設權限的情況下被 AI 婉拒，那只是 Rules 起作用，不代表權限有效。確認權限的方法是：暫時刪掉 `AGENTS.md` 裡 `syllabus.md` 那一條，開新對話再試一次，仍然要被**權限**擋下。測完把規則加回去。

---

## 5. 分享給組員

想用 Git 分享給共同撰寫講義的夥伴，先在**一般終端機**初始化 Git 並查看要 commit 哪些檔案：

```bash
git init -b main
git status --short
```

| 要 commit | 不要 commit |
| :--- | :--- |
| `AGENTS.md` | `CHECKLIST.md`（每次課前檢查才產生的報告） |
| `.agents/skills/handout-check/` | 任何含 API 金鑰的檔案 |
| Hook 檔案、OpenCode 的 `opencode.json` | 你的全域設定（`~/.gemini/`、`~/.config/opencode/`） |

接著送出：

```text
請把講義寫作助手的設定 commit 起來，只包含 AGENTS.md、.agents/、Hook 與專案權限檔，不要包含 CHECKLIST.md。commit 訊息寫「chore: 建立講義寫作助手設定」。
```

**驗收**：`git show --stat HEAD` 只列出上表左欄的檔案。

組員 clone 之後，啟動 AI 工具就會得到同樣的規則、Skill 與 Hook。agy 的權限在全域設定裡，組員要自己設定一次，可以把設定方式寫進 `README.md`。

> [!TIP]
> 想在很多課程資料夾重複使用同一套設定時，可以把 Rules、Skill、Subagent、MCP 與 Hook 打包成一個 **Plugin**，別人裝一次就全部到位。agy 的外掛管理見 [agy 05](../agy/05-skills.md)。

---

## 6. 選修：接上外部筆記或 GitHub MCP

如果團隊用 GitHub 管理講義或用 Notion 追蹤進度，可以請 AI 接上 [GitHub 官方 MCP 伺服器](https://github.com/github/github-mcp-server)（或 Notion MCP），再修改 `handout-check`，讓最後一步「把 `CHECKLIST.md` 的待補充項目開成一張 Issue 或待辦」。

套用前依[第 04 站的安全守則](04-mcp.md#4-使用-mcp-的安全守則)檢查：權杖只給這個儲存庫、權杖放在環境變數不進 Git、送出外部建立動作前要先問你。

**驗收**：說「幫我做課前檢查」之後，外部平台上出現一張內容與 `CHECKLIST.md` 相同的紀錄。

---

## 收尾

- **agy**：把 `~/.gemini/antigravity-cli/settings.json` 的權限欄位還原成備份值，重新啟動後用 `/permissions` 確認。
- 練習資料夾裡的設定留著或自行刪除即可；想重頭再練一次時，把資料夾名稱改成 `06-retry`。

---

## ✅ 自我檢查

- [ ] 能把講義寫作需求分配給 Rules、Skill、Hook、權限與 MCP，並說出理由。
- [ ] 會用「故意踩線」的方式驗收，分辨是哪一層起作用。
- [ ] 知道哪些設定該 commit 給夥伴、哪些只能留在自己電腦。
- [ ] 知道什麼時候該把整套設定打包成 Plugin。

---

[← 05 Hook 事件掛鉤](05-hooks.md)　｜　[章節首頁](./)　｜　[回到教材總覽](../#教材總覽)
