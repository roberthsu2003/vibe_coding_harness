# 03　Skill 技能：按需載入的工作手冊

> ★★ 進階　｜　[← 02 Rules 規則](02-rules.md)　｜　[章節首頁](./)　｜　下一站：[04 MCP 外部工具 →](04-mcp.md)

**這一站你會學到**：為什麼有了 `AGENTS.md`（Rules）還需要 Skill、Skill 如何用「三層漸進載入」大幅節省 Context Window、怎麼寫出會被 AI 自動想起來的 `description`，以及如何親手把一份太長的 `AGENTS.md` 瘦身成一個獨立的 Skill。

> Skill 的詳細管理指令（停用、刪除、安裝社群或官方外掛），可再對照 [OpenCode 05](../opencode/05-skills.md) 或 [agy 05](../agy/05-skills.md)。

---

## 開始前：建立本節練習資料夾

全程以 Markdown 講義示範，不需要任何程式專案。先用**檔案總管**建立練習資料夾 `~/terminal-ai-labs/handout/03`，並在裡面建立一個 `chapters` 子資料夾。

先不要啟動 AI，第 4 節會放入範例講義與一份需要瘦身的 `AGENTS.md`。

---

## 1. 為什麼有了 Rules，還要多學一個 Skill？

上一站學到：`AGENTS.md` 就像「員工守則」，一開新 Session 就會**整份貼上白板（Context Window）**。
但實際工作時，我們有很多「**只有特定場合才用得到、步驟又很長**」的作業規範——例如：
- 寫完一章講義後，「根據講義出 3 題複習單選題，答案收在 `<details>` 折疊區並標出出處」
- 準備上課前，「檢查每一章是否都有學習目標與待補充標記，整理成課前檢查表」
- 開新章節前，「套用固定的五段式講義版型」

如果把這三件事的詳細步驟和範例全部塞進 `AGENTS.md`，就算你今天只是想問 AI 一個小問題，白板一開場就被這幾百行文字佔滿！
**Skill 就是為了解決這個問題而生的：它就像放在書架上的「專門工作手冊」**——平時只記住書名和簡介，真正要用到那件工作時，AI 才把整本手冊拿下來翻開照做。

### Rules、斜線指令、Skill、Subagent 一次分清楚

| 項目 | 生活比喻 | 何時載入／誰觸發 | 最核心的優勢 |
| :--- | :--- | :--- | :--- |
| **Rules（`AGENTS.md`）** | 貼在牆上的員工守則 | 開新 Session **整份載入** | 每次都生效，適合放簡短的共通規矩 |
| **自訂斜線指令** | 常用句型快捷鍵 | 必須**由你主動輸入 `/指令`** | 你想用才按，不會誤觸發 |
| **Skill（技能）** | 書架上的工作手冊 | 平時只載入目錄；**AI 判斷需要時才讀全文**（也可用 `/名稱` 或 `@名稱` 呼叫） | **最省 Context Window**，可夾帶長流程、範例與參考檔 |
| **Subagent（子代理）** | 派出去幫忙的助手 | 另開一個獨立的白板執行子任務 | 主對話不會被大量翻找檔案的過程塞爆 |

---

## 2. Skill 省空間的秘密：三層漸進載入（Progressive Disclosure）

為什麼 Skill 寫很長也不會拖垮白板空間？因為現代 AI Harness 都採用**三層漸進載入**：

| 載入層級 | 檔案內容 | 何時放進白板（Context Window）？ | 你寫作時的注意事項 |
| :---: | :--- | :--- | :--- |
| **第 1 層** | `SKILL.md` 開頭的 **`name` 與 `description`** | **開新 Session 就載入**（每個 Skill 只佔幾十個字） | **`description` 一定要寫清楚「做什麼」和「什麼時候用」**，AI 才想得起來 |
| **第 2 層** | `SKILL.md` 的**正文**（操作步驟、格式、範例） | **AI 判斷這次任務需要它時**，才整份讀進來 | 正文保持流程清楚，寫清楚輸出格式與驗收標準 |
| **第 3 層** | 同資料夾下的 `references/`、`examples/`、`resources/` | **正文叫 AI 去讀時**才讀 | 長篇參考資料或大型範本放這裡，不要全塞在 `SKILL.md` |

> [!TIP]
> **用「看書」來記三層載入**：
> 第 1 層是書架上的**書背書名與簡介**（AI 隨時瞄得到）；第 2 層是把**手冊打開來看目錄與步驟**；第 3 層是照手冊指示去翻最後面的**附錄範本**。沒用到的書，永遠只佔書名那兩行的空間！

---

## 3. 看懂 `SKILL.md` 結構與 `description` 寫法

### 資料夾結構與跨工具通用路徑

只要把 Skill 放在專案的 **`.agents/skills/`** 底下，**`agy` 和 `OpenCode` 都能直接讀到**，團隊共用不必寫兩份：

```text
<專案根目錄>/
└── .agents/
    └── skills/
        └── quiz-maker/           # 資料夾名稱建議與 name 一致（小寫英文＋連字號）
            ├── SKILL.md          # 必要：開頭 YAML 設定 + 正文步驟
            ├── examples/         # 選用：參考範例
            └── references/       # 選用：長篇參考文件
```

| 層級 | `agy` 路徑 | `OpenCode` 路徑 |
| :--- | :--- | :--- |
| **專案（區域，跨工具共用）** | `.agents/skills/<名稱>/SKILL.md` | `.agents/skills/<名稱>/SKILL.md`（或 `.opencode/skills/`） |
| **全域（個人，所有專案共用）** | `~/.gemini/config/skills/<名稱>/SKILL.md` | `~/.config/opencode/skills/<名稱>/SKILL.md` |

### `SKILL.md` 開頭欄位（Frontmatter）

```markdown
---
name: quiz-maker
description: 根據指定的 Markdown 講義內容，產出 3 題繁體中文單選題與詳解，用來做課後複習。當使用者要出測驗、寫練習題或做課後評量時使用。
---
```

- **`name`**：小寫英文＋連字號，必須與資料夾名稱一致。
- **`description`**：**決定 AI 會不會自動想起這個 Skill 的關鍵！**

| `description` 寫法 | 評語 |
| :--- | :--- |
| ❌ `出測驗` | 太模糊，AI 不知道要出什麼題型、什麼時候該打開這本手冊 |
| ✅ `根據指定的 Markdown 講義內容，產出 3 題繁體中文單選題與詳解。當使用者要出測驗、寫練習題或做課後評量時使用。` | 同時寫出**功能**與**觸發時機**，用自然語言就能精準觸發 |

### 兩種觸發方式

1. **自然語言自動觸發（最常用）**：你像平常一樣說「幫我根據這章講義出個課後測驗」，AI 看過第 1 層簡介後就會自動打開 `quiz-maker` 照做。
2. **手動點名觸發**：`agy` 可以直接輸入 `/quiz-maker ...`；`OpenCode` 則可以用 `@quiz-maker` 或從 `/skills` 選取使用。

---

## 4. 完整動手實作：把太長的講義規則瘦身，拆出 `quiz-maker` Skill

這一節我們故意先放一份「把規則和出題格式全塞在一起」的 `AGENTS.md`，再請 AI 幫我們把長步驟拆進 Skill，最後開新 Session 實測兩者各自生效！

### 步驟 1：建立範例講義與混雜長流程的 `AGENTS.md`

用文字編輯器在 `~/terminal-ai-labs/handout/03` 內新增下面兩份檔案：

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

**`AGENTS.md`**（放在 `03/` 根目錄）：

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

### 步驟 2：請 AI 幫忙瘦身與拆分

在一般終端機執行 `cd ~/terminal-ai-labs/handout/03` 並啟動 `agy` 或 `opencode`，送出：

```text
這份 AGENTS.md 太長了。請依照「Rules 只放每個 Session 都適用、AI 猜不到的短規矩」的原則重新整理：
1. 精簡 AGENTS.md：保留必要的規則，刪掉空話與看資料夾就知道的內容。
2. 把「課後複習測驗怎麼出」搬成一個名叫 quiz-maker 的專案 Skill，放在 .agents/skills/quiz-maker/SKILL.md。
3. SKILL.md 的 description 要寫清楚用途與觸發時機。
完成後列出你刪了什麼、搬了什麼、為什麼。
```

### 步驟 3：用檔案總管或編輯器檢查產出的兩個檔案

打開 `AGENTS.md` 與 `.agents/skills/quiz-maker/SKILL.md`（若在檔案總管看不到 `.agents/`，Mac Finder 按 `Cmd + Shift + .`，Windows 檔案總管勾選「顯示隱藏的項目」）：

**驗收**：
- `AGENTS.md` 只剩繁體中文、講義資料夾與專有名詞附英文、`syllabus.md` 不要修改這類簡短規則，「高品質講義」與「這是 Markdown 資料夾」已經刪掉。
- `.agents/skills/quiz-maker/SKILL.md` 第一行是 `---`，有 `name: quiz-maker` 與清楚的 `description`，正文完整保留四條出題格式與 `<details>` 折疊範例。

### 步驟 4：重新載入並開新 Session，驗證 Rules 與 Skill 同時生效

在對話框先重新載入 Skill（`agy` 輸入 `/skills reload`；`OpenCode` 輸入 `/reload`），接著**開一個新的 Session**（輸入 `/clear` 或重啟工具），只用一句自然語言測試（**故意不用 `/quiz-maker` 點名**）：

```text
請讀 chapters/ch01-markdown.md，幫我出一份課後複習測驗，存成 chapters/quiz-ch01.md。
```

**驗收**：

| 檢查項目 | 代表哪一層生效？ |
| :--- | :--- |
| 回覆與測驗使用繁體中文，專有名詞附英文原文 | **`AGENTS.md`（Rules）** |
| 畫面顯示 AI 自動載入了 `quiz-maker` Skill | **Skill 第 1 層（`description`）被看懂** |
| `chapters/quiz-ch01.md` 有 3 題 A～D 單選題，答案收在 `<details>` 折疊區並寫出「出處：」 | **Skill 第 2 層（正文規範）被照做** |

> 若沒有自動載入 `quiz-maker`，不要直接改成手動輸入 `/quiz-maker` 了事——請回頭把 `SKILL.md` 的 `description` 補上更明確的觸發時機，重新載入後再開新 Session 測一次！

（需要停用或刪除自訂 Skill 時，可參考 [agy 05 第 6 節](../agy/05-skills.md#6-建立停用與刪除總整理區域-vs-全域) 或 [OpenCode 05 第 6 節](../opencode/05-skills.md#6-建立停用與刪除總整理區域-vs-全域)。）

---

## 5. 好 Skill 的四個原則與常見問題

1. **一個 Skill 只做一件事**：「出複習測驗」和「檢查講義錯字」分開做成兩個 Skill，觸發才準。
2. **主檔精簡、長資料放 `references/`**：步驟超過一個畫面時，把長篇對照表放進 `references/`。
3. **寫清楚輸出格式與完成標準**：例如「答案收在 `<details>`」「先不要直接公布答案」。
4. **不寫 AI 已經會的廢話**：只寫你專屬的格式、順序和避坑提醒。

| 常見問題 | 檢查方向 |
| :--- | :--- |
| 輸入 `/skills` 看不到剛建的 Skill | 確認路徑是 `.agents/skills/<名稱>/SKILL.md`（`.agents` 有 **s**、檔名全大寫 `SKILL.md`），並執行 `/skills reload`（或 `/reload`） |
| AI 永遠不會自動觸發這個 Skill | `description` 寫太短，補上「當使用者想……時使用」的觸發情境 |
| `AGENTS.md` 和 `SKILL.md` 規定打架 | 同一件事只寫在一個地方，把重複或過時的段落從另一邊刪掉 |

---

## ✅ 自我檢查

- [ ] 能說明為什麼長流程與固定輸出格式應該從 `AGENTS.md` 搬進 `SKILL.md`。
- [ ] 能說出 Skill 三層漸進載入的內容與各層進入 Context Window 的時機。
- [ ] 能寫出同時包含「做什麼」和「什麼時候用」的 `description`。
- [ ] 實際完成 `AGENTS.md` 瘦身與 `quiz-maker` Skill 拆分，並用自然語言成功觸發。

---

[← 02 Rules 規則](02-rules.md)　｜　[章節首頁](./)　｜　下一站：[04 MCP 外部工具 →](04-mcp.md)
