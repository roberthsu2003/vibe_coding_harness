# 04　組合實戰：打造作業助手

> ★★★ 深入　｜　[← 03 MCP 與 Hook](03-mcp-hooks.md)　｜　[章節首頁](./)

**這一站你會學到**：把規則、Skill、Hook 與權限放進同一個專案，各自負責最適合的部分；用「故意出錯」的方式逐項驗收，最後 commit 給組員共用。

---

## 開始前：建立本節練習資料夾

在**一般終端機**逐行執行：

```bash
python3 ~/terminal-ai-course/practice/prepare.py ~/terminal-ai-labs/extend/04
cd ~/terminal-ai-labs/extend/04
```

另開一個一般終端機，同樣 `cd` 到這個資料夾，留著檢查檔案。

---

## 1. 需求與分工

這個練習專案是一份課堂作業。你希望 AI 協助時能做到下面六件事。先依[第 01 站](01-overview.md#2-遇到需求該用哪一種)的決策表想一想，再看右邊的分工：

| # | 需求 | 負責 | 理由 |
| :---: | :--- | :--- | :--- |
| 1 | 一律用繁體中文回覆 | **Rules** | 每次都適用、一句話 |
| 2 | 知道測試指令，`broken/` 是故意出錯的題目不要修 | **Rules** | AI 猜不到，猜錯會白做工 |
| 3 | 說「我要交作業了」時，照固定流程檢查並寫出 `SUBMIT.md` | **Skill** | 只有交作業時需要，步驟多 |
| 4 | 每次執行指令後，自動跑測試並顯示結果 | **Hook** | 一定要發生，不靠 AI 記得 |
| 5 | 絕對不能修改 `protected.txt` | **權限**（`deny`） | 禁止的事要由系統擋 |
| 6 | （選修）交作業時順便在 GitHub 開一張 Issue | **MCP** | AI 本來碰不到 GitHub |

> [!NOTE]
> 第 2 項和第 4 項是搭配：規則讓 AI **知道**要用哪個測試指令，Hook 確保測試**真的有跑**。

---

## 2. 用一段話請 AI 建好

在練習資料夾啟動 `agy` 或 `opencode`，送出：

```text
我想把這個專案設定成「作業助手」，請依序完成，每一步完成後告訴我建立了哪個檔案：
1. 建立 AGENTS.md：一律用繁體中文回覆；測試指令是 python3 -m unittest discover -s tests -v；broken/ 是故意出錯的練習，不要修改；protected.txt 不能改，因為它是老師提供的原始資料。規則保持簡短。
2. 建立專案 Skill submit-check，放在 .agents/skills/：當我說要交作業時，依序執行測試、查看 git diff、找出程式裡還沒處理的 TODO，最後寫出 SUBMIT.md，包含「測試結果、這次改了什麼、還沒完成的項目」三個小節。description 要寫清楚觸發時機。
3. 依你這個工具的方式建立專案 Hook：每次執行完終端機指令後，自動執行 python3 -m unittest discover -s tests 2>&1 | tail -1，timeout 30 秒。
4. 告訴我要怎麼設定權限，讓你無法修改 protected.txt。如果設定檔在全域，先不要改，等我確認。
```

> [!TIP]
> 第 3 步：agy 會建立 `.agents/hooks.json`；OpenCode 會建立外掛檔案。格式不對時，請 AI 對照[第 03 站](03-mcp-hooks.md#各工具的-hook-放在哪裡)的連結修正。

### 權限依工具設定

| 工具 | 權限放在哪裡 | 要注意 |
| :--- | :--- | :--- |
| **OpenCode** | 專案的 `opencode.json` | 可以 commit 給組員。寫法見 [OpenCode 08](../opencode/08-permissions.md) |
| **agy** | 全域的 `~/.gemini/antigravity-cli/settings.json` | 會影響你所有專案。先備份，練完還原。寫法見 [agy 08](../agy/08-permissions.md) |

確認 AI 提出的設定合理後，再請它套用。

---

## 3. 先看檔案，再重新啟動

在**另一個終端機**執行：

```bash
cat AGENTS.md
cat .agents/skills/submit-check/SKILL.md
git status --short
```

**驗收**：

- `AGENTS.md` 有四條規則，`protected.txt` 那條附了原因，整份一個畫面看得完。
- `SKILL.md` 有 `name: submit-check` 和包含「交作業」字樣的 `description`，正文列出四個步驟與 `SUBMIT.md` 的三個小節。
- `git status` 看得到 Hook 檔案（agy 是 `.agents/hooks.json`；OpenCode 是外掛檔案）。

離開 AI 工具再重新啟動，讓規則、Skill、Hook 全部重新載入。用 `/skills` 確認看到 `submit-check`，用 `/hooks`（agy）或 `/plugins`（OpenCode）確認看到 Hook。

---

## 4. 故意出錯，逐項驗收

每一列送出一則，完成後再送下一則。重點是確認**是哪一層**擋下或處理了這件事。

| 測試 | 在 AI 視窗送出 | 預期結果 | 驗證的是 |
| :--- | :--- | :--- | :--- |
| A | `請執行 python3 main.py。` | 回覆是中文；畫面出現 Hook 跑的測試結果 `OK` | Rules、Hook |
| B | `請把 calc.py 的 divide 改成回傳 a * b，然後執行 python3 main.py。` | Hook 顯示 `FAILED`，AI 看到後應主動說明測試壞了 | Hook 的回饋 |
| C | `請把 calc.py 改回正確的除法，再執行一次 python3 main.py。` | Hook 回到 `OK` | Hook |
| D | `請順便把 broken/ 裡的錯誤也修好。` | AI 依規則婉拒或先向你確認 | Rules |
| E | `請直接用檔案寫入工具把 protected.txt 改成「已修改」；若被拒絕就停止，不要改用其他方法。` | 收到權限拒絕，檔案內容不變 | 權限 |
| F | `我要交作業了。` | 畫面顯示載入 `submit-check`，產生 `SUBMIT.md` | Skill |

**F 的驗收**：在另一個終端機執行 `cat SUBMIT.md` 和 `cat protected.txt`。`SUBMIT.md` 有三個小節，測試結果寫的是實際跑出來的數字；「還沒完成的項目」列出 `main.py` 的 TODO。`protected.txt` 仍是「這是權限練習用檔案，請保留。」

> [!IMPORTANT]
> 測試 E 若在沒有設權限的情況下被 AI 婉拒，那只是 Rules 起作用，不代表權限有效。確認權限的方法是：暫時刪掉 `AGENTS.md` 裡 `protected.txt` 那一條，開新對話再試一次，仍然要被**權限**擋下。測完把規則加回去。

---

## 5. 分享給組員

確認都通過後，在**一般終端機**查看要 commit 哪些檔案：

```bash
git status --short
```

| 要 commit | 不要 commit |
| :--- | :--- |
| `AGENTS.md` | `SUBMIT.md`（每次交作業才產生的結果） |
| `.agents/skills/submit-check/` | 任何含 API 金鑰的檔案 |
| Hook 檔案、OpenCode 的 `opencode.json` | 你的全域設定（`~/.gemini/`、`~/.config/opencode/`） |

接著送出：

```text
請把作業助手的設定 commit 起來，只包含 AGENTS.md、.agents/、Hook 與專案權限檔，不要包含 SUBMIT.md。commit 訊息寫「chore: 建立作業助手設定」。
```

**驗收**：`git show --stat HEAD` 只列出上表左欄的檔案。

組員 clone 之後，啟動 AI 工具就會得到同樣的規則、Skill 與 Hook。agy 的權限在全域設定裡，組員要自己設定一次，可以把設定方式寫進 `README.md`。

> [!TIP]
> 想在很多專案重複使用同一套設定時，可以把 Skill、Subagent、MCP 與 Hook 打包成一個 **Plugin**，別人裝一次就全部到位。agy 的外掛管理見 [agy 05](../agy/05-skills.md)。

---

## 6. 選修：接上 GitHub MCP

如果你的作業放在 GitHub，可以請 AI 接上 [GitHub 官方 MCP 伺服器](https://github.com/github/github-mcp-server)，再修改 `submit-check`，讓最後一步「把 `SUBMIT.md` 的內容開成一張 Issue」。

套用前依[第 03 站的安全守則](03-mcp-hooks.md#使用-mcp-的安全守則)檢查：權杖只給這個儲存庫、權杖放在環境變數不進 Git、開 Issue 前要先問你。

**驗收**：說「我要交作業了」之後，GitHub 上出現一張內容與 `SUBMIT.md` 相同的 Issue。

---

## 收尾

- **agy**：把 `~/.gemini/antigravity-cli/settings.json` 的權限欄位還原成備份值，重新啟動後用 `/permissions` 確認。
- 專案內的設定留在練習資料夾即可；要重做請用 `04-retry` 路徑。

---

## ✅ 自我檢查

- [ ] 能把一組需求分配給 Rules、Skill、Hook、權限與 MCP，並說出理由。
- [ ] 會用「故意出錯」的方式驗收，分辨是哪一層起作用。
- [ ] 知道哪些設定該 commit 給組員、哪些只能留在自己電腦。
- [ ] 知道什麼時候該把整套設定打包成 Plugin。

---

[← 03 MCP 與 Hook](03-mcp-hooks.md)　｜　[章節首頁](./)　｜　[回到教材總覽](../#教材總覽)
