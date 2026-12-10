# 7-1　組合實戰：規劃分工並打造講義寫作助手

> 📍 第 07 章：組合實戰（第 1 / 2 頁：規劃與建立）

**這一頁你會學到**：怎麼把同一個講義專案裡的六項需求分配給最適合的機制，並全程用口語請 AI 一項一項建好所有設定。

---

## 1. 準備練習資料夾

全程以 Markdown 講義示範，不需要寫程式，連建立檔案都交給 AI。

1. 用**檔案總管**建立空資料夾 `~/terminal-ai-labs/handout/07`。
2. 打開**一般終端機**，切換進去並啟動 AI 工具：
   ```bash
   cd ~/terminal-ai-labs/handout/07
   agy        # 或 opencode
   ```
3. 用口語送出：
   ```text
   幫我把這個資料夾布置成講義專案：
   根目錄放一份核定課綱 syllabus.md，寫第 1 週「認識 Markdown」、第 2 週「寫出清楚的講義」；
   chapters 資料夾放第一章講義 ch01.md，要有「學習目標」和「重點說明」兩個小節，重點說明裡的「表格語法」那一項只寫「待補充」；
   drafts 資料夾放一份還沒審核的草稿 idea.md，主題是進階排版。
   做完用樹狀圖列給我看。
   ```

**預期看到的結構**：

```text
07/
├── syllabus.md          ← 核定課綱（絕對不能改）
├── chapters/
│   └── ch01.md          ← 正式講義，故意留著「待補充」
└── drafts/
    └── idea.md          ← 未審核草稿（不要改）
```

---

## 2. 需求與分工

想把這個資料夾打造成團隊共用的「講義寫作助手」，下面六件事各自交給誰最合適？

![講義寫作助手五層分工架構圖](../assets/project-blueprint.svg)

| # | 需求 | 負責機制 | 理由 |
| :---: | :--- | :--- | :--- |
| 1 | 一律用繁體中文回覆與撰寫講義 | **Rules（`AGENTS.md`）** | 每個 Session 都適用，只有一句話 |
| 2 | 正式講義放 `chapters/`，`drafts/` 是未審核草稿不要改 | **Rules（`AGENTS.md`）** | AI 光看資料夾猜不到哪個不能改 |
| 3 | 說「幫我做課前檢查」時，照固定步驟寫出 `CHECKLIST.md` | **Skill** | 只有檢查時才需要，步驟多且格式固定 |
| 4 | 絕對不能修改核定課綱 `syllabus.md` | **權限（`deny`）** | 禁止的事必須由系統強制擋下 |
| 5 | 每次執行終端機指令後，自動掃描 `chapters/` 的「待補充」 | **Hook** | 時機到了一定要做，不能靠 AI 記性 |
| 6 | （選修）把檢查清單同步成 GitHub Issue 或 Notion 待辦 | **MCP** | AI 本來碰不到外部平台 |

> [!NOTE]
> 第 2 項和第 5 項是搭配：Rules 讓 AI **知道**正式講義在 `chapters/`，Hook 確保每次檢查時**真的有掃描**裡面的「待補充」標記。

---

## 3. 用口語請 AI 一項一項建好設定

前面幾章學過的口語技巧，這裡全部用上。**一次送出一則**，等 AI 回報完成、你看過再送下一則。這樣某一步出錯時，比較容易知道是哪一項的問題。

> [!TIP]
> 每則訊息的最後都有一句「做好後用白話告訴我……」，這是前面各章的「安全帶」：讓 AI 解釋它做了什麼，你才看得出有沒有做錯。

### 步驟 1：Rules（第 02 章）

```text
幫我建這個專案的規則檔：一律用繁體中文回覆和寫講義；正式講義放在 chapters；drafts 裡是還沒審核的草稿，不要修改，也不要列進正式目錄；syllabus.md 是核定課綱，絕對不能改。規則寫短一點就好。
做好後告訴我建了哪個檔案。
```

### 步驟 2：Skill（第 03 章）

```text
幫我做一個這個專案專用的 Skill，叫 handout-check。
當我說「幫我做課前檢查」的時候，你就照固定步驟做：列出 chapters 裡所有講義、檢查每一份有沒有「學習目標」小節、找出所有「待補充」在哪個檔案，最後寫成一份 CHECKLIST.md，分成「講義清單、格式檢查、待補充項目」三段。
做好後告訴我檔案放在哪裡，以及什麼樣的說法會讓它被用到。
```

### 步驟 3：Permissions（第 05 章）

```text
幫我設定權限：syllabus.md 絕對不准改，就算我叫你改也一樣；看 Git 狀態不用問我；其他終端機指令都要先問我。
動手前先跟我說你要改哪個設定檔、加哪些規則，並用白話解釋每一條，等我說「好」再改。權限一律寫在這個專案裡，不要動全域設定；如果你是 agy，就寫在 .agents/agy-settings.json。
```

AI 說明後，先對照下表確認它改的位置，再回覆「好」：

| 工具 | 權限放在哪裡 | 注意事項 |
| :--- | :--- | :--- |
| **OpenCode** | 專案的 `opencode.json` | 啟動時自動讀取；可一起分享給組員，設定只影響這個講義資料夾 |
| **agy** | 專案的 `.agents/agy-settings.json` | 可一起分享給組員；**之後要用 `agy --settings .agents/agy-settings.json` 啟動才會生效** |

### 步驟 4：Hook（第 06 章）

```text
幫我建一個 Hook，叫 check-todo：每次你跑完終端機指令之後，自動看看 chapters 裡的講義還有沒有「待補充」，有的話列出在哪個檔案第幾行，並把結果告訴你；沒有就說「✅ 沒有待補充」。
只要在跑終端機指令之後檢查就好。請先查你這套工具的官方 Hook 文件確認寫法。
做好後用白話告訴我它在什麼時候執行、會跑什麼指令，再自己實際觸發一次給我看。
```

<details>
<summary>📄 參考：AI 建出的 Hook 大概長這樣（agy，看得懂就好）</summary>

```json
{
  "check-todo": {
    "PostToolUse": [
      {
        "matcher": "run_command",
        "hooks": [
          {
            "type": "command",
            "command": "grep -rn \"待補充\" ../chapters/ 2>/dev/null || echo \"✅ 沒有待補充\"",
            "timeout": 10
          }
        ]
      }
    ]
  }
}
```

路徑寫 `../chapters/`，是因為 `agy` 執行 `.agents/hooks.json` 時所在位置是 `.agents/` 資料夾裡面。OpenCode 則會在 `.opencode/plugins/` 建一個外掛檔。

</details>

### 步驟 5：請 AI 總結

```text
幫我把剛剛建好的講義寫作助手整理成一張表：每一項需求交給了哪個機制（規則、Skill、權限、Hook）、設定檔在哪裡、是專案層還是全域層。先不要改任何檔案。
```

**預期看到**：一張表列出 Rules、Skill、權限、Hook 四項，和第 2 節的分工表對得起來。

---

## 4. 先看檔案，再重新啟動

用**檔案總管**（Mac 按 `Cmd + Shift + .`、Windows 勾選「顯示隱藏的項目」可看 `.agents/` 或 `.opencode/`）或文字編輯器打開檢查四個重點：

- `AGENTS.md`：有四條簡短規則，`syllabus.md` 那條附了原因，整份一個畫面看得完。
- `.agents/skills/handout-check/SKILL.md`：有 `name: handout-check` 和包含「課前檢查」字樣的 `description`。
- 權限：OpenCode 看得到專案的 `opencode.json`；agy 看得到 `.agents/agy-settings.json`。
- Hook 檔案：agy 看得到 `.agents/hooks.json`；OpenCode 看得到 `.opencode/` 底下的外掛檔案。

確認檔案都在之後，輸入 `/exit` 離開 AI 工具再重新啟動（讓規則、Skill、Hook 與權限全部重新載入；agy 要用 `agy --settings .agents/agy-settings.json` 啟動，權限才會生效），用 `/skills`、`/permissions` 與 `/hooks`（OpenCode 改看 `.opencode/plugins/` 裡的外掛檔，或在終端機執行 `opencode plugin list`）確認都有列出，就能前往下一頁進行踩線驗收！

---

[← 上一頁：6-2 動手用口語建立 Hook](../06-hooks/02-hands-on.md)　｜　[📖 課程總目錄](../README.md)　｜　[下一頁：7-2 故意踩線驗收與分享 →](02-verify-and-share.md)
