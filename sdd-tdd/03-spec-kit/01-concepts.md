# 3-1　GitHub Spec Kit：把 SDD 與 TDD 做成固定流程

> 📍 第 03 章：GitHub Spec Kit（第 1 / 2 頁：觀念篇）

**這一頁你會學到**：為什麼有了 SDD 和 TDD 還需要工具、Spec Kit 的六個斜線指令各自對應前兩章的哪一步，以及產出的檔案會放在哪裡。

---

## 1. 為什麼要用 Spec Kit？

前兩章的流程都要你自己記得「先問問題、再寫規格、再做計畫、先寫測試」。題目一多、一急，很容易就跳過某一步。

[GitHub Spec Kit](https://github.com/github/spec-kit) 把這些步驟做成固定的**斜線指令**，每一步都有範本：

| 好處 | 說明 |
| :--- | :--- |
| **不會漏步驟** | 規格、計畫、任務、實作、驗收各有一個指令，照順序走就好 |
| **規格有固定格式** | 範本會提醒 AI 寫出範圍、驗收條件、有疑問的地方，不靠你每次記得要求 |
| **檔案位置固定** | 每個功能的 `spec.md`、`plan.md`、`tasks.md` 都放在 `specs/` 底下同一個資料夾，之後回頭查很方便 |

> [!TIP]
> **Spec Kit 不是新方法**：你在前兩章學到的「為什麼」，到這裡一樣適用。Spec Kit 只是把「好習慣」變成「固定指令」，讓你不必每次從頭交代。

---

## 2. 六個步驟對照前兩章

斜線指令都輸入在 **AI 工具的對話框**。Antigravity CLI（agy）用連字號 `-`，OpenCode 用句點 `.`：

![操作位置：用一般終端機初始化專案並啟動 agent，再到對話框輸入斜線指令。Antigravity CLI 用 /speckit-specify，OpenCode 用 /speckit.specify](../assets/spec-kit-inputs.svg)

| 步驟 | Antigravity CLI | OpenCode | 對應前兩章的哪一步 | 為什麼需要這一步 |
| :--- | :--- | :--- | :--- | :--- |
| **1. 專案原則** | `/speckit-constitution` | `/speckit.constitution` | （新步驟） | 寫下整個專案都要遵守的規矩，例如「一律先寫測試」，之後每個功能都會自動套用 |
| **2. 寫規格** | `/speckit-specify` | `/speckit.specify` | 第 01 章：釐清需求、寫規格 | 把需求變成有驗收條件的 `spec.md` |
| **3. 寫計畫** | `/speckit-plan` | `/speckit.plan` | 第 01 章：做計畫 | 決定檔案放哪、用什麼測試，改計畫比改程式便宜 |
| **4. 拆任務** | `/speckit-tasks` | `/speckit.tasks` | 第 01 章：做計畫 | 把驗收案例排成一小步一小步的任務 |
| **5. 實作** | `/speckit-implement` | `/speckit.implement` | 第 02 章：Red → Green → Refactor | 依任務逐項完成，每項都先看到測試失敗 |
| **6. 對照驗收** | `/speckit-converge` | `/speckit.converge` | 第 01 章：逐條驗收 | 回頭比對規格、計畫與任務，找出缺項 |

另外還有三個**選用指令**，前兩章沒有對應的步驟，熟悉流程後可以加進來：

| 選用指令（agy／OpenCode） | 什麼時候用 | 做什麼 |
| :--- | :--- | :--- |
| `/speckit-clarify`／`/speckit.clarify` | 寫完規格、寫計畫之前 | 針對規格裡沒講清楚的地方反問你，再把答案寫回 `spec.md`，就像第 01 章「請 AI 先反問」 |
| `/speckit-checklist`／`/speckit.checklist` | 想檢查規格本身寫得好不好 | 產生一份品質檢查清單，官方形容是「替需求寫的單元測試」 |
| `/speckit-analyze`／`/speckit.analyze` | 拆完任務、實作之前 | 檢查規格、計畫、任務三份文件有沒有互相矛盾；只讀不改 |

> [!NOTE]
> **`converge` 可能要跑好幾次**：它會比對程式和三份文件，把還沒做完的部分**追加成新任務**寫進 `tasks.md`。這時再跑一次 implement，接著再跑 converge，直到它回報 **Converged**（已收斂）為止。

> [!IMPORTANT]
> **每一步都要停下來看產出**：每一步的產出都是下一步的輸入。規格錯了，計畫就會跟著錯，程式也會跟著錯。Spec Kit 讓流程變快，但「打開檔案檢查」這件事還是你的責任。

---

## 3. 專案原則（constitution）是什麼？

第 02 章你得每次提醒 AI「先寫測試」「不要改既有測試」。**專案原則**就是把這種「每個功能都適用」的規矩寫一次，之後所有功能的計畫和任務都會照著安排。

| 適合寫進專案原則 | 不適合寫進專案原則 |
| :--- | :--- |
| 使用 Python 標準函式庫與 `unittest` | 「等第分成 A 到 F」（這是單一功能的規格） |
| 每項新增行為都先寫測試，確認失敗後再實作 | 「這次只做函式，不做介面」（這是單一功能的範圍） |
| 文章一律用「你」稱呼讀者、不推薦產品 | 「內文 300 到 600 字」（這是單一篇文章的規格） |

> [!TIP]
> **和 Rules 的關係**：如果你讀過 [harness-extend 第 02 章](../../harness-extend/02-rules/01-concepts.md)，專案原則的精神跟 `AGENTS.md` 很像：只放「每次都適用、AI 猜不到」的短規矩。

---

## 4. 產出的檔案放在哪裡？

`specify init` 會在專案裡放好斜線指令、範本和腳本。之後每執行一次 `/speckit-specify`，就會在 `specs/` 底下建立一個新功能的資料夾：

```text
spec-kit-grade/                        ← 練習專案根目錄（從這裡啟動 AI）
├── .agents/skills/speckit-<指令>/      ← agy 的 Spec Kit 指令（OpenCode 在 .opencode/commands/）
├── .specify/
│   ├── memory/constitution.md         ← 步驟 1：專案原則
│   ├── templates/                     ← 規格、計畫等範本
│   ├── scripts/bash/                  ← --script sh 安裝的輔助腳本
│   └── feature.json                   ← 記錄目前正在做哪一個功能
├── specs/
│   └── 001-grade-conversion/          ← 一個功能一個資料夾：3 位數編號＋簡短英文名
│       ├── spec.md                    ← 步驟 2：規格
│       ├── checklists/requirements.md ← 步驟 2 附帶：規格品質檢查
│       ├── plan.md                    ← 步驟 3：計畫
│       ├── research.md 等             ← 步驟 3 附帶：研究筆記、資料模型、快速上手說明
│       └── tasks.md                   ← 步驟 4：任務
├── grade.py                           ← 步驟 5：程式
└── test_grade.py                      ← 步驟 5：測試
```

| 你可能會好奇 | 答案 |
| :--- | :--- |
| 資料夾名稱怎麼來的？ | 編號是 `specs/` 裡現有最大編號加 1（`001`、`002`……）；英文名由需求描述自動擷取幾個關鍵字，所以你看到的名稱可能不是 `grade-conversion` |
| 會自動開 Git 分支嗎？ | **預設不會**。Spec Kit 用 `.specify/feature.json` 記錄目前的功能；想要每個功能自動開分支，要另外安裝官方的 git 擴充 |
| `research.md` 這些要看嗎？ | 本課的題目很小，計畫附帶的檔案可能很短或沒有產生。只要重點檢查 `spec.md`、`plan.md`、`tasks.md` 三份 |

> [!NOTE]
> 記住兩件事就好：**一定要從專案根目錄啟動 AI**，斜線指令才找得到；**每個功能的文件都放在 `specs/` 底下同一個資料夾**。

---

[← 上一頁：2-2 動手跑 TDD](../02-tdd/02-hands-on.md)　｜　[📖 課程總目錄](../README.md)　｜　[下一頁：3-2 動手跑 Spec Kit →](02-hands-on.md)
