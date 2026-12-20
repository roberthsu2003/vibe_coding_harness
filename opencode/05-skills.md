# 05　Skill 配置

> ★★ 進階　｜　[← 04 環境配置](04-config.md)　｜　[章節首頁](./README.md)　｜　下一站：[06 AGENTS.md 專案規則 →](06-agents-md.md)

**連續實作**　[05 用 Skill 做第二張卡](lab/README.md#05-用-Skill-做第二張卡)（沿用複習卡專案，與本站獨立練習分開）

**這一站你會學到**：Skill 的「區域 vs 全域」差異、如何取得並使用**外部 Skill**、如何從零建立**自訂 Skill**，以及怎麼測試、停用與刪除 Skill。

![Skill 的運作方式](assets/skill-flow.svg)

> [!TIP]
> **還沒學過 Rules、Skill、MCP、Hook 的分工？** 這四項幾乎是現代所有 AI Harness 的共同語言。建議先看 [Rules、Skill、MCP、Hook 共通觀念](../harness-extend/README.md) 與 [第 03 章：Skill 技能](../harness-extend/03-skills/README.md)，先用寫 Markdown 講義的範例搞懂什麼該放進 Skill，再回來照這站學 OpenCode 的檔案結構與操作。

---

## 開始前：建立本節練習資料夾

先完成[課堂練習準備](../practice/README.md)的工具確認與教材下載，再在**一般終端機**逐行執行：

```bash
python3 ~/terminal-ai-course/practice/prepare.py ~/terminal-ai-labs/opencode/05
cd ~/terminal-ai-labs/opencode/05
opencode
```

看到目的資料夾已存在時，直接 `cd` 進去接續；要重做則把路徑最後一段改成 `05-retry`。本節的程式、筆記與初始 Git commit 都已準備好。

---

## 1. Skill 是什麼？

**Skill 就像交給 AI 的一份工作手冊。** 你把某件事的做法寫下來，之後 AI 遇到這件事就會翻開手冊照做，你不用每次重新交代。

它和另外兩個功能很像，差別在這裡：

| | `AGENTS.md`（規則） | 斜線指令 | Skill（工作手冊） |
| :--- | :--- | :--- | :--- |
| **何時作用** | 每次對話都載入 | 你輸入 `/指令` 時 | AI 判斷需要時，或你用 `@` 指定時 |
| **適合內容** | 永遠要遵守的規矩 | 常打的一段話 | 特定工作的步驟 |
| **例子** | 一律用繁體中文回覆 | `/hello 小明` | 幫我出複習測驗、用白話文解說程式 |

> [!TIP]
> 同一件事交代 AI 超過兩次，就值得做成 Skill。

---

## 2. 區域（專案） vs 全域（個人）

每個 Skill 都是一個資料夾，裡面一定要有 `SKILL.md`。依照存放位置不同，分為**區域（專案）**與**全域（個人）**：

| 範圍 | 存放路徑 | 誰能用 | 適合放什麼 | 優先順序 |
| :--- | :--- | :--- | :--- | :---: |
| **區域（專案）** | `.opencode/skills/<名稱>/SKILL.md` | **只有這個專案**（可 commit 進 Git 分享給組員） | 專案專用的解說格式、檢查流程、團隊規範 | 1（最高，會覆蓋同名全域 Skill） |
| **全域（個人）** | `~/.config/opencode/skills/<名稱>/SKILL.md` | **你電腦上的所有專案** | 個人習慣用的工具（出題複習、筆記整理、寫 commit） | 2 |

> [!NOTE]
> - `.opencode` 前面有一個點，Finder 預設看不到（按 `Cmd+Shift+.` 可以顯示）。
> - 如果區域和全域有**同名的 Skill**，OpenCode 會優先使用**區域（專案）**的版本。

---

## 3. 使用「外部 Skill」的兩種方式

別人寫好的 Skill 不用自己重寫，在 OpenCode 中有兩種常見取得方式：

### 方式 A：直接共用其他 AI 工具的外部 Skill

OpenCode 會自動讀取其他工具的 Skill 資料夾，所以你在其他工具裝過的外部 Skill，在這裡也能直接用：

| 來源 | 區域（專案） | 全域（個人） |
| :--- | :--- | :--- |
| **通用格式（如 `agy`）** | `.agents/skills/<名稱>/` | `~/.agents/skills/<名稱>/` |
| **Claude Code** | `.claude/skills/<名稱>/` | `~/.claude/skills/<名稱>/` |

**共用 Skill 的完整小範例**：先完成第 4 節 explain-code，再用檔案總管（顯示隱藏資料夾）建立 `.agents/skills` 資料夾，將整個 `.opencode/skills/explain-code` 複製到 `.agents/skills/explain-code`。把原 `.opencode/skills/explain-code` 資料夾移到 `skill-backup/explain-code` 暫存，避免同名來源遮蔽測試。`/reload` 後送出 `@explain-code 請解說 guess.py`，應仍能載入並輸出四個小節。練完用檔案總管刪掉共用副本，再把原資料夾移回並重載。全域的 agy Skill 目錄是 `~/.gemini/config/skills`；若要共用需手動複製到表列來源，不能假設會自動讀取該目錄。

### 方式 B：從 GitHub 或同學分享取得單一 Skill

如果網路上或同學分享了一個 Skill 資料夾（裡面有 `SKILL.md`），只要把整個資料夾放進對應目錄即可：

- **只給這個專案用（區域）**：放到 `<專案>/.opencode/skills/<skill-名稱>/`
- **所有專案都要用（全域）**：放到 `~/.config/opencode/skills/<skill-名稱>/`

#### 動手實作：從 GitHub 安裝非程式類 Skill（以製作簡報 `pptx` 為例）

[anthropics/skills](https://github.com/anthropics/skills) 是官方開源的 Skill 寶庫，裡面有很多**非寫程式**的實用 Skill（如製作簡報 `pptx`、Word 文件 `docx`、PDF 處理 `pdf`）。

1. **下載並放到專案（區域）目錄**：
   先在一般終端機將範例庫下載到暫存資料夾：
   ```bash
   task_skill_source=$(mktemp -d)
   git clone --depth 1 https://github.com/anthropics/skills.git "$task_skill_source"
   echo "$task_skill_source"
   ```
   接著打開檔案總管前往印出的路徑（Mac Finder 按 `Cmd + Shift + G` 貼上路徑），將裡面的 `skills/pptx` 資料夾複製到專案的 `.opencode/skills/pptx`（若看不到 `.opencode/`，Mac 按 `Cmd + Shift + .`、Windows 勾選「顯示隱藏的項目」；或用編輯器建立 `.opencode/skills` 資料夾）。
   > 想改成**全域**（所有專案都能用），放到 `~/.config/opencode/skills/pptx` 即可。

2. **檢查並載入**：打開 `.opencode/skills/pptx/SKILL.md` 確認內容安全後，在 OpenCode 輸入 `/reload`（再用 `/skills` 確認看到 `pptx`）。

3. **實際試用（非程式任務）**：
   ```text
   @pptx 請幫我製作一份 5 頁的簡報（intro.pptx），主題是「AI 協作開發入門」，大綱如下：
   第 1 頁（封面）：標題「AI 協作開發入門」、副標題「用終端機與 AI 一起寫程式」
   第 2 頁：什麼是 AI Coding Agent？（一句話定義＋三個常見用途）
   第 3 頁：傳統寫程式 vs AI 協作的差別（對照表）
   第 4 頁：新手必學的三個好習慣（說清楚需求、分小步測試、自己看過程式碼）
   第 5 頁（總結）：今天就能開始的第一步與 Q&A
   ```

**製作前補齊依賴**：這個外部 Skill 可能依賴 Node.js、Python 套件與簡報渲染工具。先在對話框送出：

   ```text
   請先讀取 .opencode/skills/pptx/SKILL.md 與其提到的依賴說明，列出本機缺少的工具，並依手冊提供安裝指令。請先完成環境確認，再做五頁簡報；不能只回傳大綱或 Markdown 冒充 PPTX。
   ```

   依清單完成安裝後再送出五頁任務。**驗收**：在檔案總管找到實際的 intro.pptx，用 PowerPoint、Keynote 或 LibreOffice 開啟，確認恰有 5 頁且對應指定主題，文字沒有溢出、圖片沒有遺失。若沒有可開啟 PPTX 的軟體，先安裝其中一種，不能只用檔案存在判定通過。讓 AI 依 Skill 的渲染／檢查步驟確認成品，若依賴無法安裝則明確記錄哪一步未完成。

   上面的暫存來源可保留作比對；練完用檔案總管移除本次 mktemp 產生的來源資料夾即可。重做時先確認專案沒有同名 pptx Skill，避免複製成巢狀資料夾。

4. **不想用了怎麼刪**：
   打開檔案總管（顯示隱藏資料夾）將 `.opencode/skills/pptx` 資料夾移到垃圾桶，回到 OpenCode 輸入 `/reload` 就移除了。

> [!CAUTION]
> Skill 資料夾裡可能包含腳本或操作指示。使用來路不明的外部 Skill 前，**請先打開 `SKILL.md`（與 `scripts/`）看過內容**，確認沒有危險指令再載入。

---

## 4. 自訂 Skill：兩個學生可直接動手做的範例

以下兩個範例不需要複雜專案環境，**任何程式碼或筆記資料夾都能立刻測試**。

### 範例 1（區域・專案 Skill）：用一句話請 AI 建立「程式碼白話解說員」

適合放在課堂專案的 `.opencode/skills/`，組員 pull 下來就能一起用。

#### 步驟 1：先請 AI 生一段測試用的程式碼

如果目前資料夾是空的，先在 OpenCode 對話框請 AI 建立一個小程式來當練習素材：

```text
請幫我建立一個簡單的 Python 猜數字小遊戲 guess.py，功能包含 1 到 100 隨機取數、最多猜 5 次、每次提示太大或太小。
```

#### 步驟 2：請 AI 建立 Skill

接著在 OpenCode 對話框輸入：

```text
請幫我在這個專案建立一個 OpenCode skill，名稱叫 explain-code，
放在 .opencode/skills/ 底下，用途是用初學者聽得懂的繁體中文解說指定程式碼，必須包含：
1. 一句話總結這段程式在做什麼
2. 用一個生活比喻說明核心邏輯
3. 逐段拆解關鍵步驟
4. 提醒一個初學者常踩的坑
```

AI 會自動建立 `.opencode/skills/explain-code/SKILL.md`。

#### 步驟 3：重新載入並用 `guess.py` 測試

先輸入 `/reload`（若選單已有可略過），然後在輸入框打 `@explain`，從選單選右邊標示 **skill** 的項目：

```text
@explain-code 請解說 guess.py
```

送出後畫面會顯示 `skill  explain-code`，代表 AI 已經讀了這份手冊。

---

### 範例 2（全域・個人 Skill）：自己動手寫「複習出題小老師」

這個 Skill 放在**全域目錄**，以後不管寫哪一科的作業都能叫它出題考你！

#### 步驟 1：在全域目錄建立資料夾與 `SKILL.md`

**建立前先確認**：若 `~/.config/opencode/skills/study-quiz/SKILL.md` 已存在，改用 `study-quiz-lab` 作為資料夾、name 與呼叫名稱，全程不覆蓋原檔。

在檔案總管（Mac Finder 按 `Cmd + Shift + .` 顯示隱藏資料夾、Windows 勾選「顯示隱藏的項目」）建立 `~/.config/opencode/skills/study-quiz` 資料夾，再用文字編輯器在裡面新增 **`SKILL.md`**，貼入以下內容並儲存：

````markdown
---
name: study-quiz
description: 根據指定的程式碼或筆記內容，出 3 題繁體中文選擇題幫助學生複習。當使用者想複習或自我測驗時使用。
---

# 複習出題小老師

## 步驟

1. 閱讀使用者指定的檔案或段落內容。
2. 設計 **3 題繁體中文單選題**（每題 A、B、C、D 四個選項），難度由淺入深。
3. **先不要直接公布答案**，請使用者回覆他的答案（例如 `1A 2C 3B`）。
4. 等使用者作答後，再逐題批改並用白話文解釋為什麼。

## 輸出格式

```text
### 第 1 題：...
A. ...
B. ...
C. ...
D. ...
```
````

#### 步驟 2：重新載入並用 `guess.py` 測試

> 如果還沒建立 `guess.py`，可以先請 AI 建一個：「`請幫我建立一個簡單的 Python 猜數字小遊戲 guess.py`」。

在 OpenCode 輸入 `/reload`，再用兩種方式試試看：

| 測試方式 | 輸入範例 | 預期結果 |
| :--- | :--- | :--- |
| **用 `@` 指定** | `@study-quiz 根據 guess.py 出題考我` | 畫面顯示 `skill  study-quiz`，並出 3 題選擇題等你作答 |
| **自然語言觸發** | `幫我針對 guess.py 出幾題測驗複習一下` | AI 判斷符合 `description`，自動載入 `study-quiz` 出題 |

> [!NOTE]
> OpenCode 的 Skill 不是斜線指令，`/study-quiz` 不會觸發它（要用 `@study-quiz` 或自然語言）。

---

### 自訂 Skill 的實際驗收：不只看它說「已載入」

1. 完成 explain-code 建立後，打開 `.opencode/skills/explain-code/SKILL.md`，確認第一行為 `---`，有 `name: explain-code`、明確 description，以及四個輸出要求。若 AI 存錯位置，先移到正確資料夾再 `/reload`。
2. 送出 `@explain-code 請解說 guess.py`。**驗收**：輸出有一句總結、生活比喻、逐段說明與一個常見坑；對照 guess.py，確實包含 1～100、最多 5 次、太大太小提示。
3. 要測試遊戲本身，請 AI 把猜測函式加上可測試的參數，或在一般終端機直接執行 `python3 guess.py` 並輸入 50、25、75 等數字。**驗收**：每次猜測都有提示，最多五次後結束；若非數字造成錯誤，記下此邊界問題再請 AI 改善。
4. study-quiz 建好後送出 `@study-quiz 根據 guess.py 出題考我`。**驗收**：恰有三題、各四個選項，先不公布答案。接著送出自己的答案（例如 `1A 2C 3B`，依實際題目作答），確認逐題批改與解釋。
5. 測試全域範圍：另建空資料夾並建立一份含「串列用中括號、字典用大括號」的 `notes.md`，在該資料夾啟動 opencode，使用 study-quiz 對 notes.md 出題；應能使用全域 Skill。局部的 explain-code 不應從原專案自動帶過去。

### 全域測試的建立步驟

用檔案總管建立 `~/terminal-ai-labs/opencode/05-global-check` 資料夾，再用文字編輯器在裡面建立 **`notes.md`**：

```markdown
# 複習筆記

串列用中括號，字典用大括號。
```

接著在一般終端機切換進去並啟動 `opencode`：

```bash
cd ~/terminal-ai-labs/opencode/05-global-check
opencode
```

在新對話送出 `@study-quiz 根據 notes.md 出三題測驗`，確認全域 Skill 可用。沒有讀過原專案的 guess.py 也能正常出題，這才是跨資料夾測試。答完後輸入 `/exit`，回到本章原資料夾繼續停用與清理。

上面的輸出格式只示範第一題排版；實際題目必須依檔案內容重新設計三題，不能直接複製範本固定題。

### 停用、恢復、刪除的完整操作

1. **暫時停用**：用檔案總管打開專案的 `.opencode/skills/explain-code/`（顯示隱藏資料夾），將 **`SKILL.md` 改名為 `SKILL.md.bak`**。
2. **確認已停用**：回到 opencode 輸入 `/reload`，再 `/skills`，確認 `explain-code` 不在可用清單。
3. **恢復啟用**：在檔案總管把檔名改回 **`SKILL.md`**，回到 opencode 再執行 `/reload`。

**驗收**：explain-code 重新出現且可呼叫。練完在對話框送出 `請只刪除本次練習建立的 .opencode/skills/explain-code 與全域的 ~/.config/opencode/skills/study-quiz，保留其他 Skill。`，依提示處理權限，再 `/reload`、`/skills` 確認這兩個名稱消失。建立全域 Skill 前就先確認同名路徑不存在；若原本已有，不要覆蓋或刪除它，請改用 study-quiz-lab 並同步更改 name 與呼叫名稱。

## 5. 看懂 `SKILL.md` 與資料夾結構

### 資料夾結構

Skill 資料夾裡還可以放參考資料或腳本，AI 只有在 `SKILL.md` 叫它看的時候才會讀：

```text
<skill-名稱>/
├── SKILL.md            ← 必要：設定欄位與操作步驟
├── references/         ← 選用：比較長的參考文件
│   └── 範例格式.md
└── scripts/            ← 選用：輔助腳本
    └── check.sh
```

### 開頭的設定欄位（Frontmatter）

`SKILL.md` 最上面兩條 `---` 之間的內容：

| 欄位 | 用途 | 寫法建議 |
| :--- | :--- | :--- |
| `name` | 顯示的名稱 | 小寫英文、數字與連字號，和資料夾名稱相同 |
| `description` | **最重要**。AI 靠它判斷要不要自動使用這個 Skill | 寫清楚「什麼時候用」和「會做什麼」 |
| `disable-model-invocation` | 設成 `true` 時，AI 不會自動使用，只有你用 `@` 才會觸發 | 用在有風險的工作，例如部署 |

> [!IMPORTANT]
> **沒有寫 `description`，AI 就不知道何時該自動使用這個 Skill**，只能由你自己用 `@` 呼叫。

### 取名規則與 `description` 寫法

- 名稱建議只用**小寫英文、數字與連字號**（如 `study-quiz`、`explain-code`），不要用大寫、底線或中文。
- `description` 避免只寫兩個字（如 `出題` ❌），要寫清楚時機與成果（如 `根據程式碼或筆記出 3 題繁體中文選擇題幫助複習。當使用者想自我測驗時使用。` ✅）。

---

## 6. 建立、停用與刪除總整理（區域 vs 全域）

| 操作 | 區域（專案 Skill） | 全域（個人 Skill） |
| :--- | :--- | :--- |
| **查看已載入** | 在對話框輸入 `/skills` | 在對話框輸入 `/skills` |
| **建立** | 用檔案總管建立 `.opencode/skills/<名稱>` 資料夾，<br>再用編輯器新增 `SKILL.md` | 用檔案總管建立 `~/.config/opencode/skills/<名稱>` 資料夾，<br>再用編輯器新增 `SKILL.md` |
| **套用變更** | `/reload` | `/reload` |
| **暫時停用** | 用檔案總管把 `SKILL.md` 改名為 `SKILL.md.bak`<br>再輸入 `/reload` | 用檔案總管把 `SKILL.md` 改名為 `SKILL.md.bak`<br>再輸入 `/reload` |
| **徹底刪除（檔案總管）** | 用檔案總管刪除 `.opencode/skills/<名稱>` 資料夾<br>再輸入 `/reload` | 用檔案總管刪除 `~/.config/opencode/skills/<名稱>` 資料夾<br>再輸入 `/reload` |
| **徹底刪除（免打指令・叫 AI 刪）** | 對 AI 說：`請幫我刪除這個專案的 <名稱> skill`<br>再輸入 `/reload` | 對 AI 說：`請幫我刪除全域的 <名稱> skill`<br>再輸入 `/reload` |
| **分享給同學** | Commit `.opencode/skills/` 進 Git | 把該資料夾壓縮或複製給對方 |

> [!TIP]
> 也可以直接打開檔案總管 / Mac Finder（按 `Cmd + Shift + .` 顯示隱藏資料夾），把對應的 `<名稱>` 資料夾拖進垃圾桶，再輸入 `/reload` 與 `/skills` 確認。

### 限制 AI 使用哪些 Skill（進階）

如果不想刪除外部 Skill，只想在某個專案暫時禁止或要求先詢問，可以在 `opencode.json` 用權限規則控制（詳細寫法見 [08 權限設定](08-permissions.md)）：

```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "permissions": [
    // 所有 skill 都要先問我
    { "action": "skill", "resource": "*", "effect": "ask" },
    // 這個可以直接用
    { "action": "skill", "resource": "study-quiz", "effect": "allow" },
    // internal- 開頭的完全禁止
    { "action": "skill", "resource": "internal-*", "effect": "deny" }
  ]
}
```

---

### Skill 權限的實際驗收

先保留 study-quiz，不要急著執行前面的刪除步驟。合併上面的 permissions 後 `/reload`，送出 `@study-quiz 根據 guess.py 出題`，應可直接載入。要測 deny，先把 study-quiz 的 effect 暫時改為 deny（放在規則陣列最後），重載後開新對話，再用相同提示詞：應拒絕載入 Skill，不能把 AI 憑自己的能力出題當成 Skill 已成功。將該規則還原 allow 後再測一次，最後還原本次權限變更。

`internal-*` 是命名規則示意；沒有建立同名 Skill 就不用假裝測過它。要完整測試，可複製 study-quiz 到 `.opencode/skills/internal-quiz/`，將 frontmatter name 改為 internal-quiz，重載後用 `@internal-quiz` 呼叫，應被拒絕。練完只移除本題複本與新增規則。

## 7. Skill 沒有作用？

| 現象 | 先檢查 |
| :--- | :--- |
| `/skills` 看不到 | 檔名是不是全大寫的 `SKILL.md`？資料夾放對位置了嗎？再輸入 `/reload` 試試 |
| 看得到，但 AI 不會自動用 | `description` 寫得夠清楚嗎？有沒有設定 `disable-model-invocation`？ |
| 用 `@` 找不到 | 選單裡要選標示 **skill** 的項目，不要選到同名的檔案 |
| AI 拒絕使用 | `opencode.json` 的權限是不是設成 `deny` 了？ |
| 內容不是你剛寫的版本 | 其他位置有沒有同名的 Skill？區域（`.opencode/skills/`）會蓋過全域與 `.claude/skills/` |

---

## 8. 課堂動手練習（10 分鐘完成）

1. **建立一個區域 Skill**：用第 4 節的「範例 1」請 AI 建立 `explain-code`，輸入 `/reload` 後，用 `@explain-code` 解說專案裡的任一個檔案。
2. **建立一個全域 Skill**：用第 4 節的「範例 2」手動建立 `~/.config/opencode/skills/study-quiz/SKILL.md`，輸入 `/reload` 後，用 `@study-quiz` 考自己 3 題。
3. **測試自動觸發**：不用 `@`，改說「幫我針對這份程式出幾題測驗複習一下」，確認畫面出現 `skill  study-quiz`。
4. **體驗刪除流程**：請 AI 幫忙刪除剛建立的 `explain-code`（「`請幫我刪除這個專案的 explain-code skill`」），再輸入 `/reload` 和 `/skills` 確認它已消失。

---

[← 04 環境配置](04-config.md)　｜　[章節首頁](./README.md)　｜　下一站：[06 AGENTS.md 專案規則 →](06-agents-md.md)
