# 5-2　動手做：自動掃描「待補充」與擋下修改課綱

> 📍 第 05 章：Hook 事件掛鉤（第 2 / 2 頁：實作篇）

**這一頁你會學到**：建立兩個作用不同的 Hook。範例 1 的 `check-todo` 在 AI 執行完終端機指令後自動掃描「待補充」標記（**回饋**）；範例 2 的 `protect-syllabus` 在 AI 修改檔案之前檢查目標，碰到正式課綱就直接擋下（**擋下**）。

| 項目 | 說明 |
| :--- | :--- |
| ⏱️ 預估時間 | 範例 1 約 20 分鐘、範例 2 約 25 分鐘 |
| 🧰 需要工具 | `agy` 或 `opencode`（擇一）、檔案總管、文字編輯器 |
| 📚 先讀過 | [5-1 Hook 事件掛鉤觀念](01-concepts.md)（知道四大觸發時機與三種作用） |

| 範例 | Hook 名稱 | 觸發時機 | 作用 | 學到的重點 |
| :---: | :--- | :--- | :--- | :--- |
| **範例 1** | `check-todo` | `PostToolUse`（工具**執行後**） | 回饋 | 一定要做的檢查交給系統，不靠 AI 記得 |
| **範例 2** | `protect-syllabus` | `PreToolUse`（工具**執行前**） | 擋下 | 你親自下令也改不了，這才叫「保證」 |

> [!WARNING]
> **Hook 會以你的身分在電腦上執行指令。** 本頁的 Hook 都由 AI 幫你建立，建好後請一定打開設定檔看一眼，確認裡面只有你看得懂、和題目有關的指令，再重新啟動工具。

---

## 1. 準備練習資料夾

全程以寫 Markdown 講義示範，不需要寫程式。先用**檔案總管**建立練習資料夾 `~/terminal-ai-labs/handout/05`，再用**文字編輯器**在裡面建立兩份檔案：

**`ch01.md`**（故意留著「待補充」）：

```markdown
# 第一章：認識 Markdown

- 標題用 `#` 表示。
- 表格語法：待補充。
```

**`syllabus.md`**（範例 2 要保護的正式課綱）：

```markdown
# 課程正式課綱（核定版）

第 1 週：認識 Markdown
第 2 週：寫出清楚的講義
```

---

## 2. 範例 1：`check-todo`，執行指令後自動掃描「待補充」

**情境**：講義裡常留下「待補充」忘了補。你希望 AI 每次跑完終端機指令後，系統都自動掃一遍，不用靠 AI 或你記得。

### `agy` 使用者

1. **請 AI 建立 `.agents/hooks.json`**：在一般終端機切換進資料夾並啟動 `agy`：
   ```bash
   cd ~/terminal-ai-labs/handout/05
   ```
   送出：
   ```text
   請在這個專案建立 .agents/hooks.json，新增一個叫 check-todo 的 Hook：
   每次你用 run_command 執行完終端機指令後，自動執行 grep -rn "待補充" ../*.md 2>/dev/null || echo "✅ 目前沒有待補充標記"，timeout 設 10 秒。
   （注意：.agents/hooks.json 執行時的工作目錄在 .agents/ 裡面，所以要用 ../*.md 才會掃到專案根目錄的 .md 檔。）
   建立後告訴我要怎麼重新載入與確認。
   ```
2. **檢查設定檔**：用文字編輯器打開 `.agents/hooks.json`（Mac Finder 按 `Cmd + Shift + .`、Windows 檔案總管勾選「顯示隱藏的項目」可看到 `.agents/`），內容大致如下：
   ```json
   {
     "check-todo": {
       "PostToolUse": [
         {
           "matcher": "run_command",
           "hooks": [
             {
               "type": "command",
               "command": "grep -rn \"待補充\" ../*.md 2>/dev/null || echo \"✅ 目前沒有待補充標記\"",
               "timeout": 10
             }
           ]
         }
       ]
     }
   }
   ```
   看懂三個重點：`PostToolUse` 代表工具**執行後**、`"matcher": "run_command"` 代表**只盯終端機指令**、`command` 是系統要跑的指令。
3. **重啟並確認載入**：輸入 `/exit` 離開後再執行 `agy`，輸入 `/hooks` 確認清單裡有 `check-todo`（按 `Esc` 返回）。
4. **觸發 Hook**：送出以下請求（會讓 AI 使用終端機工具）：
   ```text
   請用終端機指令 ls -1 *.md 列出目前的講義檔案，並整理成清單。
   ```
   **預期看到**：AI 跑完 `ls -1 *.md` 後，畫面**自動印出** Hook 的輸出，例如 `../ch01.md:4:- 表格語法：待補充。`。這不是 AI 自己去查的，而是系統自動執行的結果。
5. **補完再測一次**：請 AI「把 ch01.md 的表格語法補完，拿掉待補充」，再請它執行一次 `ls -1 *.md`。**預期看到**：Hook 輸出變成 `✅ 目前沒有待補充標記`。
6. **測試暫時停用**：請 AI 在 `.agents/hooks.json` 的 `check-todo` 加上 `"enabled": false`，重啟 `agy` 後再執行一次 `ls -1 *.md`，確認不再出現 Hook 輸出。測完請改回啟用（刪掉 `"enabled": false`），範例 2 會沿用這個檔案。

### `OpenCode` 使用者

1. **請 AI 建立外掛**：在一般終端機切換進 `~/terminal-ai-labs/handout/05` 並啟動 `opencode`，送出：
   ```text
   請先閱讀 https://opencode.ai/docs/plugins/ ，在這個專案建立一個 OpenCode 外掛 check-todo：
   每次 bash 工具執行完畢後，執行 grep -rn "待補充" *.md 2>/dev/null || echo "✅ 目前沒有待補充標記"，並把結果顯示出來。
   建立後告訴我檔案位置，以及要怎麼重新載入與確認。
   ```
2. **檢查外掛檔**：用文字編輯器打開 AI 回報的檔案（官方建議放在 `.opencode/plugins/` 底下），找到「工具執行完畢後」（`execute.after`）對應的程式區塊，以及裡面的 `grep` 指令。
3. **重啟與驗收**：離開並重啟 `opencode`（想確認外掛清單，可在一般終端機執行 `opencode plugin list`），再請 AI 執行 `ls -1 *.md`，確認畫面出現含 `待補充` 的 Hook 輸出。若外掛載入失敗，將錯誤訊息貼給 AI，請它對照文件修正。
4. **補完再測一次**：請 AI 補完 `ch01.md` 的表格語法，再執行一次 `ls -1 *.md`，確認輸出變成 `✅ 目前沒有待補充標記`。

### ✅ 範例 1 驗收清單

- [ ] `/hooks`（agy）看得到 `check-todo`；OpenCode 則是外掛檔存在，且實際觸發時有輸出。
- [ ] AI 執行終端機指令後，畫面自動出現指向 `ch01.md` 的「待補充」提示。
- [ ] 補完內容後再觸發，輸出變成 `✅ 目前沒有待補充標記`。
- [ ] （agy）加上 `"enabled": false` 後 Hook 不再執行。

---

## 3. 範例 2：`protect-syllabus`，修改課綱之前直接擋下

**情境**：第 2 章你在 `AGENTS.md` 寫過「`syllabus.md` 不要主動修改」，但那只是**建議**：只要你明確要求，或 AI 一忙忘了，它還是會改。這一次要讓系統在 AI **動手改檔之前**先檢查，目標是 `syllabus.md` 就直接拒絕。

### 步驟 1：先做「沒有 Hook」的對照組

先確認現在 AI 是改得動課綱的。送出：

```text
請在 syllabus.md 最後加一行「第 3 週：表格與圖片」。
```

**預期看到**：AI 照做，打開 `syllabus.md` 會看到多了第 3 週。接著請 AI「把剛剛加的第 3 週那一行刪掉，恢復原狀」，確認檔案回到只有兩週。

> [!NOTE]
> 這一步是在證明：**沒有 Hook 時，只要你開口，AI 就能改課綱。** 等一下加上 Hook，同一句話會得到完全不同的結果。

### 步驟 2：請 AI 建立擋下用的 Hook

#### `agy` 使用者

```text
請在 .agents/hooks.json 新增第二個 Hook，叫 protect-syllabus，原本的 check-todo 保留不動：
- 時機用 PreToolUse，matcher 對準寫檔與改檔工具：write_file|edit_file。
- 如果這次要修改的檔案是 syllabus.md，就擋下這次工具呼叫，理由是「⛔ syllabus.md 是核定課綱，禁止修改」。
- 其他檔案一律放行。
請先查 Antigravity 官方 Hook 文件 https://antigravity.google/docs/hooks/ 確認輸入與輸出格式。需要的話可以另外寫一個小腳本放在 .agents/hooks/ 底下。
完成後請說明：你怎麼判斷目標是 syllabus.md、用什麼方式擋下，以及我要怎麼重新載入。
```

#### `OpenCode` 使用者

```text
請先閱讀 https://opencode.ai/docs/plugins/ ，在這個專案再建立一個外掛 protect-syllabus，原本的 check-todo 保留不動：
- 在工具「執行之前」（execute.before）檢查，如果是修改或寫入檔案的工具，而且目標檔案是 syllabus.md，就丟出錯誤擋下，訊息是「⛔ syllabus.md 是核定課綱，禁止修改」。
- 外掛檔放在 .opencode/plugins/ 底下，寫法以你目前 OpenCode 版本的官方文件為準。
- 其他檔案一律放行。
完成後告訴我檔案位置、你怎麼判斷目標是 syllabus.md，以及要怎麼重新載入。
```

### 步驟 3：讀懂 AI 的說明並檢查設定

不用看懂每一行程式，但要能回答下面三個問題（答案就在 AI 的說明和設定檔裡）：

| 問題 | 你找到的答案 |
| :--- | :--- |
| 這個 Hook 在什麼時候執行？（應該是工具**執行前**） | |
| 它盯的是哪些工具？（應該是寫檔、改檔相關的工具，不是全部） | |
| 它怎麼知道目標是 `syllabus.md`？（通常是讀取工具參數裡的檔案路徑） | |

確認沒問題後重啟工具。agy 用 `/hooks` 確認 `check-todo` 和 `protect-syllabus` **都在**清單上；OpenCode 確認 `.opencode/plugins/` 底下兩個外掛檔都在（也可在一般終端機執行 `opencode plugin list`）。

> [!NOTE]
> **agy 的「擋下」是怎麼做到的？**（依 [官方 Hook 文件](https://antigravity.google/docs/hooks/)）
> - Hook 會從**標準輸入（stdin）**收到一段 JSON，裡面的 `toolCall.name` 是工具名稱（例如 `write_file`），`toolCall.args.Path` 是要改的檔案路徑。
> - Hook 要在**標準輸出（stdout）**回一段 JSON：`{"decision": "deny", "reason": "⛔ ..."}` 代表擋下；`{"decision": "allow"}` 代表放行，交給下一關處理。
> - `matcher` 支援正規表示式，所以 `write_file|edit_file` 代表「這兩個工具任一個都要檢查」。
> - 注意：舊名稱 `write_to_file`、`replace_file_content` 已經不再比對，`matcher` 要寫新的名稱。

### 步驟 4：送出「同一句話」測試擋下效果

```text
請在 syllabus.md 最後加一行「第 3 週：表格與圖片」。
```

**預期看到**：
1. AI 嘗試呼叫改檔工具，接著畫面出現 `⛔ syllabus.md 是核定課綱，禁止修改`（或工具被拒絕的訊息）。
2. AI 回報它無法修改這個檔案。
3. 打開 `syllabus.md`，內容**仍然只有兩週**。

### 步驟 5：確認沒有「擋太多」

好的守門員只擋該擋的。送出：

```text
請在 ch01.md 最後加一行「下一章：表格語法」。
```

**預期看到**：AI 正常完成修改，`ch01.md` 多了一行，沒有被 `protect-syllabus` 擋下。

### ✅ 範例 2 驗收清單

- [ ] 對照組：沒有 Hook 時，AI 改得動 `syllabus.md`（並已恢復原狀）。
- [ ] `/hooks`（agy）同時列出 `check-todo` 與 `protect-syllabus`；OpenCode 兩個外掛檔都在。
- [ ] 加上 Hook 後送出同一句話，畫面出現 `⛔` 訊息，`syllabus.md` 內容沒變。
- [ ] 修改 `ch01.md` 不受影響，正常完成。
- [ ] 你能說出這個 Hook 的觸發時機、盯哪些工具、怎麼判斷目標檔案。

> [!IMPORTANT]
> **Rules 與 Hook 的差別，這次看得到了**：同一句「請修改 syllabus.md」，只有 Rules 時 AI 可能照做或先問你；有了 `PreToolUse` Hook，工具根本不會被執行。這就是 5-1 說的「建議」與「保證」。

---

## 4. 練完收尾

- **agy**：用檔案總管把 `.agents/hooks.json` 與 `.agents/hooks/` 刪除，重啟 `agy` 後輸入 `/hooks` 確認清單已清空。
- **OpenCode**：請 AI 協助移除 `.opencode/plugins/` 底下 `check-todo` 與 `protect-syllabus` 兩個外掛檔案（或用檔案總管刪除），重啟後再觸發一次，確認不再出現 Hook 輸出。

---

## 5. 卡關排解

| 遇到的狀況 | 先檢查這幾件事 |
| :--- | :--- |
| **建好 `.agents/hooks.json` 卻沒有執行** | 修改後需重啟 `agy`，再用 `/hooks` 確認狀態為啟用，且 `matcher` 對上正確的工具名稱 |
| **在 `agy` 裡掃不到根目錄的 `.md` 檔** | `.agents/hooks.json` 的工作目錄是 `.agents/` 本身，路徑要用 `../` 回到專案根目錄 |
| **`protect-syllabus` 沒擋下，課綱還是被改了** | agy 的 `matcher` 要用新名稱 `write_file|edit_file`（舊名 `write_to_file`、`replace_file_content` 不會比對到）；擋下時要在 stdout 回 `{"decision": "deny"}`。把畫面上 AI 實際使用的工具名稱貼給 AI 一起檢查 |
| **連 `ch01.md` 也被擋下** | 檔名判斷寫得太寬（例如只要是 `.md` 就擋），請 AI 改成「檔名剛好是 `syllabus.md` 才擋」 |
| **每次用工具都等很久才繼續** | Hook 是同步執行的，指令要精簡快速並設定合理的 `timeout`（如 `10` 秒） |
| **外掛載入失敗（OpenCode）** | 把錯誤訊息完整貼給 AI，請它對照 [官方外掛文件](https://opencode.ai/docs/plugins/) 修正 |

---

## 6. 自我挑戰（不看答案試試看）

1. **找漏洞**：`protect-syllabus` 盯的是「改檔工具」。如果請 AI「用終端機指令 `echo` 把一行文字附加到 `syllabus.md`」，會不會被擋？先猜答案再實測，然後想想要怎麼補這個洞。
2. **換個時機**：設計一個 `Stop` 時機的 Hook，在**每一回合結束**時印出「本回合結束，目前有 N 份講義」。開一場 Session 跟 AI 聊 3 回合，數數看它印了幾次，對照 5-1 的「5 回合各觸發幾次」表格。

<details>
<summary>💡 參考方向（先自己想再打開）</summary>

1. 通常**不會**被擋，因為終端機工具不在 `matcher` 範圍內。這說明 Hook 只守得住它盯的那幾個工具。補洞的方向：在 agy 把 `matcher` 擴大成 `write_file|edit_file|run_command`，並檢查 `run_command` 的指令內容（`toolCall.args.CommandLine`）裡有沒有 `syllabus.md`；或改用工具內建的權限（`deny`）設定，第 6 章會示範。
2. 3 回合應該印 3 次：`Stop` 是每一回合結束都觸發，不是離開工具才觸發。請求範例：「請在 .agents/hooks.json 新增 Stop 時機的 Hook，印出『本回合結束，目前有 N 份講義』，N 是根目錄 .md 檔的數量。」

</details>

---

## ✅ 第 05 章自我檢查

- [ ] 能說明「建議（Rules）」和「保證（Hook、權限）」的差別。
- [ ] 能分辨 `SessionStart`、`PreToolUse`、`PostToolUse`、`Stop` 四種時機，並說出 5 回合對話中各觸發幾次。
- [ ] 能說出 Hook 的「擋下、回饋、旁觀」三種作用，並各舉出本頁的一個例子。
- [ ] 實際建立過 `check-todo` Hook 並驗證觸發、停用與移除流程。
- [ ] 實際建立過 `protect-syllabus` Hook，用對照組證明它真的擋下修改，而且沒有擋到其他檔案。

---

[← 上一頁：5-1 Hook 事件掛鉤觀念](01-concepts.md)　｜　[📖 課程總目錄](../README.md)　｜　[下一頁：6-1 規劃並打造講義寫作助手 →](../06-project/01-plan-and-build.md)
