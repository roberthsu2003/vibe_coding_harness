# 3-2　動手做：用 Spec Kit 重做成績等級與番茄鐘文章

> 📍 第 03 章：GitHub Spec Kit（第 2 / 2 頁：實作篇）

**這一頁你會學到**：用 Antigravity CLI（agy）或 OpenCode 搭配 Spec Kit，把前兩章的 SDD 與 TDD 串成一條流程。範例 1 用成績等級跑完六個步驟，每一步都帶你檢查；範例 2 拿番茄鐘文章試試看，體會哪些步驟是通用的、哪些是程式專用的。

| 項目 | 說明 |
| :--- | :--- |
| ⏱️ 預估時間 | 安裝約 10 分鐘、範例 1 約 40 分鐘、範例 2 約 30 分鐘 |
| 🧰 需要工具 | `uv`、Python 3.11 以上、`agy`（v1.0.0 以上）或 `opencode`、網路連線 |
| 📚 先讀過 | [3-1 Spec Kit 觀念](01-concepts.md)；做過 [2-2 範例 2](../02-tdd/02-hands-on.md#2-範例-2分數轉成績等級換你自己跑) 會更容易比對 |

| 範例 | 題目 | 怎麼做 | 學到的重點 |
| :---: | :--- | :--- | :--- |
| **範例 1** | 成績等級 | 六個步驟逐一帶你做、帶你檢查 | 用自己寫過的規格，檢查 AI 產出的規格有沒有猜錯 |
| **範例 2** | 番茄鐘文章 | 用同樣步驟寫非程式的內容 | 分辨哪些步驟是通用的「想清楚再做」 |

> [!TIP]
> **自學小撇步**：Spec Kit 產出的文件都很長、看起來很專業。不要被篇幅說服，每一步只抓頁面上列出的**檢查重點**，對照你在前兩章寫過的東西。

---

## 如果手上已有專案

以下兩題示範新建專案。維護既有功能時，先找出原則、對應規格、計畫與任務，記錄目前通過的測試。用[變更單](../templates/change-request.md)整理差異，沿用原功能文件，保留已完成的紀錄。若只整理內部程式碼，先確認原測試能保護對外行為。完整操作見[第 04 章](../04-maintenance/README.md)。

## 1. 準備：安裝 Spec Kit

先確認 `uv` 已安裝（安裝方式見[課堂練習準備](../../practice/README.md)）。用檔案總管建立 `~/terminal-ai-labs` 資料夾（之前建過就跳過），再在**一般終端機**執行：

```bash
uv tool install specify-cli
specify version
```

**預期看到**：`specify version` 印出版本號。Spec Kit 需要 **Python 3.11 以上**，可以用 `python3 --version` 確認。之後想檢查有沒有新版，執行 `specify self check`（只檢查、不會改動安裝）。詳細說明見 [Spec Kit 安裝文件](https://github.com/github/spec-kit/blob/main/docs/installation.md)。

---

## 2. 範例 1：成績等級（六個步驟帶你做）

**情境**：你在第 02 章已經想清楚等級的邊界與錯誤輸入，現在用 Spec Kit 重做一次，專心看每一步產出了什麼。

### 準備：初始化練習專案並啟動 AI

選一組指令執行。想兩套工具各做一次的話，第二次換一個新的專案名稱（例如 `spec-kit-grade-2`）。

**Antigravity CLI**：

```bash
cd ~/terminal-ai-labs
specify init spec-kit-grade --integration agy --script sh
cd spec-kit-grade
agy
```

**OpenCode**：

```bash
cd ~/terminal-ai-labs
specify init spec-kit-grade --integration opencode --script sh
cd spec-kit-grade
opencode
```

**預期看到**：在對話框輸入 `/speckit`，選單會列出 constitution、specify、plan 等指令。整合細節見 [Antigravity 整合](https://github.github.com/spec-kit/integrations/agy.html)、[OpenCode 整合](https://github.github.com/spec-kit/integrations/opencode.html)。

> 下面的步驟以 agy 的寫法（`/speckit-xxx`）示範，OpenCode 請換成 `/speckit.xxx`。

### 步驟 1：設定專案原則

輸入 `/speckit-constitution`，後面接上這段話：

```text
使用 Python 標準函式庫與 unittest。每項新增行為都用測試驗證，先確認測試因缺少行為而失敗，再實作。既有測試通過後才算完成。
```

**檢查重點**：打開 `.specify/memory/constitution.md`，確認「先寫測試、看到失敗再實作」有被寫進去。檔案最上方如果有一段 `<!-- Sync Impact Report ... -->` 註解，那是 AI 記錄這次改了什麼，可以忽略。

### 步驟 2：寫規格

輸入 `/speckit-specify`，後面接上需求：

```text
新增課堂用的成績等級轉換函式。輸入 0 到 100 的整數分數，回傳 A、B、C、D 或 F。
90–100 為 A、80–89 為 B、70–79 為 C、60–69 為 D、0–59 為 F，每個等級包含下限。
小於 0 或大於 100 的分數要拋出 ValueError。這次的範圍是函式與自動化測試。
請為每個等級的下限、剛好低於下限的分數、0 分、100 分，以及 -1、101 都列出驗收案例。
```

**檢查重點**：打開 `specs/` 底下新產生的資料夾（例如 `specs/001-grade-conversion/`，英文名可能不同），找到 `spec.md`，確認驗收案例包含以下這些（編號和寫法可能不同）：

| 輸入 | 預期 | 輸入 | 預期 |
| :---: | :---: | :---: | :---: |
| `100` | `"A"` | `60` | `"D"` |
| `90` | `"A"` | `59` | `"F"` |
| `89` | `"B"` | `0` | `"F"` |
| `80` | `"B"` | `101` | `ValueError` |
| `70` | `"C"` | `-1` | `ValueError` |

這張表應該和你在 [第 02 章範例 2](../02-tdd/02-hands-on.md#步驟-1先補規格sdd) 用的規格一致。不一致的地方，先請 AI 修正 `spec.md` 再往下走。

> [!NOTE]
> **為什麼要和自己寫的規格比對？** Spec Kit 產出的規格看起來都很專業，但「看起來專業」不等於「符合你的需求」。你已經想清楚邊界和錯誤輸入，正好用來檢查 AI 有沒有猜錯。

### 步驟 3：寫計畫

輸入 `/speckit-plan`，後面接上實作方向：

```text
把 score_to_grade 放在專案根目錄的 grade.py，測試放在同層的 test_grade.py。使用 Python 標準函式庫，測試指令使用 python3 -m unittest -v。
```

**檢查重點**：打開同一個資料夾裡的 `plan.md`，確認檔名和測試指令跟你說的一樣。這些決定會影響你等一下怎麼自己驗收。旁邊可能多出 `research.md`、`quickstart.md` 等附帶檔案，這一題可以略過。

### 步驟 4：拆任務

輸入 `/speckit-tasks`，打開 `tasks.md`，檢查兩件事：

1. 每個驗收案例都有對應的任務，特別是 `101`、`-1` 這兩個錯誤輸入沒有被漏掉。
2. 每一輪都是「**寫測試 → 觀察失敗 → 補程式 → 重跑**」的順序。

如果某一輪是先寫程式、後寫測試，請 AI 調整順序。

### 步驟 5：實作，先只做一輪

輸入 `/speckit-implement`。先讓 AI 只完成第一小輪：

```text
先只做第一輪任務。告訴我新增了哪個測試、實作前它為什麼失敗、實作後全部測試的結果。
```

**檢查重點**：AI 的回報裡有 `FAIL` 或 `AssertionError` 這類**實作前的失敗訊息**。確認它真的先看到紅燈，再讓它繼續完成其餘任務：

```text
很好，請照同樣的節奏完成其餘任務，每一輪都回報實作前的失敗原因。
```

### 步驟 6：對照驗收，最後自己跑測試

輸入 `/speckit-converge`，讀它的回報。如果有缺項，它會把缺的部分**追加成新任務**寫進 `tasks.md`；這時再輸入 `/speckit-implement` 完成新任務，接著再跑一次 converge，直到它回報 **Converged**（已收斂）。工作流程細節見 [Spec Kit 快速上手](https://github.github.com/spec-kit/quickstart)。

最後在**一般終端機**自己跑一次測試：

```bash
cd ~/terminal-ai-labs/spec-kit-grade
python3 -m unittest -v
```

**預期看到**：`Ran 10 tests` 和 `OK`（如果規格多列了案例，數字會更多）。

> [!IMPORTANT]
> **AI 說完成了，為什麼還要自己跑？** AI 的回報是它對結果的描述，測試輸出才是實際結果。自己親眼看到 `OK`，才算真正驗收。

### ✅ 範例 1 驗收清單

- [ ] 專案原則裡有「先寫測試、看到失敗再實作」。
- [ ] `spec.md` 的驗收案例涵蓋 10 個邊界與錯誤輸入，和你自己寫的規格一致。
- [ ] `tasks.md` 每一輪都是先寫測試、再寫程式。
- [ ] 實作第一輪時，AI 有回報實作前的失敗原因。
- [ ] 自己在一般終端機看到 `Ran 10 tests`（或更多）和 `OK`。
- [ ] 對照[完成版函式](../examples/03-grade/grade.py)和[完成版測試](../examples/03-grade/test_grade.py)，找不到被漏掉的邊界。

---

## 3. 範例 2：番茄鐘文章（用 Spec Kit 寫非程式的內容）

**情境**：Spec Kit 是為軟體開發設計的，但規格、計畫、任務、驗收這些步驟，寫文章一樣用得上。這一題拿第 01 章的番茄鐘文章來試，看看哪些步驟真的有幫助。

### 準備：另建一個專案

先離開 AI（`/exit`），在一般終端機執行（OpenCode 請把 `agy` 換成 `opencode`）：

```bash
cd ~/terminal-ai-labs
specify init spec-kit-article --integration agy --script sh
cd spec-kit-article
agy
```

### 步驟 1：專案原則改成寫作規矩

「先寫測試」不適合文章，這次改寫成寫作的共通規矩：

```text
/speckit-constitution 所有文章使用繁體中文 Markdown，用「你」稱呼讀者，不推薦任何 App 或產品。每篇文章完成後都要依規格逐條驗收，並引用原句當作證據。
```

### 步驟 2：寫規格

```text
/speckit-specify 寫一篇 Markdown 短文 pomodoro.md，向沒聽過番茄鐘的高中生介紹番茄鐘工作法。
內容包含番茄鐘是什麼、4 個步驟、常見問題，不寫歷史和 App 推薦，內文 300 到 600 字。
請把驗收條件寫成可以逐條檢查的清單。
```

**檢查重點**：對照第 01 章的[完成版規格](../examples/01-article/SPEC.md)，看看 Spec Kit 的驗收條件有沒有漏掉「只有一個 `#` 標題」「每 4 輪休息 15 到 30 分鐘」「被打斷怎麼辦」這類細節。缺的請 AI 補上。

### 步驟 3～6：照順序走完

依序執行 `/speckit-plan`、`/speckit-tasks`、`/speckit-implement`、`/speckit-converge`。每一步都打開產出看一眼：

| 步驟 | 檢查重點 |
| :--- | :--- |
| `/speckit-plan` | 計畫裡的段落結構，等於第 01 章的 `outline.md` 嗎？ |
| `/speckit-tasks` | 任務是不是一段一段寫？每項任務有對應的驗收條件嗎？ |
| `/speckit-implement` | AI 有沒有硬要寫測試？如果有，只保留能自動檢查的部分（字數、標題數、步驟數） |
| `/speckit-converge` | 逐條驗收時有沒有引用原句？ |

### 步驟 7：想一想，哪些步驟對文章有用？

做完後填寫下表，再打開下方的參考答案對照：

| 步驟 | 對文章有用嗎？為什麼？ |
| :--- | :--- |
| 專案原則 | |
| 寫規格、寫計畫 | |
| 拆任務 | |
| 實作時先寫測試 | |
| 對照驗收 | |

<details>
<summary>💡 參考答案</summary>

| 步驟 | 對文章有用嗎？ |
| :--- | :--- |
| 專案原則 | 部分有用。「先寫測試」不一定適用，但「語氣一致、不推薦產品」這類規矩很適合 |
| 寫規格、寫計畫 | 有用，計畫就是大綱 |
| 拆任務 | 有用，可以一段一段寫、一段一段檢查 |
| 實作時先寫測試 | 只對能自動檢查的條件有用，例如標題數、步驟數、字數（見第 02 章自我挑戰 2） |
| 對照驗收 | 有用，記得請 AI 引用原句當證據 |

</details>

### ✅ 範例 2 驗收清單

- [ ] `spec-kit-article/` 裡有 `pomodoro.md`，以及 `specs/` 底下的三份文件。
- [ ] 專案原則是寫作規矩，不是「先寫測試」。
- [ ] 驗收條件和第 01 章的規格比對過，缺的細節都補上了。
- [ ] 填完「哪些步驟對文章有用」的表格，並能說出一個理由。

> [!NOTE]
> **為什麼要拿文章來試？** 看看工具的哪些部分是通用的「想清楚再做」，哪些是程式專用的。以後遇到報告、企劃書這類工作，你就知道怎麼借用這套方法。

---

## 4. 兩個範例比一比

| | 範例 1：成績等級 | 範例 2：番茄鐘文章 |
| :--- | :--- | :--- |
| 專案原則 | 先寫測試、看到失敗再實作 | 語氣一致、不推薦產品、逐條引用原句驗收 |
| 規格怎麼檢查 | 對照第 02 章的 10 個邊界與錯誤輸入 | 對照第 01 章的 8 條驗收案例 |
| 實作 | Red → Green → Refactor | 一段一段寫，只有部分條件能自動測試 |
| 最後怎麼驗收 | 自己跑 `python3 -m unittest -v` | 逐條核對，AI 引用原句 |

---

## 5. 卡關排解

| 遇到的狀況 | 先檢查這幾件事 |
| :--- | :--- |
| **斜線指令沒出現在選單** | 從練習專案**根目錄**重新啟動 AI。agy 可檢查 `.agents/skills/speckit-specify/SKILL.md` 等資料夾，OpenCode 可檢查 `.opencode/commands/`；agy 版本需 v1.0.0 以上 |
| **`specify: command not found`** | 重新執行 `uv tool install specify-cli`，並確認 `uv` 的工具路徑已加入 PATH（重開終端機再試） |
| **`specify init` 出現 `No matching release asset found`** | 你用的是舊版寫法 `--ai`，或安裝了舊版 CLI。請更新後改用 `--integration agy`（或 `opencode`） |
| **converge 一直沒有回報 Converged** | 打開 `tasks.md` 看它追加了什麼任務，再跑一次 implement；同樣的缺項反覆出現時，先檢查 `spec.md` 是不是寫得互相矛盾 |
| **規格有產出，計畫或程式寫不進去** | 確認 AI 目前可以修改檔案。OpenCode 可用 `Shift+Tab` 切到 Build，再執行需要寫檔的步驟 |
| **測試顯示 `OK`，但案例數偏少** | 對照 `spec.md` 的驗收案例和測試名稱，找出沒被測到的條件 |
| **`Ran 0 tests`** | 先檢查目前資料夾，以及 `test_grade.py` 的檔名 |
| **AI 回報「完成」，想自己確認** | 打開 `spec.md`、`plan.md`、`tasks.md`，再從一般終端機看實際的測試輸出 |

---

## 6. 自我挑戰（不看答案試試看）

1. **用 Spec Kit 重做密碼檢查**：另建 `spec-kit-password` 專案，從頭走一次六個步驟，這次**不看上面的說明**，自己判斷每一步該檢查什麼。最後應看到 `Ran 7 tests` 和 `OK`。
2. **需求變更**：學校改成「A+ 為 95–100」。回到 `spec-kit-grade`，從**修改規格**開始，再讓 Spec Kit 更新計畫與任務，最後用 TDD 加上新的測試。想一想：哪幾個既有的驗收案例要跟著改？

<details>
<summary>💡 參考方向（先自己想再打開）</summary>

1. 寫規格時可以這樣說：「新增課堂用的密碼規則檢查函式。輸入為字串，結果為 True 或 False。合格密碼至少 8 個字元，且至少各含一個 A–Z、a–z 與 0–9。其他字元可保留並計入長度。請列出剛好 8 字元、7 字元、分別缺少大寫／小寫／數字、含有標點，以及全形數字等驗收案例。」檢查規格時，對照第 01 章範例 2 的 AC-01 到 AC-07。
2. 新增的邊界是 `95 → "A+"` 與 `94 → "A"`；原本的 `100 → "A"` 要改成 `100 → "A+"`。`90 → "A"`、`89 → "B"` 不變。順序應該是：先改 `spec.md`，再請 AI 更新 `plan.md`、`tasks.md`，最後實作時先看到 `95` 的測試紅燈才改程式。

</details>

---

## ✅ 第 03 章自我檢查

- [ ] 能說出 Spec Kit 六個步驟，以及各自對應前兩章的哪一步。
- [ ] 能分辨哪些規矩適合寫進專案原則、哪些屬於單一功能的規格。
- [ ] 完成範例 1，自己在終端機看到 `spec-kit-grade` 的測試全部通過。
- [ ] 完成範例 2，能說出 Spec Kit 哪些步驟對文章有用、哪些是程式專用的。

---

[← 上一頁：3-1 Spec Kit 觀念](01-concepts.md)　｜　[📖 課程總目錄](../README.md)　｜　[下一章：修改既有專案 →](../04-maintenance/README.md)
