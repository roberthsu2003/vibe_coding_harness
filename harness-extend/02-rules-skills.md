# 02　Rules 與 Skill：寫給 AI 看的文字

> ★★ 進階　｜　[← 01 全貌](01-overview.md)　｜　[章節首頁](./)　｜　下一站：[03 MCP 與 Hook →](03-mcp-hooks.md)

**這一站你會學到**：好的規則該寫什麼、不該寫什麼；哪些內容要從規則搬到 Skill；以及怎麼把一份過長的 `AGENTS.md` 瘦身，讓兩種工具都讀得到。

> 規則檔與 Skill 的建立、停用、刪除步驟，請看 [OpenCode 05、06](../opencode/05-skills.md) 或 [agy 05、06](../agy/05-skills.md)。這一站專注在**內容怎麼寫、怎麼分**。

---

## 開始前：建立本節練習資料夾

在**一般終端機**逐行執行：

```bash
python3 ~/terminal-ai-course/practice/prepare.py ~/terminal-ai-labs/extend/02
cd ~/terminal-ai-labs/extend/02
```

先不要啟動 AI，第 4 節會先放一份「太長的規則檔」進來。

---

## 1. 好規則長什麼樣？

規則每次對話都會整份載入，所以每一行都要值得佔這個位置。判斷方式：**AI 看程式碼猜不到、而且猜錯會出事的，才寫進去。**

| 要寫 ✅ | 不要寫 ❌ |
| :--- | :--- |
| 跑測試、執行程式的**確切指令** | 「請寫出高品質的程式」這類 AI 本來就會試著做的空話 |
| 專案特有的慣例，例如「套件一律用 `uv add`」 | 程式碼裡一看就知道的事，例如「這是 Python 專案」 |
| 禁止事項，並附上**原因** | 一整套操作教學或長篇範例（搬去 Skill） |
| 常踩的坑，例如「`broken/` 是故意出錯的練習，不要修」 | 只有某個任務才用得到的步驟（搬去 Skill） |

附上原因很有用。「不要用 `pip install`」只是一句命令；「不要用 `pip install`，會裝進系統 Python，弄亂其他專案」能讓 AI 在類似情況（例如 `pip3`、`python -m pip`）也做出正確判斷。

> [!TIP]
> `AGENTS.md` 建議控制在一個畫面讀得完的長度。越長，每一條被認真看待的機會就越低。

---

## 2. 什麼要搬到 Skill？

符合下面任一條，就適合從規則搬到 Skill：

- **只有特定工作才用得到**：例如寫 commit 訊息、出測驗題、整理會議紀錄。
- **有很多步驟或範例**：一段超過十行的流程說明，放在規則裡太佔空間。
- **需要附帶檔案**：範本、參考資料、檢查腳本，Skill 資料夾可以一起放。

### Skill 的三層載入

Skill 省 context 的關鍵是**用到才讀**，而且分三層：

| 層 | 內容 | 何時讀進 context |
| :---: | :--- | :--- |
| 1 | `SKILL.md` 開頭的 `name` 與 `description` | 每次對話開始就載入，所以要短 |
| 2 | `SKILL.md` 的正文（步驟、輸出格式） | AI 判斷這次任務需要這個 Skill 時 |
| 3 | `references/`、`scripts/` 裡的檔案 | 正文叫 AI 去讀或執行時 |

所以 `description` 決定了 Skill 會不會被想起來。寫法要包含**做什麼**和**什麼時候用**：

| `description` | 評語 |
| :--- | :--- |
| `commit 訊息` | ❌ 太短，AI 不知道何時該用 |
| `依照本專案格式撰寫 Git commit 訊息。當使用者要 commit、寫提交說明或整理這次改動時使用。` | ✅ 有用途、有觸發時機 |

---

## 3. 讓兩種工具都讀得到

同一個專案可能有人用 agy、有人用 OpenCode。把檔案放在共通位置，兩邊就不用各維護一份：

| 內容 | 建議位置 | 說明 |
| :--- | :--- | :--- |
| 規則 | 專案根目錄 `AGENTS.md` | agy 與 OpenCode 都會自動讀取 |
| Skill | `.agents/skills/<名稱>/SKILL.md` | agy 的專案 Skill 位置；OpenCode 也會讀這個資料夾 |

> [!NOTE]
> OpenCode 2 不讀 `CLAUDE.md`。如果專案原本有 `CLAUDE.md`，把內容搬進 `AGENTS.md`，各工具才會看到同一份規則。

---

## 4. 動手做：把太長的規則瘦身

### 步驟 1：放入一份太長的規則檔

在**一般終端機**執行，建立一份把所有東西都塞在一起的 `AGENTS.md`：

```bash
cat > AGENTS.md <<'EOF'
# 專案規則

請寫出高品質、易讀、好維護的程式碼。
這是一個 Python 專案。
一律使用繁體中文回覆。
測試指令：python3 -m unittest discover -s tests -v
broken/ 是故意出錯的練習，不要修改。

## Commit 訊息怎麼寫
每次 commit 都要照下面的格式：
1. 第一行是「類型: 摘要」，類型只能是 feat、fix、docs、test、refactor。
2. 摘要用繁體中文，不超過 30 個字，不加句號。
3. 空一行後，用條列寫出改了哪些檔案、為什麼改。
4. 如果有修 bug，最後一行寫「修正：」加上錯誤現象。
範例：
fix: 除以零時回傳友善訊息

- calc.py：b 為 0 時拋出 ValueError 並附中文說明
- tests/test_calc.py：新增除以零的測試

修正：輸入 0 當除數時程式直接當掉
EOF
cat AGENTS.md
```

### 步驟 2：請 AI 拆分

在這個資料夾啟動 `agy` 或 `opencode`，送出：

```text
這份 AGENTS.md 太長了。請依照「規則只放每次都適用、AI 猜不到的事」的原則重新整理：
留下必要的規則；刪掉空話與看程式就知道的內容；把 commit 訊息的寫法搬成一個名叫 commit-message 的專案 Skill，放在 .agents/skills/ 底下。
description 要寫清楚用途與觸發時機。完成後列出你刪了什麼、搬了什麼、為什麼。
```

### 步驟 3：自己檢查檔案

在**一般終端機**執行：

```bash
cat AGENTS.md
cat .agents/skills/commit-message/SKILL.md
```

**驗收**：

- `AGENTS.md` 只剩繁體中文回覆、測試指令、`broken/` 不要修這類短規則，「高品質程式碼」和「這是 Python 專案」已刪除。
- `SKILL.md` 第一行是 `---`，有 `name: commit-message` 和包含觸發時機的 `description`，正文保留四條格式與範例。

如果 AI 把檔案放錯位置，請它移到 `.agents/skills/commit-message/SKILL.md`。

### 步驟 4：開新對話，確認兩者都生效

先重新載入 Skill（agy 用 `/skills reload`，OpenCode 用 `/reload`），開一個新對話，送出：

```text
請把 calc.py 改成除以零時拋出 ValueError，並附上中文說明，補一個對應的測試並執行。完成後幫我 commit。
```

> [!NOTE]
> commit 需要先設定 Git 的姓名與信箱。AI 回報 `Please tell me who you are` 時，依 [Git 學習筆記](https://github.com/roberthsu2003/git)設定後，再請 AI 重新 commit。

**驗收**：

| 檢查項目 | 代表誰生效 |
| :--- | :--- |
| 回覆是繁體中文，執行的是 `python3 -m unittest discover -s tests -v` | Rules |
| 畫面顯示載入了 `commit-message` Skill | Skill 的 `description` 有被看懂 |
| `git log -1` 的訊息符合「類型: 摘要」、條列與「修正：」格式 | Skill 的正文有被照做 |

若沒有自動載入 Skill，不要直接改用 `@commit-message` 或 `/commit-message` 了事，先回頭把 `description` 改得更具體，再開新對話測一次。

---

## 5. 規則與 Skill 不生效時

| 現象 | 先檢查 |
| :--- | :--- |
| AI 偶爾不照規則做 | 規則是否太長、太多條？重要的放前面，並附上原因 |
| 改了規則但 AI 還是舊行為 | 規則在對話開始時載入，請開新對話或重新啟動工具 |
| Skill 從不自動觸發 | `description` 有沒有寫「什麼時候用」？名稱和資料夾名稱是否一致？ |
| 規則和 Skill 說法互相矛盾 | 同一件事只寫在一個地方，另一處刪掉 |

---

## ✅ 自我檢查

- [ ] 能判斷一條規則該留下、刪掉，還是搬成 Skill。
- [ ] 能說出 Skill 三層載入的內容與時機。
- [ ] 寫出的 `description` 同時包含用途與觸發時機。
- [ ] 知道把規則與 Skill 放在哪裡，agy 和 OpenCode 都讀得到。

---

[← 01 全貌](01-overview.md)　｜　[章節首頁](./)　｜　下一站：[03 MCP 與 Hook →](03-mcp-hooks.md)
