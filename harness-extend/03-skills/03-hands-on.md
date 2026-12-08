# 3-3　動手做：打造自己的 Skill（quiz-maker 與 glossary-maker）

> 📍 第 03 章：Skill 技能（第 3 / 3 頁：自訂實作篇）

**這一頁你會學到**：自己動手打造專屬的專案 Skill。先把塞滿出題步驟的過長 `AGENTS.md` 瘦身，拆出 `quiz-maker` Skill；再從零打造附 `references/` 範本的 `glossary-maker` Skill，並驗證「該觸發」與「不該觸發」的差別。

| 項目 | 說明 |
| :--- | :--- |
| 🧰 需要工具 | `agy` 或 `opencode`（擇一）、檔案總管、文字編輯器 |
| 📚 先讀過 | [3-1 體驗外部 Skill](01-external-skills.md)、[3-2 Skill 技能觀念](02-concepts.md)（知道三層漸進載入與 `description` 寫法） |

| 範例 | 你會親手做什麼 | 學到的重點 |
| :---: | :--- | :--- |
| **範例 1** | 請 AI 把過長的 `AGENTS.md` 拆成 `quiz-maker` Skill | 長流程放 Skill、短規矩留在 Rules |
| **範例 2** | 用一句話請 AI 從零建立 `glossary-maker`，附 `references/` 範本 | 第 3 層附錄的用法，以及 Skill **不該**觸發時就不會出現 |

> [!TIP]
> **自學小撇步**：Skill 的成敗幾乎都在 `description`。每次 AI 沒有自動載入 Skill，先回頭修 `description`，不要直接改成手動點名了事。

---

## 1. 準備練習資料夾與範例檔案

兩個範例沿用 3-1 建立的 `~/terminal-ai-labs/handout/03` 資料夾（如果你還沒做完 3-1 的移除步驟，建議先移除剛才那兩個外部 Skill，方便等一下觀察自訂 Skill 清單）。

在 `03/` 底下用**檔案總管**建立子資料夾 `chapters`，再用**文字編輯器**新增下面兩份檔案：

**`chapters/ch01-markdown.md`**：

````markdown
# 第一章：認識 Markdown

## 標題階層
使用 `#` 符號表示標題，一個 `#` 是主標題，兩個 `##` 是次標題，建議一頁只有一個主標題。

## 清單與重點提醒
- 無序清單使用 `-` 或 `*` 開頭。
- 有序清單使用 `1.`、`2.` 標記步驟。
- 重要提醒可以用 `>` 引用區塊突顯出來。
````

**`AGENTS.md`**（故意把空話與長流程全塞在一起，放在 `03/` 根目錄）：

````markdown
# 講義寫作規則

請寫出高品質、流暢、對學生有幫助的講義。
這個資料夾用來放 Markdown 講義。
一律使用繁體中文回覆與撰寫講義。
正式講義放在 chapters/，專有名詞第一次出現請附英文原文。
syllabus.md 是已公告的正式課綱，不要修改。

## 課後複習測驗怎麼出
每次為講義出複習測驗時，都要照下面的格式：
1. 根據指定講義內容，出 3 題繁體中文單選題，每題有 A、B、C、D 四個選項。
2. 題目難度由淺入深（第 1 題考記憶、第 2 題考理解、第 3 題考情境應用）。
3. 正確答案與詳解統一放在每題下方的 `<details>` 折疊區塊裡，不要直接露在題目旁邊。
4. 每題詳解最後一行寫「出處：」加上對應的講義小節名稱。
範例：
### 第 1 題：...
A. ...
B. ...
C. ...
D. ...

<details>
<summary>查看解答</summary>

- **答案**：B
- **解析**：...
- **出處**：標題階層

</details>
````

---

## 2. 範例 1：把過長規則拆成 `quiz-maker` Skill

**情境**：你只是想問 AI「這段話通順嗎？」，它卻在每個 Session 一開始就把幾十行出題格式貼上白板。把出題流程搬進 Skill，只有出題時才載入。

### 步驟 1：請 AI 幫忙瘦身與拆分

在**一般終端機**切換進資料夾並啟動 `agy` 或 `opencode`：

```bash
cd ~/terminal-ai-labs/handout/03
```

送出以下請求：

```text
這份 AGENTS.md 太長了。請依照「Rules 只放每個 Session 都適用、AI 猜不到的短規矩」的原則重新整理：
1. 精簡 AGENTS.md：保留必要的規則，刪掉空話與看資料夾就知道的內容。
2. 把「課後複習測驗怎麼出」搬成一個名叫 quiz-maker 的專案 Skill，放在 .agents/skills/quiz-maker/SKILL.md。
3. SKILL.md 的 description 要寫清楚用途與觸發時機。
完成後列出你刪了什麼、搬了什麼、為什麼。
```

### 步驟 2：檢查產出的兩個檔案

用檔案總管或文字編輯器打開 `AGENTS.md` 與 `.agents/skills/quiz-maker/SKILL.md`。若看不到 `.agents/`，Mac Finder 按 `Cmd + Shift + .`，Windows 檔案總管勾選「顯示隱藏的項目」。

**`SKILL.md` 大致會長這樣**（AI 的用字可能不同，重點是結構）：

```markdown
---
name: quiz-maker
description: 根據指定的 Markdown 講義產出 3 題繁體中文單選題，答案與詳解收在 <details> 折疊區並標出處。當使用者要出測驗、課後複習題或練習題時使用。
---

# 課後複習測驗出題流程

1. 根據指定講義內容，出 3 題單選題……
（以下保留原本四條格式與範例）
```

- [ ] **`AGENTS.md`**：只剩繁體中文、講義放 `chapters/` 與專有名詞附英文、`syllabus.md` 不要修改這類簡短規矩；「高品質講義」「這是 Markdown 資料夾」等空話已被刪掉。
- [ ] **`SKILL.md`**：第一行是 `---`，有 `name: quiz-maker` 與寫出觸發時機的 `description`，正文完整保留四條出題格式與 `<details>` 折疊範例。

### 步驟 3：重新載入並開新 Session 實測

先重新載入 Skill（agy 輸入 `/skills reload`；OpenCode 輸入 `/reload`），接著輸入 `/clear` 開新 Session。用一句**自然的中文**測試，故意不手動輸入 `/quiz-maker`：

```text
請讀 chapters/ch01-markdown.md，幫我出一份課後複習測驗，存成 chapters/quiz-ch01.md。
```

| 檢查項目 | 代表哪一層生效？ |
| :--- | :--- |
| 回覆與測驗使用繁體中文，專有名詞附英文原文 | **`AGENTS.md`（Rules）** |
| 畫面顯示 AI 自動載入了 `quiz-maker` Skill | **Skill 第 1 層（`description`）被看懂** |
| `chapters/quiz-ch01.md` 有 3 題單選題，答案收在 `<details>` 並標出「出處：」 | **Skill 第 2 層（正文規範）被照做** |

### ✅ 範例 1 驗收清單

- [ ] `AGENTS.md` 明顯變短，且出題格式已經不在裡面。
- [ ] 沒有手動點名，AI 也自動載入了 `quiz-maker`。
- [ ] `chapters/quiz-ch01.md` 的三題答案都收在 `<details>` 裡，每題都有「出處：」。

> [!TIP]
> 若 AI 沒有自動載入 `quiz-maker`，請回頭在 `SKILL.md` 的 `description` 補上更明確的觸發時機（例如加上「出題」「小考」「複習題」等說法），重新載入後再開新 Session 測一次。

---

## 3. 範例 2：從零打造附範本的 `glossary-maker` Skill

**情境**：每章講義最後都要附一張「名詞對照表」，格式固定：中文名詞、英文原文、一句話解釋、出現在哪一節。範本有點長，你希望它放在附錄，真的要做名詞表時才讓 AI 翻開。這次**不先準備任何檔案**，直接用一句話請 AI 建好整個 Skill。

### 步驟 1：用自然語言請 AI 建立 Skill

在同一個資料夾的 AI 視窗送出（只要描述你要什麼，結構交給 AI 規劃）：

```text
請幫我在 .agents/skills/glossary-maker/ 建立一個專案 Skill，用來替講義整理「名詞對照表」。
要求：
- 表格欄位是：中文名詞、英文原文、一句話解釋、出現小節。
- 表格的完整範本和兩個填好的範例放在 references/template.md，SKILL.md 正文只寫步驟，並在步驟裡指示「先讀 references/template.md 再動手」。
- description 要寫清楚用途和觸發時機。
建立完成後，列出資料夾結構，並說明哪些內容分別屬於三層漸進載入的第 1、2、3 層。
```

### 步驟 2：檢查資料夾結構與三層分工

用檔案總管打開 `.agents/skills/glossary-maker/`，應該看到：

```text
.agents/skills/glossary-maker/
├── SKILL.md              # 第 1 層：開頭的 name、description；第 2 層：正文步驟
└── references/
    └── template.md       # 第 3 層：完整表格範本與範例
```

用文字編輯器打開兩個檔案，對照下表確認：

| 層級 | 應該在哪裡？ | 檢查重點 |
| :---: | :--- | :--- |
| 第 1 層 | `SKILL.md` 開頭 `---` 之間 | `description` 有「做什麼」＋「什麼時候用」，例如「當使用者要整理名詞、術語表、專有名詞對照時使用」 |
| 第 2 層 | `SKILL.md` 正文 | 步驟裡有一句「先讀 `references/template.md`」，**沒有**把整張範本塞在這裡 |
| 第 3 層 | `references/template.md` | 有四欄表格範本與兩個填好的範例 |

### 步驟 3：重新載入並做「該觸發」測試

重新載入 Skill（agy `/skills reload`；OpenCode `/reload`），輸入 `/clear` 開新 Session，送出：

```text
幫我把 chapters/ch01-markdown.md 裡出現的專有名詞整理成一張名詞表，加在講義最後面。
```

**預期看到**：
1. 畫面顯示載入了 `glossary-maker`（第 1 層被看懂）。
2. 接著出現 AI 讀取 `references/template.md` 的紀錄（第 3 層被翻開）。
3. `ch01-markdown.md` 最後多了一張四欄表格，至少包含「標題（Heading）」「清單（List）」「引用區塊（Blockquote）」這類名詞。

### 步驟 4：做「不該觸發」測試

再輸入 `/clear` 開新 Session，送出一個跟名詞表**無關**的請求：

```text
chapters/ch01-markdown.md 的第一段讀起來通順嗎？給我一句修改建議就好，不用改檔案。
```

**預期看到**：AI 直接回答，畫面上**不會**出現載入 `glossary-maker` 或 `quiz-maker` 的紀錄。這就是三層漸進載入省空間的地方：用不到的 Skill 只佔 `description` 那一兩行。

### ✅ 範例 2 驗收清單

- [ ] `.agents/skills/glossary-maker/` 底下有 `SKILL.md` 與 `references/template.md`。
- [ ] 範本放在 `references/template.md`，沒有整段塞在 `SKILL.md` 正文。
- [ ] 「該觸發」測試中，AI 有載入 Skill **並且**讀了 `references/template.md`。
- [ ] 「不該觸發」測試中，AI 沒有載入任何 Skill。
- [ ] 輸入 `/skills`（agy）或查看 Skill 清單時，能同時看到 `quiz-maker` 與 `glossary-maker`。

> [!NOTE]
> **兩個範例的差別**：範例 1 是「已經有內容、搬家整理」，適合改造舊專案；範例 2 是「只有想法、請 AI 起草」，適合新流程。兩種情況最後都要**你自己**打開檔案確認 `description` 和分層合理，不要只看 AI 說「完成了」。

---

## 4. 卡關排解

| 常見問題 | 檢查方向 |
| :--- | :--- |
| 輸入 `/skills` 看不到剛建好的 Skill | 確認路徑是 `.agents/skills/<名稱>/SKILL.md`（`.agents` 有 **s**、檔名全大寫 `SKILL.md`），並執行 `/skills reload`（或 `/reload`） |
| AI 永遠不會自動觸發這個 Skill | `description` 寫太短，補上「當使用者想……時使用」的觸發情境與常見說法 |
| AI 載入了 Skill 卻沒讀 `references/template.md` | 在 `SKILL.md` 正文第一步明確寫「動手前先讀取 `references/template.md`」 |
| 問無關的事也觸發 Skill | `description` 寫得太廣（例如「處理講義時使用」），改成具體的使用情境 |
| `AGENTS.md` 和 `SKILL.md` 規定打架 | 同一件事只寫在一個地方，把重複段落從另一邊刪掉 |

---

## 5. 自我挑戰（不看答案試試看）

1. **修壞掉的 `description`**：把 `glossary-maker` 的 `description` 故意改成只剩「名詞表」三個字，重新載入後再做一次步驟 3，看看還會不會自動觸發？再改回完整版比較。
2. **再做一個 Skill**：用一句話請 AI 建立 `chapter-template` Skill，功能是「開新章節時套用固定的五段式版型」，五段的內容由你決定。建立後用「幫我開一份第二章講義，主題是超連結」測試。

<details>
<summary>💡 參考方向（先自己想再打開）</summary>

1. 只寫「名詞表」時，AI 可能在你說「名詞表」時觸發，但說「整理專有名詞」「術語對照」時就想不起來。`description` 要涵蓋使用者**可能的各種說法**。
2. 請求範例：「請建立 .agents/skills/chapter-template/ Skill，開新章節時套用五段式版型：學習目標、為什麼要學、語法說明、範例、課後練習。description 要寫清楚觸發時機。」驗收時檢查新講義是否剛好五段、順序正確。

</details>

---

## ✅ 第 03 章自我檢查

- [ ] 能從 GitHub 安全安裝 2 個外部 Skill（檢查來源與 `SKILL.md` 內容），用面板、指令或 Prompt 確認安裝，實際測試後再乾淨移除。
- [ ] 能說明為什麼長流程與固定輸出格式應該從 `AGENTS.md` 搬進 `SKILL.md`。
- [ ] 能說出 Skill 三層漸進載入的內容與各層進入白板的時機。
- [ ] 能寫出同時包含「做什麼」和「什麼時候用」的 `description`。
- [ ] 實際完成 `AGENTS.md` 瘦身與 `quiz-maker` 拆分，並用自然語言成功觸發。
- [ ] 實際建立過帶 `references/` 的 `glossary-maker`，並驗證「該觸發」與「不該觸發」兩種情況。

---

[← 上一頁：3-2 Skill 技能觀念](02-concepts.md)　｜　[📖 課程總目錄](../README.md)　｜　[下一頁：4-1 體驗外部 MCP →](../04-mcp/01-external-mcp.md)
