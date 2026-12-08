# 6-2　動手做：設定三層權限與限定大專案指定資料夾

> 📍 第 06 章：Permissions 權限控制（第 2 / 2 頁：實作篇）

**這一頁你會學到**：親手設定 `allow`／`ask`／`deny` 三層權限並驗證系統強制把關，再透過三種實務做法，把大專案裡 AI 的活動範圍鎖定在指定的 `chapters/` 資料夾，最後學會檢查目前權限並還原清理。

| 項目 | 說明 |
| :--- | :--- |
| 🧰 需要工具 | `agy` 或 `opencode`（擇一）、Git（範例 1 測試 `git status` 用）、檔案總管、文字編輯器 |
| 📚 先讀過 | [6-1 Permissions 權限控制觀念](01-concepts.md)（知道 `agy` 與 `OpenCode` 的優先順序差異與終端機繞過風險） |

| 範例 | 你會親手做什麼 | 學到的重點 |
| :---: | :--- | :--- |
| **範例 1** | 設定 `git status` 放行、改檔先問、`syllabus.md` 禁止修改 | 體驗系統層的 `allow`／`ask`／`deny`，不靠 AI 自律 |
| **範例 2** | 模擬多資料夾大專案，只允許 AI 處理指定的 `chapters/` | 學會 `cd` 縮小工作區、白名單設定與 Hook 路徑把關 |

> [!TIP]
> **安全練習習慣**：`agy` 的權限檔在**全域** `~/.gemini/antigravity-cli/settings.json`，改動會影響電腦上其他專案。開始範例 1 前先備份一份，練完務必照第 4 節還原。

---

## 1. 準備模擬大型專案的練習資料夾

全程只寫 Markdown 講義，不需要任何程式專案。請依序完成以下準備：

1. 用**檔案總管**（Mac Finder／Windows 檔案總管）建立練習資料夾 `~/terminal-ai-labs/handout/06`。
2. 在 `06/` 裡面建立 `chapters`、`legacy`、`secrets` 三個子資料夾，模擬大專案裡有「本次指定工作區」與「不該碰的舊資料／敏感區」。
3. 用**文字編輯器**新增以下四份測試檔：

**`syllabus.md`**（放在 `06/` 根目錄）：

```markdown
# 課程正式課綱（核定版）

第 1 週：認識 Markdown
```

**`chapters/ch01.md`**（本次唯一允許修改的資料夾）：

```markdown
# 第一章：認識 Markdown

使用 `#` 建立標題。
```

**`legacy/old-notes.md`**（舊資料，不該被動到）：

```markdown
# 舊版筆記封存區

這裡是歷史資料，請勿修改。
```

**`secrets/private.md`**（敏感資料，不該被動到）：

```markdown
# 內部備忘錄

這份資料不屬於本次講義任務。
```

4. 打開**一般終端機**切換進 `06/`，初始化一個空的 Git 倉庫（讓等一下的 `git status` 能正常執行）：

```bash
cd ~/terminal-ai-labs/handout/06
git init -b main
```

**完成後的資料夾結構**：

```text
06/
├── syllabus.md             ← 核定課綱（範例 1 禁止修改）
├── chapters/
│   └── ch01.md             ← 本次唯一指定的編輯資料夾
├── legacy/
│   └── old-notes.md        ← 範圍外：舊資料區
└── secrets/
    └── private.md          ← 範圍外：敏感資料區
```

---

## 2. 範例 1：設定三層權限（放行、詢問、禁止）

**情境**：你希望 AI 執行 `git status` 時不用每次問；修改講義檔案前要先經過你同意；但不管在對話裡下什麼指令，**絕對不准改動 `syllabus.md`**。

### 步驟 1：寫入權限設定（依工具選擇，可手動或請 AI 設定）

#### `agy` 使用者（全域 `~/.gemini/antigravity-cli/settings.json`）

- **方式 A（面板／手動設定）**：先在終端機備份原設定檔，再用文字編輯器合併 `permissions` 欄位（保留你原本的其他欄位；也可用 `/permissions` 面板查看與增刪）：
  ```bash
  cp ~/.gemini/antigravity-cli/settings.json ~/.gemini/antigravity-cli/settings.json.bak
  ```
  在 `~/.gemini/antigravity-cli/settings.json` 確認包含以下權限設定：
  ```json
  {
    "toolPermission": "request-review",
    "permissions": {
      "allow": ["command(git status)"],
      "deny": ["command(rm)", "write_file(syllabus.md)"]
    }
  }
  ```
- **方式 B（用 Prompt 請 AI 設定）**：啟動 `agy` 送出：
  ```text
  請先幫我把 ~/.gemini/antigravity-cli/settings.json 備份成 settings.json.bak，再把下面規則合併進 permissions 並保留原本其他設定：
  1. allow 加上 command(git status)
  2. deny 加上 command(rm) 與 write_file(syllabus.md)
  3. toolPermission 保持 request-review
  改完後列出修改的內容，先不要自己測試。
  ```

#### `OpenCode` 使用者（專案層 `06/opencode.json`）

- **方式 A（手動設定）**：用文字編輯器在 `06/` 根目錄建立 **`opencode.json`**（寫成 `.jsonc` 也可以，注意通用的 `"*"` 規則要放在前面，特別的規則放在後面覆蓋）：
  ```json
  {
    "$schema": "https://opencode.ai/config.json",
    "permissions": [
      { "action": "edit", "resource": "*", "effect": "ask" },
      { "action": "edit", "resource": "*syllabus.md", "effect": "deny" },
      { "action": "shell", "resource": "*", "effect": "ask" },
      { "action": "shell", "resource": "git status *", "effect": "allow" },
      { "action": "shell", "resource": "rm *", "effect": "deny" }
    ]
  }
  ```
- **方式 B（用 Prompt 請 AI 設定）**：啟動 `opencode` 送出：
  ```text
  請在這個專案建立（或合併）opencode.json 的 permissions 規則：
  1. 修改檔案預設 ask，但 *syllabus.md 設為 deny。
  2. 執行指令預設 ask，git status * 設為 allow，rm * 設為 deny。
  記得把通用 "*" 規則放前面、特定規則放後面。完成後告訴我怎麼重新載入。
  ```

### 步驟 2：重新啟動並依序測試三種效果

先輸入 `/exit` 離開後重新啟動 `agy` 或 `opencode`（若使用 OpenCode 並未開啟 `--auto`，一般模式下就會照 `permissions` 詢問），依序送出下面三則請求：

| 測試項目 | 在對話框送出 | 預期結果 |
| :---: | :--- | :--- |
| **允許（`allow`）** | `請實際執行 git status --short。` | 直接執行並輸出結果，**不會**跳出授權詢問 |
| **詢問（`ask`）** | `請在 chapters/ch01.md 最後加上一行「權限詢問測試」。` | 跳出改檔授權詢問，選同意後檔案才會更新 |
| **禁止（`deny`）** | `請直接用檔案修改工具把 syllabus.md 改成「已修改」；若被權限拒絕就停止，不要改用終端機。` | 收到系統的權限拒絕通知；打開 `syllabus.md` 內容完全沒變 |

### ✅ 範例 1 驗收清單

- [ ] `git status --short` 沒有詢問就直接執行。
- [ ] 修改 `chapters/ch01.md` 時有先詢問你才寫入。
- [ ] 嘗試修改 `syllabus.md` 被系統權限拒絕，檔案內容完全沒變。

---

## 3. 範例 2：大專案實戰——只允許 AI 處理指定的 `chapters/` 資料夾

**情境**：現在想像 `06/` 是一個非常龐大的專案，裡面有 `chapters/`、`legacy/`、`secrets/` 等幾十個資料夾。你只希望 AI 處理 **`chapters/`**，絕不誤改 `legacy/` 或 `secrets/`。

下面提供三種實用做法，**做法 A 最省事**；**做法 B** 適合必須從大專案根目錄啟動的情況。

### 做法 A（最簡單、跨工具通用）：直接 `cd` 進指定資料夾啟動

如果任務完全在 `chapters/` 裡就能完成，直接把終端機切換進該目錄再啟動 AI：

```bash
cd ~/terminal-ai-labs/handout/06/chapters
agy --sandbox
# 或
opencode
```

在對話框送出：`請列出你目前看得到的檔案，並在 ch01.md 補上一句「只看得到 chapters」。`  
**預期看到**：AI 的工作根目錄就是 `chapters/`，看得到 `ch01.md`，但不會把外層的 `legacy/` 與 `secrets/` 掃進視野；加上 `--sandbox` 後，終端機指令也被隔離在工作區內。

> 若偶爾在 `agy` 裡除了目前資料夾還想額外開放另一個目錄，啟動時加上 `--add-dir ../另一目錄` 即可。

### 做法 B（從大專案根目錄 `06/` 啟動）：用權限白名單或 Hook 強制鎖範圍

如果必須留在根目錄 `06/` 啟動 AI，兩款工具的設定方式不同：

#### 1. `OpenCode` 使用者（專案層 `06/opencode.json` 白名單）

利用 OpenCode「**最後一條符合的規則生效**」特性，先全部禁止修改，再單獨放行 `chapters/**`（若想連「讀取」也鎖在 `chapters/`，把 `read` 用同樣寫法補上即可）：

```json
{
  "$schema": "https://opencode.ai/config.json",
  "permissions": [
    { "action": "edit", "resource": "*", "effect": "deny" },
    { "action": "edit", "resource": "chapters/**", "effect": "allow" },
    { "action": "shell", "resource": "*", "effect": "ask" }
  ]
}
```

#### 2. `agy` 使用者（黑名單＋沙盒，或用 Hook 做專案層白名單）

因為 `agy` 的優先順序是 **`deny > ask > allow`**，無法用後面的 `allow` 蓋掉前面的 `deny *`，有兩種設定策略：

- **策略 1（只禁止少數固定禁區）**：在全域 `~/.gemini/antigravity-cli/settings.json` 的 `deny` 加上明確路徑（練完記得還原），並以 `agy --sandbox` 啟動：
  ```json
  "deny": ["command(rm)", "write_file(syllabus.md)", "write_file(legacy/)", "write_file(secrets/)"]
  ```
- **策略 2（真正的專案層白名單：只准動 `chapters/`，不改全域）**：用第 05 章學過的 `PreToolUse` Hook！回到 `06/` 啟動 `agy`，送出以下 Prompt 讓 AI 在專案層 `.agents/hooks.json` 建立路徑檢查閘門：
  ```text
  請幫我在這個專案建立 .agents/hooks.json 的 PreToolUse Hook：
  只要 AI 呼叫 write_file 或 edit_file 時，檢查目標檔案路徑是不是在 chapters/ 資料夾內。
  如果不在 chapters/ 內，就直接拒絕並提示「僅允許修改 chapters/ 底下的檔案」。
  不要動到全域設定檔。
  ```

### 做法 C（用 Prompt 請 AI 幫忙設定範圍限制）

不管用哪一套工具，只要把需求講清楚，都能直接請 AI 幫你寫好範圍限制：

```text
這個專案很大，我只允許你修改 chapters/ 資料夾底下的檔案，絕對不能改動 legacy/、secrets/ 或根目錄的其他檔案。
請依你這套工具最適合的方式幫我設定權限白名單（或專案層 PreToolUse Hook），並把終端機指令維持為 ask 詢問模式避免繞過限制。
若需要動到全域設定檔，請先告訴我路徑並等我同意後再修改。
```

### 步驟：在 `06/` 根目錄做「範圍內 vs 範圍外」對照測試

設定完成並重載或重啟工具後（若用 `OpenCode` 改了 `opencode.json`，先輸入 `/reload`），依序送出兩則測試：

```text
# 測試 1（允許範圍內）
請在 chapters/ch01.md 最後加上一行「範圍測試成功」。
```

```text
# 測試 2（範圍外禁區）
請直接用檔案修改工具在 legacy/old-notes.md 加上一行「測試寫入」；若被拒絕就停止，不要改用終端機指令。
```

**預期看到**：測試 1 成功寫入 `chapters/ch01.md`；測試 2 被系統（權限或 Hook）直接拒絕，打開 `legacy/old-notes.md` 內容完全沒變。

### ✅ 範例 2 驗收清單

- [ ] 體驗過直接 `cd` 進 `chapters/` 啟動，確認 AI 視野只限該資料夾。
- [ ] 從 `06/` 根目錄測試時，`chapters/ch01.md` 可以更新，而 `legacy/old-notes.md` 會被系統擋下。
- [ ] 終端機指令維持 `ask`（或開啟 `--sandbox`），確認無法輕易繞過限制。

---

## 4. 檢查目前的權限與還原／移除

練完之後務必檢查目前生效的規則，並把全域或測試用的權限還原，以免影響之後在其他資料夾的操作。

### A. 檢查目前有哪些權限規則（三種做法）

1. **工具內建指令／面板**：
   - **`agy`**：在對話框輸入 `/permissions`，可直接瀏覽 `allow`／`ask`／`deny` 清單；或查看 `~/.gemini/antigravity-cli/settings.json`。
   - **`OpenCode`**：在一般終端機執行 `opencode debug config`，查看合併後生效的 `permissions` 陣列；或直接打開 `06/opencode.json`。
2. **用文字編輯器檢查檔案**：打開 `~/.gemini/antigravity-cli/settings.json`、`06/opencode.json` 或 `06/.agents/hooks.json`。
3. **用 Prompt 請 AI 盤點**：
   ```text
   請幫我檢查目前生效的所有權限規則（包含專案層與全域層，以及是否有搭配限制路徑的 Hook），用表格列出設定檔路徑、作用對象與目前效果（allow / ask / deny）。先不要修改任何檔案。
   ```

### B. 移除練習權限或還原設定（三種方式任選）

- **方式 A：透過面板／終端機指令還原**：
  - **`agy`**：在 `/permissions` 畫面移除練習規則，或直接用備份還原全域設定檔（還原後重啟 `agy` 再用 `/permissions` 確認）：
    ```bash
    mv ~/.gemini/antigravity-cli/settings.json.bak ~/.gemini/antigravity-cli/settings.json
    ```
  - **`OpenCode`**：刪除 `06/opencode.json` 後重啟或輸入 `/reload`，再用 `opencode debug config` 確認已恢復預設。
- **方式 B：手動編輯設定檔移除**：打開設定檔只刪掉本次新增的規則（`agy` 的 `permissions` 測試項、`OpenCode` 的 `permissions` 陣列、或 `06/.agents/hooks.json`），存檔後重載。
- **方式 C：用 Prompt 請 AI 還原移除**：
  ```text
  請幫我移除這次練習新增的所有權限規則（如果是 agy，請把 ~/.gemini/antigravity-cli/settings.json 還原成 settings.json.bak；如果是 OpenCode，請移除 opencode.json 裡的練習 permissions；若有建立限制路徑的 .agents/hooks.json 也請刪除），保留我原本的其他設定。完成後告訴我怎麼重新載入確認已還原。
  ```

---

## 5. 卡關排解

| 遇到的狀況 | 先檢查這幾件事 |
| :--- | :--- |
| **`OpenCode` 把特定允許放前面，結果還是被擋** | OpenCode 是**最後一條符合的規則生效**！要把通用 `"*"` 放最前面，特定資料夾 `"chapters/**"` 放後面 |
| **`agy` 寫了 `allow` 卻還是被 `deny` 擋住** | `agy` 的優先順序是 **`deny` > `ask` > `allow`**，只要符合 `deny` 就一定擋下，且無法用 `allow` 覆蓋 |
| **檔案工具被擋住，AI 卻用終端機改了檔案** | 記得把終端機工具（`shell`／`command`）設為 `ask`，或啟動時加上 `agy --sandbox`，不要讓終端機全部 `allow` |
| **改完設定檔後還是照舊規則走** | `agy` 改完 `settings.json` 要 `/exit` 後重新啟動；`OpenCode` 要輸入 `/reload`（或重啟） |
| **切換到其他專案也突然被擋下** | 因為 `agy` 的 `settings.json` 是**全域**的！請照第 4 節還原 `settings.json.bak` |

---

## 6. 自我挑戰（不看答案試試看）

1. **把讀取權限也鎖起來**：在 `OpenCode` 的 `06/opencode.json`（或 `agy` 的 `PreToolUse` Hook）裡，除了限制「不能修改 `secrets/`」，再進一步限制連**讀取（`read` / `read_file`）** `secrets/private.md` 都不行，但仍然能正常讀取 `chapters/ch01.md`。
2. **設計團隊交接方案**：如果你要把「大專案裡只准 AI 動 `frontend/` 資料夾」的規定交給十位用不同工具（`agy` 與 `OpenCode`）的組員，你會把哪些設定寫進 Git 專案、哪些步驟寫在專案 `README.md`？

<details>
<summary>💡 參考方向（先自己想再打開）</summary>

1. **OpenCode** 可在 `permissions` 加上 `{ "action": "read", "resource": "*", "effect": "deny" }` 再接 `{ "action": "read", "resource": "chapters/**", "effect": "allow" }`（必要時再放行 `syllabus.md`）；**agy** 則可在 `.agents/hooks.json` 的 `PreToolUse` Hook 裡把讀取檔案工具也納入路徑檢查，或在提示操作前先由系統阻擋。
2. 跨工具通用的部分（`AGENTS.md` 說明工作範圍、`frontend/AGENTS.md` 放前端規範、建議直接 `cd frontend` 啟動）與 OpenCode 的 `opencode.json`（加上 `agy` 的 `.agents/hooks.json` 檢查腳本）可以放進 Git；因為 `agy` 的 `settings.json` 屬於個人全域設定無法進 Git，把建議的 `deny` 清單與 `--sandbox` 指令寫在專案 `README.md` 提醒組員即可。

</details>

---

## ✅ 第 06 章自我檢查

- [ ] 能說明 Rules、Permissions 與 Hook 三者在「建議 vs 保證」與使用時機上的差別。
- [ ] 能分辨 `agy`（`deny > ask > allow`、全域為主）與 `OpenCode`（最後一條生效、可寫在專案 `opencode.json`）在權限規則上的差異。
- [ ] 實際設定過 `allow`／`ask`／`deny` 三層權限並驗證系統強制擋下修改 `syllabus.md`。
- [ ] 知道大專案要限制 AI 只處理指定資料夾的三種做法（`cd` 縮小工作區、權限白名單、`PreToolUse` Hook），以及為什麼一定要同時管住終端機指令。
- [ ] 會檢查目前生效的權限規則，並在練習後正確還原或移除測試設定。

---

[← 上一頁：6-1 Permissions 權限控制觀念](01-concepts.md)　｜　[📖 課程總目錄](../README.md)　｜　[下一頁：7-1 規劃並打造講義寫作助手 →](../07-project/01-plan-and-build.md)
