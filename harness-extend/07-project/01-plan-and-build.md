# 7-1　組合實戰：規劃分工並打造講義寫作助手

> 📍 第 07 章：組合實戰（第 1 / 2 頁：規劃與建立）

**這一頁你會學到**：怎麼把同一個講義專案裡的六項需求分配給最適合的機制，並用一段話請 AI 一次建立好所有設定檔。

---

## 1. 準備練習資料夾

全程以 Markdown 講義示範，不需要寫程式。先用**檔案總管**建立 `~/terminal-ai-labs/handout/07`，在裡面建立 `chapters` 與 `drafts` 兩個子資料夾，再用**文字編輯器**建立以下三份測試檔案：

**`syllabus.md`**（放在 `07/` 根目錄）：
```markdown
# 課程正式課綱（核定版）

第 1 週：認識 Markdown
第 2 週：寫出清楚的講義
```

**`chapters/ch01.md`**：
```markdown
# 第一章：認識 Markdown

## 學習目標
學會用標題與條列排版講義。

## 重點說明
- 用 `#` 寫標題。
- 表格語法：待補充。
```

**`drafts/idea.md`**：
```markdown
# 草稿：進階排版

這份草稿尚未審核，先不要列入正式目錄。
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
| 4 | 每次執行終端機指令後，自動掃描 `chapters/` 的「待補充」 | **Hook** | 一定要發生，不能靠 AI 記性 |
| 5 | 絕對不能修改核定課綱 `syllabus.md` | **權限（`deny`）** | 禁止的事必須由系統強制擋下 |
| 6 | （選修）把檢查清單同步成 GitHub Issue 或 Notion 待辦 | **MCP** | AI 本來碰不到外部平台 |

> [!NOTE]
> 第 2 項和第 4 項是搭配：Rules 讓 AI **知道**正式講義在 `chapters/`，Hook 確保每次檢查時**真的有掃描**裡面的「待補充」標記。

---

## 3. 用一段話請 AI 建好設定

在**一般終端機**執行 `cd ~/terminal-ai-labs/handout/07` 並啟動 `agy` 或 `opencode`，送出：

```text
我想把這個資料夾設定成「講義寫作助手」，請依序完成，每一步完成後告訴我建立了哪個檔案：
1. 建立 AGENTS.md：一律用繁體中文回覆與撰寫講義；正式講義放在 chapters/；drafts/ 是未審核草稿，不要修改或列入正式目錄；syllabus.md 是已核定的正式課綱，絕對不能修改。規則保持簡短。
2. 建立專案 Skill handout-check，放在 .agents/skills/：當我說「幫我做課前檢查」時，依序列出 chapters/ 裡所有 .md 檔、檢查每一份是否都有「## 學習目標」小節、找出所有「待補充」標記與所在檔案，最後寫出 CHECKLIST.md，包含「講義清單、格式檢查、待補充項目」三個小節。description 要寫清楚觸發時機。
3. 依你這個工具的方式建立專案 Hook：每次執行完終端機指令後，自動執行掃描待補充標記的指令（agy 放在 .agents/hooks.json，工作目錄在 .agents/，指令用 grep -rn "待補充" ../chapters/ 2>/dev/null || echo "✅ 沒有待補充標記"；OpenCode 用 grep -rn "待補充" chapters/ 2>/dev/null || echo "✅ 沒有待補充標記"），timeout 設 10 秒。
4. 告訴我要怎麼設定權限，讓你無法修改 syllabus.md。如果權限設定檔在全域，先不要改，等我確認。
```

### 權限設定位置（先看清楚再讓 AI 套用）

| 工具 | 權限放在哪裡 | 注意事項 |
| :--- | :--- | :--- |
| **OpenCode** | 專案的 `opencode.json` | 可一起分享給組員，設定只影響這個講義資料夾 |
| **agy** | 全域 `~/.gemini/antigravity-cli/settings.json` | 會影響你電腦上所有專案！請先請 AI 備份原檔再修改，下一頁練習結束會教你還原 |

確認 AI 提出的第 4 步權限設定合理後，回覆它「同意，請幫我設定權限」。

---

## 4. 先看檔案，再重新啟動

用**檔案總管**（Mac 按 `Cmd + Shift + .`、Windows 勾選「顯示隱藏的項目」可看 `.agents/` 或 `.opencode/`）或文字編輯器打開檢查三個重點：

- `AGENTS.md`：有四條簡短規則，`syllabus.md` 那條附了原因，整份一個畫面看得完。
- `.agents/skills/handout-check/SKILL.md`：有 `name: handout-check` 和包含「課前檢查」字樣的 `description`。
- Hook 檔案：agy 看得到 `.agents/hooks.json`；OpenCode 看得到 `.opencode/` 底下的外掛檔案。

確認檔案都在之後，輸入 `/exit` 離開 AI 工具再重新啟動（讓規則、Skill、Hook 與權限全部重新載入），用 `/skills` 與 `/hooks`（OpenCode 改看 `.opencode/plugins/` 裡的外掛檔，或在終端機執行 `opencode plugin list`）確認都有列出，就能前往下一頁進行踩線驗收！

---

[← 上一頁：6-2 動手設定權限與限定工作資料夾](../06-permissions/02-hands-on.md)　｜　[📖 課程總目錄](../README.md)　｜　[下一頁：7-2 故意踩線驗收與分享 →](02-verify-and-share.md)
