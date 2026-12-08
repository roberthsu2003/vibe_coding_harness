# 01　全貌：四種擴充方式怎麼分工

> ★ 入門　｜　[章節首頁](./)　｜　下一站：[02 Rules 與 Skill →](02-rules-skills.md)

**這一站你會學到**：分清楚「一場對話（Session）」、「一回合（Turn）」與 Context Window、了解 `AGENTS.md`／`GEMINI.md` 與 `rules/*.md` 的差別、看懂四種擴充方式各在什麼時機起作用，以及遇到寫講義的需求時該選哪一種。

---

## 開始前：建立本節練習資料夾

全程**不需寫程式**，只要在**一般終端機**建一個空的練習資料夾：

```bash
mkdir -p ~/terminal-ai-labs/handout/01
cd ~/terminal-ai-labs/handout/01
```

接著在這個資料夾啟動 `agy` 或 `opencode`。

---

## 1. 先分清楚：Session（一場對話）、回合（Turn）與 Context Window

在看後面的流程圖之前，先把「Session（對話）」、「回合（Turn）」和「Context Window（記憶白板）」分開來看——用**開會**來比喻最容易記：

![Session、回合與 Context Window 關係圖：一個 Session 包含多個回合（Turn），同一個 Session 共用一塊 Context Window 白板；用 /clear 或重新啟動開新 Session 時，會換成一塊全新的空白 Context Window](assets/session-context.svg)

| 英文術語 | 中文稱呼 | 開會比喻 | 什麼時候發生／學生看得到的對應操作 |
| :--- | :--- | :--- | :--- |
| **Session / Conversation** | **一場對話**（工作階段） | **一場完整的會議**（有會議名稱與紀錄） | • **開新 Session（配一塊全新的空白白板）**：直接啟動工具、輸入 `/clear`（或 `/new`）<br>• **繼續或管理既有 Session（沿用當時的白板）**：`/rename` 取名字、`/resume` 或 `-c` 找回舊對話 |
| **Turn** | **一回合** | **一次提問與回答**（你發言一次 → AI 做完並回覆） | 在同一個 Session 裡，你每按一次 `Enter` 送出一句話到 AI 回覆完（觸發 `Stop Hook`） |
| **Context Window** | **記憶白板面積**（上下文視窗） | **會議室白板的總面積**（寫太滿會擦不完） | 包含規則、所有回合紀錄與讀過的檔案；用 `/context` 看寫了幾 %，太滿就用 `/compact` 擦掉重抄重點 |

> [!IMPORTANT]
> **開新 Session 最重要的意義，就是「換一塊全新的、空白的 Context Window（白板）」！**
> 直接啟動工具或輸入 `/clear` 開新 Session 時，上一場聊過的對話紀錄和讀過的檔案**不會**帶進來——只會重新載入規則（`AGENTS.md`／`GEMINI.md`）、Skill 目錄與 MCP 工具清單，一切從頭開始。所以換一個完全不同的任務（例如從寫第 1 章講義換成寫第 3 章講義）時，用 `/clear` 開新 Session 能避免舊對話干擾 AI、也讓記憶白板回到最乾淨的狀態。

把這三個概念對照到接下來的圖裡：
- **建立新 Session 時（流程圖左側，只做一次）**：系統為這場新對話開一塊**全新的空白白板（Context Window）**，把 `AGENTS.md`／`GEMINI.md` 貼在最上方，並**跑一次 `SessionStart Hook`**。
- **在同一個 Session 內繼續聊天（流程圖右側虛線框，每回合重複）**：接下來你在同一場對話問第 2 句、第 3 句……都共用同一塊白板，只會重複跑虛線框裡的「思考 → 使用工具 → 結束回合」。例如一場 **5 回合**的 Session 裡，`SessionStart Hook` 只會跑 **1 次**，而 **`Stop Hook` 會在每回合結束時各觸發 1 次（共 5 次）**，不是等 `/exit` 關閉整個 Session 才觸發。
- **比較 `/clear`、`/compact` 和 `/resume`**：`/clear` 會**開新 Session 與全新的空白 Context Window**；`/compact` 留在**同一個 Session**，把白板濃縮成摘要清出空間；`/resume`（或 `-c`）則是**切回舊 Session**，把當時白板上的紀錄接回來繼續聊。

---

## 2. 四種擴充方式在什麼時候起作用？

AI 處理一個需求時，會一直重複「思考 → 使用工具 → 看結果 → 再思考」。下圖把流程拆成左邊「**開新 Session 只做一次**」與右邊虛線框「**同一個 Session 內每一回合重複執行**」兩大階段：

![Session 與回合中的擴充機制作用時機：左側為開新 Session 時只做一次的 Rules 載入與 SessionStart Hook，右側虛線框為同一個 Session 內每一回合重複的思考、Skill、使用工具（PreToolUse、權限、MCP、PostToolUse）與 Stop Hook](assets/extension-points.svg)

| 擴充方式 | 何時進入 AI 的視野 | 佔用 context | 會不會被忘記 |
| :--- | :--- | :--- | :--- |
| **Rules**<br>（`AGENTS.md`／`GEMINI.md`／`rules/*.md`） | `AGENTS.md`、`GEMINI.md` 在開新 Session 就整份載入；`rules/*.md` 可設條件才載入 | 整份載入的規則會**一直佔著**；條件式規則用到才佔空間 | 可能。對話太長或規則太多時，AI 會漏看 |
| **Skill** | 平時只載入名稱和 `description`，判斷需要時才讀完整內容 | 很少，用到才增加 | 可能。`description` 寫不清楚時，AI 不會想到要用 |
| **MCP** | 連線後載入每個工具的**名稱與參數說明書（Schema）**（不含工具程式碼）；部分較新工具如 `agy` 採延遲載入，平時只列名稱、用到才讀規格 | 傳統全載入時，大型伺服器（數十個工具）的規格說明會很佔空間；呼叫後**回傳的資料**也會佔空間 | 工具清單一直都在，但 AI 要自己決定呼叫 |
| **Hook** | 不進 context，由系統在固定事件自動執行 | 幾乎為零（除非把輸出回傳給 AI） | **不會**。時機到了一定執行 |

> [!IMPORTANT]
> **Rules 和 Skill 是「建議」，Hook 是「保證」。** 寫在 `AGENTS.md` 的「寫完講義要檢查有沒有未填完的待補充標記」，AI 大多會照做，但不保證每次都做；寫成 Hook 就由系統在固定時機自動掃描，不靠 AI 記性。

### `AGENTS.md`、`GEMINI.md` 和 `rules/*.md` 有什麼不同？何時用哪個？

很多人看到教材裡有時講 **Rules（規則）**、有時出現 `AGENTS.md`、`GEMINI.md`，又有時寫 `.agents/rules/*.md`，其實關係很單純：**Rules（規則）是「寫給 AI 看的規矩」這個總稱**，而這些檔名是存放規則的不同寫法：

| 寫法／檔案名稱 | 載入時機與特色 | 適用工具 | 什麼時候用？ |
| :--- | :--- | :--- | :--- |
| **`AGENTS.md`**<br>（專案根目錄、子資料夾或全域） | **無條件永遠載入**（寫法為純 Markdown，不設觸發條件），對所在資料夾及子資料夾生效 | **跨工具通用**<br>（agy、OpenCode 與多數 AI 工具都讀） | **大多數專案首選**。只要放一份簡短的 `AGENTS.md` 就夠了 |
| **`GEMINI.md`**<br>（專案根目錄或 `~/.gemini/`） | 效力與寫法**和 `AGENTS.md` 完全相同**，也是無條件載入 | **agy / Gemini 系列專用**<br>（OpenCode 不讀） | 習慣原本 Gemini CLI 命名，或只用 `agy` 時使用；若團隊跨工具合作建議改用 `AGENTS.md` |
| **`rules/*.md`**<br>（如 `.agents/rules/*.md` 或 `~/.gemini/config/rules/*.md`） | 可依主題拆成多個 `.md` 檔，並在開頭設定 **`trigger` 觸發條件**（例如 `glob` 指定只看 `chapters/**/*.md` 才載入） | **agy 支援條件觸發**；OpenCode 則改寫在 `AGENTS.md` 或 `opencode.json` | 規則很多、或有「只有寫特定資料夾的講義才要遵守」的規範，想省下白板空間（Context）時再拆成多檔 |
| **`Skill`**<br>（`.agents/skills/<名稱>/SKILL.md`） | 平時只載入名稱與 `description`，AI 判斷任務需要時才讀全文 | **agy 與 OpenCode 皆通用** | 步驟很多的操作流程或固定輸出格式（例如「出 3 題複習測驗」），**不該寫在規則裡**，應搬進 Skill |

> [!TIP]
> **新手記法**：先在專案根目錄寫好一份簡短的 **`AGENTS.md`**（通用又省事）；等規則多到需要依資料夾或檔案類型分開載入時，再把特定規則拆進 **`.agents/rules/*.md`**；如果是特定任務的操作步驟，則改放進 **Skill**。

---

## 3. 遇到需求，該用哪一種？

遇到需求時，依序對照下面五種情境：

| 需求情境 | 建議使用 | 例子 |
| :--- | :--- | :--- |
| 1. 這件事**一定**要發生，不能只靠 AI 記得 | **Hook** | 每次改完講義自動檢查有沒有漏填的「待補充」標記；禁止修改正式課綱檔案 |
| 2. AI 需要碰到它**目前碰不到**的系統或資料 | **MCP** | 查詢另一個參考教材資料夾、讀取 Notion 課程筆記、或從 Google 文件抓課綱 |
| 3. 每一個 Session 都適用、全專案必守的簡短規矩 | **`AGENTS.md`**（或 `GEMINI.md`） | 一律使用繁體中文；專有名詞第一次出現時附英文原文 |
| 4. 只在編輯特定資料夾或檔案時才要守的規矩 | **`rules/*.md`**（條件式規則） | 只在編輯 `chapters/**/*.md` 時要求開頭加上學習目標（agy 支援 `glob` 條件） |
| 5. 只有做某件特定工作時才需要，而且步驟固定 | **Skill** | 根據講義出三題複習選擇題；照固定版型撰寫單一章節講義 |

> [!TIP]
> 一件事可以同時用兩種。例如「講義裡不能留著未填完的待補充標記」：在 `AGENTS.md` 寫一行提醒 AI 寫完要補齊，再加一個 Hook 在每次執行檢查時自動掃描。第 04 站會練習這種搭配。

### 小練習：幫需求分類

下面八個寫講義的需求各適合哪一種？先自己想，再展開答案。

1. 回覆與講義一律使用繁體中文。
2. 每次 AI 執行完檢查指令後，自動掃描講義裡有沒有漏寫的「待補充」。
3. 讓 AI 能讀取另一個參考資料夾或 Notion 裡的課程筆記。
4. 撰寫新章節講義時，照「學習目標 → 重點說明 → 生活比喻 → 自我檢查」固定版型來寫。
5. 絕對不准修改正式課綱檔 `syllabus.md`。
6. 本課程的正式講義全部放在 `chapters/`，檔名統一用 `ch01-主題.md`。
7. 根據指定講義內容出 3 題選擇題，先不公布答案。
8. 每次開新 Session 時，自動印出目前已完成的講義清單。

<details>
<summary>參考答案</summary>

| 題 | 建議 | 理由 |
| :---: | :--- | :--- |
| 1 | `AGENTS.md`（Rules） | 每一個 Session 都適用，而且只有一句話 |
| 2 | Hook（`PostToolUse`） | 要在固定時機一定發生 |
| 3 | MCP | AI 本來連不到外部資料夾或 Notion |
| 4 | Skill | 只有寫新章節時需要，而且有固定版型與範例 |
| 5 | 權限（`deny`），可再加 Hook | 「禁止」要靠系統擋，不能只靠 AI 自律 |
| 6 | `AGENTS.md`（Rules） | 每次整理講義都用得到，而且很短 |
| 7 | Skill | 特定工作、步驟固定 |
| 8 | Hook（`SessionStart`） | 開場時一定要執行 |

第 5 題提醒你：**保護重要檔案不要只寫成規則**。規則是給 AI 看的文字，權限和 Hook 才是真正強制執行的關卡。

</details>

---

## 4. 其他也很重要的擴充點

四大項之外，下面幾項也常和它們一起出現。它們和四大項的差別如下：

| 名稱 | 和誰容易搞混 | 差別在哪 |
| :--- | :--- | :--- |
| **自訂斜線指令** | Skill | 斜線指令**只有你輸入 `/指令` 才會觸發**；Skill 可以由 AI 自己判斷要不要用。agy 的 Skill 本身也能用 `/名稱` 呼叫 |
| **Subagent（子代理）** | Skill | Skill 是給**同一個 AI** 看的手冊；Subagent 是**另開一個 AI**，用乾淨的 context 做子任務（例如一次校對十份講義），只把結論交回，主對話不會被塞滿 |
| **權限（Permissions）** | Hook | 權限是「允許／詢問／禁止」三選一的固定規則；Hook 可以跑任意腳本，做更細的判斷，例如「只擋修改 `syllabus.md` 課綱檔」 |
| **Plugin（外掛）** | 以上全部 | Plugin 是**包裝方式**，不是新功能。一個外掛可以同時帶來 Rules、Skill、Subagent、MCP 與 Hook，裝一次就全部設定好 |

---

## 5. 放在哪裡：全域或專案

四種擴充方式都分成兩層。判斷方法和[agy 第 04 站](../agy/04-config.md)一樣：**換一個資料夾或課程還用得到嗎？**

| | 全域（只有你自己） | 專案（commit 進 Git，組員共用） |
| :--- | :--- | :--- |
| **適合放** | 個人習慣：回覆語言、常用的出題 Skill | 講義規矩：命名慣例、固定章節流程、參考教材 MCP |
| **agy** | `~/.gemini/config/` 底下 | 專案根目錄的 `AGENTS.md` 與 `.agents/` |
| **OpenCode** | `~/.config/opencode/` 底下 | 專案根目錄的 `AGENTS.md`、`opencode.json` 與 `.opencode/` |

> [!WARNING]
> **無論全域層或專案層**，MCP 和 Hook 都會在你的電腦上**執行程式**。安裝全域工具前請確認來源可信；從網路 clone 下來的講義或筆記專案，啟動 AI 之前也要先打開 `.agents/`、`.opencode/` 或設定檔看過，確認沒有可疑指令。

---

## 6. 動手做：盤點你目前的擴充設定

在 AI 視窗送出：

```text
請盤點目前這個對話載入了哪些擴充設定，分成「規則檔、Skill、MCP 伺服器、Hook 或外掛」四類。
每一項寫出名稱、檔案位置，以及屬於全域還是專案。找不到的類別寫「無」。先不要修改任何檔案。
```

再用工具內建的指令自己對照一次：

| 要看的項目 | agy | OpenCode |
| :--- | :--- | :--- |
| Skill | `/skills` | `/skills` |
| MCP | `/mcp` | `/mcps` |
| Hook | `/hooks` | `/plugins`（OpenCode 的 Hook 寫在外掛裡） |
| 整體狀態 | `/context`（看 context 用了多少） | `/status`（看供應商與 MCP 連線） |

**驗收**：AI 的清單和內建指令看到的一致。這個練習資料夾剛建立還是空的，專案層通常只有「無」；如果出現全域的 Skill 或規則，代表你之前在其他章節建立過，這是正常的。AI 若列出內建指令查不到的項目，請它說明是從哪個檔案看到的。

---

## ✅ 自我檢查

- [ ] 能分清楚一場對話（Session）、一回合（Turn）與 Context Window 的差別，知道 `SessionStart Hook` 只在開新對話時執行一次。
- [ ] 能說明 `AGENTS.md`、`GEMINI.md` 和 `rules/*.md` 的不同與使用時機。
- [ ] 能說出四種擴充方式各在工作流程的哪個時機起作用。
- [ ] 知道為什麼 Rules 要寫短、Skill 的 `description` 要寫清楚。
- [ ] 能說明「建議」和「保證」的差別，以及保護重要檔案該交給誰。
- [ ] 能分辨斜線指令、Subagent、權限、Plugin 和四大項的差別。

---

[章節首頁](./)　｜　下一站：[02 Rules 與 Skill →](02-rules-skills.md)
