# 3-2　動手做：把過長規則拆成 quiz-maker Skill

> 📍 第 03 章：Skill 技能（第 2 / 2 頁：實作篇）

**這一頁你會學到**：親手把一份塞滿出題步驟的過長 `AGENTS.md` 瘦身，把出題流程拆成獨立的 `quiz-maker` Skill，並用自然語言實測兩者各自生效。

---

## 1. 準備練習資料夾與範例檔案

全程以寫 Markdown 講義示範，不需要程式專案。先用**檔案總管**建立練習資料夾 `~/terminal-ai-labs/handout/03` 與子資料夾 `chapters`，再用**文字編輯器**新增下面兩份檔案：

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

**`AGENTS.md`**（故意把廢話與長流程全塞在一起，放在 `03/` 根目錄）：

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

## 2. 步驟 1：請 AI 幫忙瘦身與拆分

在**一般終端機**切換進資料夾並啟動 `agy` 或 `opencode`，送出以下提示詞：

```bash
cd ~/terminal-ai-labs/handout/03
```

```text
這份 AGENTS.md 太長了。請依照「Rules 只放每個 Session 都適用、AI 猜不到的短規矩」的原則重新整理：
1. 精簡 AGENTS.md：保留必要的規則，刪掉空話與看資料夾就知道的內容。
2. 把「課後複習測驗怎麼出」搬成一個名叫 quiz-maker 的專案 Skill，放在 .agents/skills/quiz-maker/SKILL.md。
3. SKILL.md 的 description 要寫清楚用途與觸發時機。
完成後列出你刪了什麼、搬了什麼、為什麼。
```

---

## 3. 步驟 2：檢查產出的兩個檔案

用檔案總管或文字編輯器打開 `AGENTS.md` 與 `.agents/skills/quiz-maker/SKILL.md`（若看不到 `.agents/`，Mac Finder 按 `Cmd + Shift + .`，Windows 檔案總管勾選「顯示隱藏的項目」）：

- **`AGENTS.md` 驗收**：只剩繁體中文、講義資料夾與專有名詞附英文、`syllabus.md` 不要修改這類簡短規矩；「高品質講義」「這是 Markdown 資料夾」等空話已被刪掉。
- **`SKILL.md` 驗收**：第一行是 `---`，有 `name: quiz-maker` 與清楚寫出觸發時機的 `description`，正文完整保留四條出題格式與 `<details>` 折疊範例。

---

## 4. 步驟 3：重新載入並開新 Session 實測

先重新載入 Skill（agy 輸入 `/skills reload`；OpenCode 輸入 `/reload`），接著輸入 `/clear` 開新 Session，用一句**自然的中文**測試（故意不手動輸入 `/quiz-maker`）：

```text
請讀 chapters/ch01-markdown.md，幫我出一份課後複習測驗，存成 chapters/quiz-ch01.md。
```

| 檢查項目 | 代表哪一層生效？ |
| :--- | :--- |
| 回覆與測驗使用繁體中文，專有名詞附英文原文 | **`AGENTS.md`（Rules）** |
| 畫面顯示 AI 自動載入了 `quiz-maker` Skill | **Skill 第 1 層（`description`）被看懂** |
| `chapters/quiz-ch01.md` 有 3 題單選題，答案收在 `<details>` 並標出「出處：」 | **Skill 第 2 層（正文規範）被照做** |

> [!TIP]
> 若 AI 沒有自動載入 `quiz-maker`，不要直接改成手動輸入 `/quiz-maker` 了事——請回頭把 `SKILL.md` 的 `description` 補上更明確的觸發時機，重新載入後再開新 Session 測一次！

---

## 5. 常見問題與清理方式

| 常見問題 | 檢查方向 |
| :--- | :--- |
| 輸入 `/skills` 看不到剛建的 Skill | 確認路徑是 `.agents/skills/<名稱>/SKILL.md`（`.agents` 有 **s**、檔名全大寫 `SKILL.md`），並執行 `/skills reload`（或 `/reload`） |
| AI 永遠不會自動觸發這個 Skill | `description` 寫太短，補上「當使用者想……時使用」的觸發情境 |
| `AGENTS.md` 和 `SKILL.md` 規定打架 | 同一件事只寫在一個地方，把重複段落從另一邊刪掉 |

想暫時保留資料夾但移除自訂 Skill 時，只要用檔案總管把 `.agents/skills/quiz-maker` 整個資料夾刪除並重載清單即可。

---

## ✅ 第 03 章自我檢查

- [ ] 能說明為什麼長流程與固定輸出格式應該從 `AGENTS.md` 搬進 `SKILL.md`。
- [ ] 能說出 Skill 三層漸進載入的內容與各層進入白板的時機。
- [ ] 能寫出同時包含「做什麼」和「什麼時候用」的 `description`。
- [ ] 實際完成 `AGENTS.md` 瘦身與 `quiz-maker` 拆分，並用自然語言成功觸發。

---

[← 上一頁：3-1 Skill 技能觀念](01-concepts.md)　｜　[📖 課程總目錄](../README.md)　｜　[下一頁：4-1 MCP 外部工具觀念 →](../04-mcp/01-concepts.md)
