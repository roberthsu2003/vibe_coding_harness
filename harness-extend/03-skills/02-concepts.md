# 3-2　Skill 技能：按需載入的工作手冊

> 📍 第 03 章：Skill 技能（第 2 / 3 頁：觀念篇）

**這一頁你會學到**：回頭看懂 3-1 體驗到的現象——為什麼有了 `AGENTS.md` 還需要 Skill、Skill 用「三層漸進載入」省白板空間的原理、怎麼寫出讓 AI 主動想起來的 `description`，以及外部 Skill 與自訂 Skill 共用同一套存放與安全原則。

---

## 1. 為什麼有了 Rules，還要多學一個 Skill？

上一章學到：`AGENTS.md` 就像「員工守則」，開新 Session 時會**整份貼上白板（Context Window）**。
但寫講義時，我們常有很多「**只有做這件事才用得到、步驟又長**」的作業流程，例如：

- 寫完一章後，「根據講義出 3 題單選題，答案收在 `<details>` 折疊區並標出出處」
- 上課前，「逐章檢查有沒有學習目標與待補充標記，整理成課前檢查表」
- 開新章時，「套用固定的五段式講義版型」

如果把這些詳細步驟與範例全寫進 `AGENTS.md`，就算你今天只想問 AI 一個小問題，白板一開場就被這幾百行佔滿！
**Skill 就是書架上的「專門工作手冊」**——平時只記住書名和簡介，真的要做那件工作時，AI 才把整本手冊拿下來翻開照做。就像你在 3-1 實測 `frontend-design` 與 `theme-factory` 時，平常不做網頁設計或換膚，它們完全不會干擾你的對話。

---

## 2. 省空間的秘密：三層漸進載入

為什麼 Skill 正文寫得很長、甚至裡面還放了好多範本，也不會拖垮白板空間？因為現代 AI Harness 都採用**三層漸進載入（Progressive Disclosure）**：

![Skill 三層漸進載入示意圖](../assets/skill-progressive.svg)

| 載入層級 | 檔案內容 | 何時放進白板（Context Window）？ | 寫作時要注意什麼 |
| :---: | :--- | :--- | :--- |
| **第 1 層** | `SKILL.md` 開頭的 **`name` 與 `description`** | **開新 Session 就載入**（每個只佔幾十個字） | **`description` 要寫清楚「做什麼」和「什麼時候用」**，AI 才想得起來 |
| **第 2 層** | `SKILL.md` 的**正文**（操作步驟、格式、範例） | **AI 判斷這次任務需要時**，才整份讀進來 | 正文寫清楚操作步驟、輸出格式與完成標準 |
| **第 3 層** | 同資料夾下的 `references/`、`examples/`、`themes/` | **正文指示 AI 去讀時**才打開 | 長篇對照表、主題色票或大型範本放這裡，不塞進主檔 |

對照你在 [3-1 體驗外部 Skill](01-external-skills.md) 看到的兩個例子，就能立刻印證這三層：

- **`frontend-design`**：核心只有一份 `SKILL.md`，只用到**第 1 層＋第 2 層**。
- **`theme-factory`**：先靠第 1 層被選中、讀進第 2 層 `SKILL.md` 的指引後，因為你指定要 `Ocean Depths`，AI 才依正文指示去打開**第 3 層**的 `themes/ocean-depths.md`；同資料夾裡另外 9 套主題檔，完全沒浪費白板空間。

> [!TIP]
> **用「看書」記三層載入**：第 1 層是書架上的**書背書名與簡介**；第 2 層是把**手冊打開看正文步驟**；第 3 層是照指示去翻後面的**附錄範本**。沒用到的手冊，永遠只佔簡介那兩行的空間！

---

## 3. 看懂 `SKILL.md` 結構與 `description` 寫法

只要把 Skill 放進專案的 **`.agents/skills/`**，**`agy` 和 `OpenCode` 都能直接讀到**，團隊共用不必寫兩份：

```text
<專案根目錄>/
└── .agents/
    └── skills/
        └── quiz-maker/           # 資料夾名稱建議與 name 一致（小寫英文＋連字號）
            ├── SKILL.md          # 必要：開頭設定欄位 + 正文步驟
            ├── examples/         # 選用：參考範例
            └── references/       # 選用：長篇參考文件
```

| 擺放層級 | `agy` 路徑 | `OpenCode` 路徑 |
| :--- | :--- | :--- |
| **專案（跨工具共用）** | `.agents/skills/<名稱>/SKILL.md` | `.agents/skills/<名稱>/SKILL.md`（或 `.opencode/skills/`） |
| **全域（個人跨專案）** | `~/.gemini/config/skills/<名稱>/SKILL.md` | `~/.config/opencode/skills/<名稱>/SKILL.md` |

### `SKILL.md` 開頭欄位與好的 `description`

```markdown
---
name: quiz-maker
description: 根據指定的 Markdown 講義內容，產出 3 題繁體中文單選題與詳解，用來做課後複習。當使用者要出測驗、寫練習題或做課後評量時使用。
---
```

| `description` 寫法 | 評語 |
| :--- | :--- |
| ❌ `出測驗` | 太模糊，AI 不知道出什麼題型、什麼時候該打開這本手冊 |
| ✅ `根據指定的 Markdown 講義內容，產出 3 題繁體中文單選題與詳解。當使用者要出測驗、寫練習題或做課後評量時使用。` | 同時寫出**功能**與**觸發時機**，用自然語言就能精準觸發 |

Skill 有兩種觸發方式：平時只要說「幫我根據這章講義出課後測驗」，AI 看過第 1 層簡介就會**自動觸發**；想手動點名時，在 agy 可輸入 `/quiz-maker`，在 OpenCode 可用 `@quiz-maker`。

---

## 4. 好 Skill 的四個原則

1. **一個 Skill 只做一件事**：「出複習測驗」和「檢查講義錯字」分開做成兩個 Skill，觸發才準。
2. **主檔精簡、長資料放 `references/`、`examples/` 或 `themes/`**：步驟超過一個畫面時，把長篇範例、主題色票或格式規格拆進附錄資料夾。
3. **寫清楚輸出格式與完成標準**：例如「答案收在 `<details>` 折疊區」「先不要直接公布答案」。
4. **不寫 AI 已經會的廢話**：只寫你專屬的順序、格式要求和常見踩坑提醒。

---

## 5. 回顧外部 Skill 的存放位置與安全守則

在 3-1 你已經實際裝過、試用過也移除過外部 Skill。無論是從 Anthropic 官方倉庫 [`anthropics/skills`](https://github.com/anthropics/skills) 或開源目錄 [skills.sh](https://skills.sh/) 取得的外部 Skill，還是下一頁 3-3 你自己要寫的 Skill，**存放目錄、載入與觸發方式完全一樣**，都會放在 `.agents/skills/`（或個人全域目錄）裡。

回顧引入外部 Skill 的三種常見途徑與安全原則：

1. **終端機指令安裝**：使用 `npx -y skills add <GitHub倉庫>`（例如 `anthropics/skills`），可先用 `--list` 預覽清單，再用 `--skill` 指定安裝；不用時可用 `npx -y skills remove <名稱>` 移除。
2. **手動複製**：從 GitHub 下載該 Skill 資料夾（裡面含 `SKILL.md`），放進 `.agents/skills/<名稱>/`。
3. **用 Prompt 請 AI 幫忙加入**：直接貼上 GitHub 倉庫與 Skill 名稱，請 AI 先檢查內容再幫你安裝到 `.agents/skills/`。

> [!CAUTION]
> **外部 Skill 載入前一定要先看過內容**：Skill 裡可以寫操作指示，甚至夾帶腳本檔案。引入任何第三方 Skill 前，優先選擇官方或有信譽的 GitHub 倉庫，並先打開它的 `SKILL.md` 看過一遍，確認沒有可疑指令再執行重新載入。

---

[← 上一頁：3-1 體驗外部 Skill](01-external-skills.md)　｜　[📖 課程總目錄](../README.md)　｜　[下一頁：3-3 動手打造自己的 Skill →](03-hands-on.md)
