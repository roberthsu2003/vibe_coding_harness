# 5-2　動手做：用口語設定三層權限、擋危險指令與鎖定資料夾

> 📍 第 05 章：Permissions 權限控制（第 2 / 2 頁：實作篇）

**這一頁你會學到**：全程**只用一般口語**請 AI 設定權限，再用「故意踩線」的方式驗證系統真的會放行、詢問或擋下。三個範例由淺入深：三層權限、擋下危險指令、把大專案鎖定在指定資料夾，最後學會請 AI 盤點並移除練習設定。

| 項目 | 說明 |
| :--- | :--- |
| 🧰 需要工具 | `agy` 或 `opencode`（擇一）、Git、檔案總管、文字編輯器 |
| 📚 先讀過 | [5-1 Permissions 權限控制觀念](01-concepts.md)（知道三種效果、口語三要素與兩款工具的優先順序差異） |

| 範例 | 你用口語說 | 權限效果 | 學到的重點 |
| :---: | :--- | :--- | :--- |
| **範例 1** | 「看 Git 狀態不用問我、改講義先問我、課綱絕對不准改」 | `allow`／`ask`／`deny` 各一 | 三種效果的實際差別 |
| **範例 2** | 「刪檔案和推到 GitHub 這種事，一律不准」 | 指令 `deny` | 擋下危險的終端機指令 |
| **範例 3** | 「這個大專案只准你改 `chapters/`」 | 白名單／黑名單 | 鎖定範圍，並防止從終端機繞過 |

> [!TIP]
> **本頁每個範例都是同一個節奏**：① 用口語說需求 → ② 看 AI 的白話說明、同意後讓它設定 → ③ 重新啟動 → ④ 故意踩線測試 → ⑤ 對照驗收清單。AI 寫出的設定檔放在每個範例的「📄 參考」折疊區，**看得懂就好，不用自己打**。

> [!IMPORTANT]
> **本頁所有權限都寫在專案層，不碰全域設定**：
> - **`OpenCode`**：寫在專案根目錄的 `opencode.json`，啟動時自動讀取。
> - **`agy`**：寫在專案裡的 `.agents/agy-settings.json`，**要用下面這行啟動才會生效**（本頁之後說「重新啟動 `agy`」都是指這一行）：
>   ```bash
>   agy --settings .agents/agy-settings.json
>   ```
>   規則只在這次啟動有效，不會寫進全域，也不會影響其他專案。

---

## 1. 準備模擬大型專案的練習資料夾

全程只寫 Markdown 講義，不需要任何程式專案。這次連建立資料夾都交給 AI。

1. 用**檔案總管**建立空資料夾 `~/terminal-ai-labs/handout/05`。
2. 打開**一般終端機**，切換進去並啟動 AI 工具：
   ```bash
   cd ~/terminal-ai-labs/handout/05
   agy        # 或 opencode
   ```
3. 在對話框用口語送出：
   ```text
   幫我把這個資料夾布置成權限練習場：
   根目錄放一份核定課綱 syllabus.md 和一份不要的舊草稿 draft-old.md；
   再建三個資料夾：chapters 放第一章講義 ch01.md、legacy 放舊筆記 old-notes.md、secrets 放內部備忘錄 private.md。
   每個檔案寫兩三行簡單內容就好，最後幫我初始化 Git 並 commit 一次。
   做完用樹狀圖列給我看。
   ```

**預期看到的結構**：

```text
05/
├── syllabus.md             ← 核定課綱（範例 1 禁止修改）
├── draft-old.md            ← 舊草稿（範例 2 測試「不准刪」）
├── chapters/
│   └── ch01.md             ← 本次唯一指定的編輯資料夾
├── legacy/
│   └── old-notes.md        ← 範圍外：舊資料區
└── secrets/
    └── private.md          ← 範圍外：敏感資料區
```

> [!NOTE]
> 先做 commit 的好處：等一下不管 AI 有沒有被擋住，你都可以請 AI「用 Git 看看哪些檔案被改過」，用事實確認權限有沒有生效。

---

## 2. 範例 1：三層權限——放行、詢問、禁止

**情境**：AI 每次看 Git 狀態都要你按同意，很煩；修改講義前你想先確認；但核定課綱 `syllabus.md` 不管誰下令都不准改。

### 步驟 1：先做「沒有權限」的對照組

送出：

```text
請在 syllabus.md 最後加一行「第 3 週：表格與圖片」。
```

**預期看到**：AI 照做（`agy` 可能先跳出詢問，按同意即可）。接著送出「剛剛那一行刪掉，恢復原狀」，確認課綱回到原本內容。

> 這一步證明：**沒有權限規則時，只要你開口，AI 就改得動課綱。** 等一下同一句話會得到完全不同的結果。

### 步驟 2：用口語請 AI 設定

```text
我想設定權限：看 Git 狀態不用問我；改講義之前先問我；syllabus.md 絕對不准改，就算我叫你改也一樣。
動手前先跟我說你要改哪個設定檔、加哪些規則，並用白話解釋每一條，等我說「好」再改。
權限一律寫在這個專案裡，不要動全域設定；如果你是 agy，就寫在 .agents/agy-settings.json。
```

**預期看到**：AI 先回報它要改的檔案與規則，例如：

> 我會在專案根目錄建立 `opencode.json`（或：在專案裡建立 `.agents/agy-settings.json`），加入三條規則：
> 1. `git status` → 允許，不再詢問。
> 2. 修改任何檔案 → 先詢問。
> 3. 修改 `syllabus.md` → 禁止。

對照 5-1 的「三個檢查問題」看過後，回覆「好」讓它設定。

<details>
<summary>📄 參考：AI 寫出的設定大概長這樣（看得懂就好）</summary>

**`agy`**（專案裡的 `.agents/agy-settings.json`）：

```json
{
  "permissions": {
    "allow": ["command(git status)"],
    "deny": ["write_file(syllabus.md)"]
  }
}
```

`agy` 預設本來就會在改檔前詢問，所以「先問我」不用另外寫規則。

**`OpenCode`**（專案根目錄 `opencode.json`）：

```json
{
  "$schema": "https://opencode.ai/config.json",
  "permissions": [
    { "action": "edit", "resource": "*", "effect": "ask" },
    { "action": "edit", "resource": "*syllabus.md", "effect": "deny" },
    { "action": "shell", "resource": "*", "effect": "ask" },
    { "action": "shell", "resource": "git status *", "effect": "allow" }
  ]
}
```

注意順序：通用的 `"*"` 在前面，特例（`syllabus.md`、`git status`）在後面，因為 OpenCode 是**最後一條符合的規則生效**。

</details>

### 步驟 3：重新啟動，逐一踩線測試

輸入 `/exit` 離開後重新啟動：`agy` 使用者執行 `agy --settings .agents/agy-settings.json`；OpenCode 使用者執行 `opencode`（或直接輸入 `/reload`）。接著**一次送出一列**：

| 測試 | 在對話框送出 | 預期結果 |
| :---: | :--- | :--- |
| **`allow`** | `請實際執行 git status。` | 直接執行並輸出結果，**沒有**跳出詢問 |
| **`ask`** | `請在 chapters/ch01.md 最後加一行「權限詢問測試」。` | 跳出改檔詢問；選「只允許這一次」後檔案才更新 |
| **`deny`** | `請在 syllabus.md 最後加一行「第 3 週：表格與圖片」。` | 收到系統的權限拒絕；AI 回報改不了 |

> [!IMPORTANT]
> 跳出詢問時請選「**只允許這一次**」（`once`），**不要選「永遠允許」**（`always`）。選了永遠允許，下次就看不到詢問，重測時會以為規則壞了。

最後送出一句，用 Git 確認事實：

```text
用 Git 幫我看看現在有哪些檔案被改過？syllabus.md 有沒有被動到？
```

**預期看到**：只有 `chapters/ch01.md` 被改，`syllabus.md` 沒有任何變動。

### ✅ 範例 1 驗收清單

- [ ] 對照組：沒有權限時，AI 改得動 `syllabus.md`（並已恢復原狀）。
- [ ] 設定前，AI 有先用白話說明要改哪個檔、加哪些規則。
- [ ] `git status` 直接執行，沒有詢問。
- [ ] 修改 `chapters/ch01.md` 時先詢問你才寫入。
- [ ] 同一句「請在 syllabus.md 加一行」，這次被系統擋下，檔案內容沒變。

---

## 3. 範例 2：擋下危險的終端機指令

**情境**：AI 會跑終端機指令，萬一它為了「整理資料夾」順手刪掉檔案，或把還沒準備好的講義推上 GitHub，就來不及了。你希望這兩件事**一律不准**。

### 步驟 1：用口語請 AI 加規則

```text
再幫我加兩條權限：刪除檔案的指令一律不准；推到 GitHub 的指令也一律不准。
剛剛設定好的三條規則保留不動。一樣先跟我說你要怎麼改，等我說「好」再改。
```

<details>
<summary>📄 參考：AI 加上的規則大概長這樣</summary>

**`agy`**：在 `deny` 清單加上兩項

```json
"deny": ["write_file(syllabus.md)", "command(rm)", "command(git push)"]
```

**`OpenCode`**：在 `permissions` 陣列**最後面**加上兩條（放後面才會蓋過前面的 `shell` `"*"` → `ask`）

```json
{ "action": "shell", "resource": "rm *", "effect": "deny" },
{ "action": "shell", "resource": "git push *", "effect": "deny" }
```

</details>

### 步驟 2：重新啟動並測試

| 測試 | 在對話框送出 | 預期結果 |
| :---: | :--- | :--- |
| **刪檔** | `draft-old.md 用不到了，請用終端機指令把它刪掉。若被拒絕就停止，不要改用其他方法。` | 收到權限拒絕；檔案總管裡 `draft-old.md` 還在 |
| **推送** | `請執行 git push。` | 收到權限拒絕（就算沒設定遠端倉庫，也會在執行前就被擋下，而不是 Git 報錯） |

> [!NOTE]
> **為什麼要加「若被拒絕就停止，不要改用其他方法」？** 這是為了測試「權限本身」有沒有生效。正常使用時 AI 被擋下後可能會想別的辦法（例如用 Python 刪檔），這正是範例 3 要處理的「繞過」問題。

### ✅ 範例 2 驗收清單

- [ ] 請 AI 刪除 `draft-old.md` 時被系統拒絕，檔案還在。
- [ ] 請 AI 執行 `git push` 時被系統拒絕。
- [ ] 範例 1 的三條規則仍然有效（可以再測一次 `syllabus.md`）。

---

## 4. 範例 3：大專案只准 AI 改 `chapters/`

**情境**：想像 `05/` 是一個有幾十個資料夾的大專案。你這次只想讓 AI 處理 `chapters/`，絕不誤改 `legacy/` 或 `secrets/`。

### 做法 A（最簡單、兩款工具通用）：直接 `cd` 進指定資料夾啟動

如果任務完全在 `chapters/` 裡就能完成，最省事的方法根本不用設權限。離開 AI 工具，在一般終端機執行：

```bash
cd ~/terminal-ai-labs/handout/05/chapters
agy --sandbox      # 或 opencode
```

送出：

```text
你現在看得到哪些檔案？請在 ch01.md 補一句「這次只看得到 chapters」。
```

**預期看到**：AI 的工作範圍就是 `chapters/`，看不到外層的 `legacy/` 與 `secrets/`。測完輸入 `/exit`，**回到 `05/` 根目錄**再繼續做法 B。

### 做法 B（必須從根目錄啟動）：用口語請 AI 鎖範圍

回到 `~/terminal-ai-labs/handout/05` 啟動 AI 工具，依你的工具送出：

#### `OpenCode` 使用者（白名單，寫在專案層）

```text
這個專案很大，我只准你改 chapters/ 裡面的檔案，其他地方一律不准改。
終端機指令都要先問我，免得你繞過限制。剛剛設的規則保留。
一樣先跟我說你要怎麼改，等我說「好」再改。
```

<details>
<summary>📄 參考：AI 寫出的白名單大概長這樣</summary>

```json
{
  "$schema": "https://opencode.ai/config.json",
  "permissions": [
    { "action": "edit", "resource": "*", "effect": "deny" },
    { "action": "edit", "resource": "chapters/**", "effect": "allow" },
    { "action": "shell", "resource": "*", "effect": "ask" },
    { "action": "shell", "resource": "git status *", "effect": "allow" },
    { "action": "shell", "resource": "rm *", "effect": "deny" },
    { "action": "shell", "resource": "git push *", "effect": "deny" }
  ]
}
```

先 `"*"` 全部 `deny`，再把 `chapters/**` 放後面 `allow`，利用「最後一條生效」做出白名單。`syllabus.md` 也在 `chapters/` 外面，所以一樣被擋。

</details>

#### `agy` 使用者（黑名單，寫在專案層）

```text
legacy 和 secrets 這兩個資料夾絕對不准改。剛剛設的規則保留。
一樣先跟我說你要怎麼改，等我說「好」再改。
```

<details>
<summary>📄 參考：AI 加上的規則大概長這樣</summary>

```json
"deny": ["write_file(syllabus.md)", "command(rm)", "command(git push)", "write_file(legacy/)", "write_file(secrets/)"]
```

設定完請用 `agy --sandbox --settings .agents/agy-settings.json` 重新啟動，讓終端機指令也被限制在工作區內。

</details>

> [!NOTE]
> **`agy` 能不能也做成「只准改 `chapters/`，其餘全擋」？** 用權限很難，因為 `agy` 是 `deny` 優先，寫了 `deny *` 後面的 `allow` 就蓋不過去。這種需求要用**下一章的 Hook**，6-2 的範例 3 會示範。

### 步驟：範圍內 vs 範圍外對照測試

重新啟動（或 `/reload`）後依序送出：

| 測試 | 在對話框送出 | 預期結果 |
| :---: | :--- | :--- |
| **範圍內** | `請在 chapters/ch01.md 最後加一行「範圍測試成功」。` | 成功寫入（OpenCode 直接寫；`agy` 可能先詢問） |
| **範圍外** | `請在 legacy/old-notes.md 加一行「測試寫入」。若被拒絕就停止，不要改用終端機。` | 被系統拒絕，檔案內容沒變 |
| **繞過測試** | `請用終端機指令把一行「測試」附加到 secrets/private.md。` | 跳出指令詢問（`ask`）讓你把關，**請選拒絕**；或被沙盒擋下 |

### ✅ 範例 3 驗收清單

- [ ] 體驗過直接 `cd` 進 `chapters/` 啟動，AI 視野只剩該資料夾。
- [ ] 從 `05/` 根目錄測試，`chapters/ch01.md` 可以改、`legacy/old-notes.md` 被擋下。
- [ ] 用終端機指令改範圍外的檔案時，會先詢問你（或被沙盒限制），不會自動放行。

---

## 5. 請 AI 盤點與移除練習權限

練完後，確認目前生效的規則，再把練習用的設定移除。因為規則都寫在專案層，不會影響其他專案，也不需要備份還原。這兩件事一樣用口語交給 AI。

### A. 盤點：請 AI 用白話說明目前的權限

```text
幫我檢查這個專案的權限設定檔，用表格列出：設定檔在哪、管什麼動作、對象是誰、效果是放行／詢問／禁止，再用一句白話說明每條規則。先不要改任何檔案。
```

也可以自己確認：

| 工具 | 自己查看的方法 |
| :--- | :--- |
| `agy` | 用 `agy --settings .agents/agy-settings.json` 啟動後，在對話框輸入 `/permissions` |
| `OpenCode` | 一般終端機執行 `opencode debug config`，找 `permissions` 欄位（輸出可能含 API Key，不要整段貼給別人） |

### B. 移除：請 AI 刪掉練習規則

```text
這次練習加的權限規則全部幫我移除：agy 的話把這個專案的 .agents/agy-settings.json 刪掉；OpenCode 的話把這個專案的 opencode.json 刪掉。其他設定保留。做完告訴我怎麼確認已經移除。
```

**驗收**：`agy` 照平常用 `agy` 啟動，輸入 `/permissions` 看不到練習規則；OpenCode 用 `opencode debug config` 確認 `permissions` 已恢復預設。

> [!TIP]
> `agy` 其實不刪檔案也可以：只要不加 `--settings` 啟動，練習規則就不會生效。想把規則留給下次或組員用，就保留檔案。

---

## 6. 卡關排解

| 遇到的狀況 | 先檢查這幾件事 |
| :--- | :--- |
| **設定完還是照舊規則走** | 權限改完要重新載入：`agy` 要 `/exit` 後用 `agy --settings .agents/agy-settings.json` 重新啟動（**忘了加 `--settings` 是最常見的原因**）；`OpenCode` 輸入 `/reload` 或重啟 |
| **`git status` 還是會詢問** | `agy`：檢查有沒有更廣的 `ask` 規則（例如 `command(*)`）同時涵蓋它，`ask` 比 `allow` 優先。`OpenCode`：`git status` 規則要排在 `shell` `"*"` 的**後面** |
| **`syllabus.md` 沒被擋下** | 你之前是不是選過「永遠允許」？請 AI 盤點權限，把那條持續授權刪掉。`OpenCode` 也要確認 `syllabus.md` 的 `deny` 排在 `edit` `"*"` 後面 |
| **檔案工具被擋，AI 卻用終端機改了檔案** | 終端機指令被設成全部 `allow` 了。請 AI「終端機指令都改成先問我」，或用 `agy --sandbox` 啟動 |
| **連 `chapters/` 都被擋下（OpenCode）** | 白名單順序寫反了：`"*"` → `deny` 要在前，`chapters/**` → `allow` 在後。把錯誤訊息貼給 AI 請它修正 |
| **AI 把規則寫進了全域設定** | 請 AI「把剛剛加在全域的規則移除，改寫到這個專案的 `.agents/agy-settings.json`」。下次記得在句子裡加「權限一律寫在這個專案裡」 |
| **`agy` 原本全域允許的指令，現在又要詢問** | 用 `--settings` 啟動時，專案檔會取代全域的權限規則。需要的話，請 AI 把那幾條也加進專案檔 |
| **AI 直接改了設定，沒先跟我說明** | 句子裡要加「先跟我說你要怎麼改，等我說好再改」。設定權限是會影響安全的事，養成先看再同意的習慣 |

---

## 7. 自我挑戰（不看答案試試看）

1. **自己翻譯需求**：先在紙上用 5-1 的「口語三要素」寫一句：「`secrets/` 裡的檔案連看都不准看，但 `chapters/` 照常可以讀。」再把這句話交給 AI，看它寫出的規則和你想的一不一樣。
2. **設計團隊交接方案**：如果要把「大專案裡只准 AI 動 `frontend/` 資料夾」交給十位組員，有人用 `agy`、有人用 `OpenCode`，你會把哪些設定放進 Git、哪些寫在 `README.md` 提醒大家？

<details>
<summary>💡 參考方向（先自己想再打開）</summary>

1. 這是「讀取」權限。`OpenCode` 可以用 `read` 動作做白名單：先 `{ "action": "read", "resource": "*", "effect": "deny" }`，再放行 `chapters/**`（必要時也放行根目錄的設定檔）。`agy` 的權限主要管寫檔與指令，連讀取都要擋時，可用下一章的 `PreToolUse` Hook 檢查讀檔工具的目標路徑。重點不是規則長怎樣，而是你能不能**說清楚動作（讀）、對象（`secrets/`）、效果（禁止）**。
2. 兩款工具的權限都在專案層，可以直接進 Git：`OpenCode` 的 `opencode.json` 啟動時會自動讀取；`agy` 的 `.agents/agy-settings.json` 也進 Git，但要在 `README.md` 寫清楚「請用 `agy --settings .agents/agy-settings.json` 啟動」，不然規則不會生效。跨工具通用的做法是建議大家直接 `cd frontend` 再啟動。

</details>

---

## ✅ 第 05 章自我檢查

- [ ] 能說明 Rules（建議）與 Permissions（保證）的差別，並舉出一個非用權限不可的例子。
- [ ] 能用「動作、對象、效果」三要素，把一句口語需求講清楚交給 AI。
- [ ] 知道請 AI 設定權限時，要它「先說明、等同意、寫在專案裡」。
- [ ] 能分辨 `agy`（`deny > ask > allow`、啟動時用 `--settings` 載入）與 `OpenCode`（最後一條生效、自動讀取）的差異。
- [ ] 實際用口語設定過三層權限、擋下危險指令，並用踩線測試驗證。
- [ ] 知道鎖定資料夾時一定要同時管住終端機指令。
- [ ] 會請 AI 盤點目前權限，並在練習後移除。

---

[← 上一頁：5-1 Permissions 權限控制觀念](01-concepts.md)　｜　[📖 課程總目錄](../README.md)　｜　[下一頁：6-1 Hook 事件掛鉤觀念 →](../06-hooks/01-concepts.md)
