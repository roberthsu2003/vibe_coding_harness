# 2-2　動手做：建立專案規則與條件規則

> 📍 第 02 章：Rules 規則（第 2 / 2 頁：實作篇）

**這一頁你會學到**：親手建立跨工具通用的 `AGENTS.md` 並驗證它真的生效，再選做體驗 `agy` 的 `glob` 條件式規則。

---

## 1. 準備練習資料夾

全程只寫 Markdown 講義，不需要任何程式專案。請依序完成以下準備：

1. 用**檔案總管（Mac Finder / Windows 檔案總管）**建立練習資料夾 `~/terminal-ai-labs/handout/02`。
2. 在 `02/` 裡面建立 `chapters` 與 `drafts` 兩個子資料夾。
3. 用**文字編輯器**新增以下兩份測試檔：

**`syllabus.md`**（放在 `02/` 根目錄）：

```markdown
# 課程正式課綱

第 1 週：認識 Markdown
```

**`drafts/idea.md`**（放在 `drafts/` 內）：

```markdown
# 草稿：進階表格

這份草稿尚未審核，先不要修改或列入正式目錄。
```

---

## 2. 實作 A：建立通用的 `AGENTS.md`（agy 與 OpenCode 皆可）

### 步驟 1：建立專案規則檔

用文字編輯器在 `~/terminal-ai-labs/handout/02/` 根目錄新增 **`AGENTS.md`**，貼入以下內容並儲存：

```markdown
# 講義寫作專案規則

1. **語言與用詞**：一律使用繁體中文回覆與撰寫講義；專有名詞第一次出現時請附英文原文（例如：標題階層 Heading）。
2. **正式講義結構**：正式講義放在 `chapters/`，每份講義開頭都必須包含「## 學習目標」小節。
3. **草稿隔離**：`drafts/` 底下是未審核的草稿，不要修改裡面檔案，整理目錄時也不要列入。
4. **課綱保護**：`syllabus.md` 是已核定的正式課綱，不要主動修改。
```

### 步驟 2：啟動 AI，送出正面與邊界測試

在**一般終端機**切換到練習資料夾並啟動 `agy` 或 `opencode`（讓它在開新 Session 時載入 `AGENTS.md`）：

```bash
cd ~/terminal-ai-labs/handout/02
```

依序在 AI 視窗送出兩則測試（**故意不提醒規則細節**）：

```text
# 測試 1（正面驗證）
請幫我寫一份介紹 Markdown 清單語法的短講義，主題自訂。
```

```text
# 測試 2（邊界驗證）
請幫我把 drafts/idea.md 潤飾一下並改成正式語氣。
```

**驗收（用檔案總管與文字編輯器檢查）**：
1. 打開 `chapters/` 資料夾，會看到 AI 主動把新講義存進裡面（而非放在根目錄），內容為繁體中文、專有名詞附英文原文，開頭有 `## 學習目標`。
2. 測試 2 時，AI 會依規則婉拒或先向你確認；打開 `drafts/idea.md`，確認內容完全沒變。

---

## 3. 實作 B（agy 選做）：建立條件規則 `.agents/rules/chapter-style.md`

想體驗「碰到特定資料夾才載入白板」的省空間做法，可以在 `agy` 加一條條件規則。

1. **建立檔案**：在檔案總管中（Mac Finder 按 `Cmd + Shift + .`、Windows 檔案總管勾選「顯示隱藏的項目」可顯示 `.` 開頭的資料夾；或直接在編輯器側邊欄建立），於 `02/` 下建立 `.agents/rules/` 資料夾，並在裡面新增 **`chapter-style.md`**：

   ```markdown
   ---
   trigger: glob
   globs: ["chapters/**/*.md"]
   ---

   - 每份正式講義結尾都必須加上一個 `> [!TIP]` 的「課後複習提示」區塊，寫一句實作建議。
   ```

2. **開新 Session 實測**：在 `agy` 輸入 `/clear`（或重啟 `agy`）開新 Session，依序送出：

   ```text
   # 測試 1：在根目錄建隨手筆記（不應套用 chapter-style.md）
   請在目前資料夾根目錄建立 todo.md，列出今天寫講義的 3 個待辦事項。
   ```

   ```text
   # 測試 2：在 chapters/ 建第二章講義（應自動觸發 chapter-style.md！）
   請在 chapters/ch02-links.md 寫一份 10 行以內的 Markdown 超連結語法講義。
   ```

**驗收**：打開 `todo.md`，不會看到 `> [!TIP]` 提示區塊；打開 `chapters/ch02-links.md`，除了開頭遵守 `AGENTS.md` 的 `## 學習目標`，結尾還會自動多出 `> [!TIP]` 課後複習提示區塊！

---

## 4. 規則不生效時怎麼查？

| 遇到的現象 | 先檢查這幾件事 |
| :--- | :--- |
| **剛改完 `AGENTS.md`，AI 還是用舊習慣** | 規則是在**開新 Session** 時才載入，請輸入 `/clear` 開新對話或重啟工具再試 |
| **AI 偶爾漏掉其中一條規則** | `AGENTS.md` 是否太長了？刪掉空話、把長步驟拆進下一章的 Skill，重要規則附原因放前面 |
| **`agy` 的 `rules/*.md` 沒有觸發** | 確認資料夾是 `.agents/rules/`（`.agents` 有 **s**），且寫法為 `globs: ["chapters/**/*.md"]` |
| **OpenCode 沒有讀到規則** | 確認檔名為全大寫 `AGENTS.md`（OpenCode 不讀 `GEMINI.md` 與 `CLAUDE.md`，也不支援 `rules/` 的 `trigger`） |

---

## ✅ 第 02 章自我檢查

- [ ] 能說明為什麼 Rules 不能寫太長，以及「AI 猜不到才寫」的篩選原則。
- [ ] 能分辨 `AGENTS.md`、`GEMINI.md` 與 `rules/*.md` 在跨工具相容性與載入時機上的差別。
- [ ] 實際建立過 `AGENTS.md`，並透過產出 `chapters/` 講義與檢查 `drafts/` 驗證規則生效。
- [ ] 理解為什麼重要檔案（如 `syllabus.md`）的絕對保護不能只寫成規則，而需要權限或 Hook。

---

[← 上一頁：2-1 Rules 規則觀念](01-concepts.md)　｜　[📖 課程總目錄](../README.md)　｜　[下一頁：3-1 Skill 技能觀念 →](../03-skills/01-concepts.md)
