# 05　Skill 配置

> ★★ 進階　｜　[← 04 環境配置](04-config.md)　｜　[章節首頁](./README.md)　｜　下一站：[06 專案規範與規則 →](06-agents-md.md)

**這一站你會學到**：Skill 的「區域 vs 全域」差異、如何安裝**外部 Skill**、如何從零建立**自訂 Skill**，以及怎麼測試、停用與刪除 Skill。

![Skill 的運作方式](assets/skill-flow.svg)

> [!TIP]
> **還沒學過 Rules、Skill、MCP、Hook 的分工？** 這四項幾乎是現代所有 AI Harness 的共同語言。建議先看 [Rules、Skill、MCP、Hook 共通觀念](../harness-extend/README.md) 與 [第 03 章：Skill 技能](../harness-extend/03-skills/README.md)，先用寫 Markdown 講義的範例搞懂什麼該放進 Skill，再回來照這站學 `agy` 的檔案結構與指令操作。

---

## 開始前：建立本節練習資料夾

先完成[課堂練習準備](../practice/README.md)的工具確認與教材下載，再在**一般終端機**逐行執行：

```bash
python3 ~/terminal-ai-course/practice/prepare.py ~/terminal-ai-labs/agy/05
cd ~/terminal-ai-labs/agy/05
agy
```

看到目的資料夾已存在時，直接 `cd` 進去接續；要重做則把路徑最後一段改成 `05-retry`。本節的程式、筆記與初始 Git commit 都已準備好。

---

## 1. Skill 是什麼？

**Skill 就像交給 AI 的一份工作手冊。** 你把某件事的做法寫下來，之後 AI 遇到這件事就會翻開手冊照做，你不用每次重新交代。

| | `AGENTS.md`（規則） | Skill（工作手冊） |
| :--- | :--- | :--- |
| **何時載入** | 每次對話都載入 | 用到時才載入 |
| **適合內容** | 永遠要遵守的規矩 | 特定工作的步驟 |
| **例子** | 一律用繁體中文回覆 | 幫我出複習測驗、檢查作業有沒有漏交 |

> [!TIP]
> 同一件事交代 AI 超過兩次，就值得做成 Skill。

---

## 2. 區域（專案） vs 全域（個人）

Skill 可以放在**專案資料夾（區域）**，也可以放在**電腦個人目錄（全域）**，另外還有從市集安裝的**外部外掛（Plugin）**：

| 類型 | 存放路徑 | 適用範圍 | 適合放什麼 | 優先順序 |
| :--- | :--- | :--- | :--- | :---: |
| **區域（專案）** | `<專案根目錄>/.agents/skills/<名稱>/` | **只有這個專案**（可 commit 進 Git 分享給組員） | 專案專用的檢查流程、部署步驟、團隊規範 | 1（最高，會覆蓋同名全域 Skill） |
| **全域（個人）** | `~/.gemini/config/skills/<名稱>/` | **你電腦上的所有專案** | 個人習慣用的工具（出題複習、筆記整理、程式解說） | 2 |
| **外部外掛（Plugin）** | `~/.gemini/config/plugins/<外掛名稱>/skills/` | **所有專案**（透過 `/plugin` 或 `agy plugin` 安裝） | 官方或社群打包好的專業能力（如前端、Firebase、瀏覽器除錯） | 3 |

> [!NOTE]
> - 專案資料夾名稱是 `.agents`，有 **s**，而且前面有一個點（Finder 預設看不到）。
> - 如果區域和全域有**同名的 Skill**，AI 會優先使用**區域（專案）**的版本。

---

## 3. 使用「外部 Skill」的兩種方式

別人寫好的 Skill 不用自己重寫，常見有兩種取得方式：

### 方式 A：透過官方／社群市集安裝 Plugin（推薦）

**Plugin（外掛）** 是把「Skills + MCP 工具 + 規則」打包在一起的擴充套件包，安裝後裡面的 Skill 會自動載入。

```text
# 在 agy 對話框開啟外掛市集與管理面板
/plugin
```

也可以直接在終端機管理（以安裝官方外掛為例）：

```bash
# 1. 安裝外掛
agy plugin install modern-web-guidance-plugin

# 2. 查看已安裝的外掛
agy plugin list

# 3. 暫時停用 / 重新啟用
agy plugin disable modern-web-guidance-plugin
agy plugin enable modern-web-guidance-plugin

# 4. 刪除（解除安裝）外掛
agy plugin uninstall modern-web-guidance-plugin
```

**外掛實作前先確認**：在一般終端機執行 `node --version` 與 `npx --version`，須已安裝 Node.js 且可連網。先安裝、查看清單，再做下方試用；暫停、重新啟用與解除安裝留到試用結束後，避免先解除安裝才找不到 Skill。

#### 動手實作：試用 `modern-web-guidance-plugin`

這個外掛能讓 AI 在寫網頁（HTML / CSS / JS）前，先查詢最新的現代網頁標準，避免寫出過時的寫法。安裝完成後照著以下步驟試用：

1. **確認 Skill 已載入**：開啟 `agy`，在對話框輸入 `/skills`，應該會看到 `modern-web-guidance`。
2. **實際下指令測試**（在對話框輸入）：
   ```text
   請用現代網頁標準幫我做一個確認刪除的彈跳視窗（demo.html），點背景空白處就能關閉，並支援深色模式。
   ```
3. **觀察外掛運作**：
   - AI 會自動觸發 `modern-web-guidance` Skill，先執行 `npx -y modern-web-guidance@latest search ...` 與 `retrieve ...` 查詢最新規範。
   - 產出使用原生 `<dialog>` 與現代 CSS 寫法的 `demo.html`。
   - 回覆最後還會附上一個 **`### Modern Web Guidance`** 小節，列出它參考了哪些規範項目。
4. **課後清理（選用）**：測試完可刪除 `demo.html`；如果想練習移除外掛，執行 `agy plugin uninstall modern-web-guidance-plugin` 即可。

**網頁成果驗收**：在本章資料夾的一般終端機執行 `python3 -m http.server 8765 --bind 127.0.0.1`，瀏覽器開啟 `http://127.0.0.1:8765/demo.html`。實際點擊開啟彈窗、點背景關閉，再按 Esc 測試關閉，切換系統深色模式確認可讀。頁面若沒有開啟按鈕，先請 AI 補上再驗收。關閉彈窗只驗證介面，不會真的刪除檔案。完成後回伺服器終端機按 Ctrl+C，才練習停用與解除安裝外掛。

### 方式 B：從 GitHub 或同學分享取得單一 Skill

如果網路上或同學分享了一個 Skill 資料夾（裡面有 `SKILL.md`），只要把整個資料夾放進對應目錄即可：

- **只給這個專案用（區域）**：放到 `<專案>/.agents/skills/<skill-名稱>/`
- **所有專案都要用（全域）**：放到 `~/.gemini/config/skills/<skill-名稱>/`

#### 動手實作：從 GitHub 安裝非程式類 Skill（以製作簡報 `pptx` 為例）

[anthropics/skills](https://github.com/anthropics/skills) 是官方開源的 Skill 寶庫，裡面有很多**非寫程式**的實用 Skill（如製作簡報 `pptx`、Word 文件 `docx`、PDF 處理 `pdf`）。

1. **下載並放到專案（區域）目錄**：
   先在一般終端機將範例庫下載到暫存資料夾：
   ```bash
   task_skill_source=$(mktemp -d)
   git clone --depth 1 https://github.com/anthropics/skills.git "$task_skill_source"
   echo "$task_skill_source"
   ```
   接著打開檔案總管前往印出的路徑（Mac Finder 按 `Cmd + Shift + G` 貼上路徑），將裡面的 `skills/pptx` 資料夾複製到專案的 `.agents/skills/pptx`（若看不到 `.agents/`，Mac 按 `Cmd + Shift + .`、Windows 勾選「顯示隱藏的項目」；或用編輯器建立 `.agents/skills` 資料夾）。
   > 想改成**全域**（所有專案都能用），放到 `~/.gemini/config/skills/pptx` 即可。

2. **檢查並載入**：打開 `.agents/skills/pptx/SKILL.md` 確認內容安全後，在 `agy` 輸入 `/skills reload`（再用 `/skills` 確認看到 `pptx`）。

3. **實際試用（非程式任務）**：
   ```text
   /pptx 請幫我製作一份 5 頁的簡報（intro.pptx），主題是「AI 協作開發入門」，大綱如下：
   第 1 頁（封面）：標題「AI 協作開發入門」、副標題「用終端機與 AI 一起寫程式」
   第 2 頁：什麼是 AI Coding Agent？（一句話定義＋三個常見用途）
   第 3 頁：傳統寫程式 vs AI 協作的差別（對照表）
   第 4 頁：新手必學的三個好習慣（說清楚需求、分小步測試、自己看過程式碼）
   第 5 頁（總結）：今天就能開始的第一步與 Q&A
   ```

**製作前補齊依賴**：這個外部 Skill 可能依賴 Node.js、Python 套件與簡報渲染工具。先在對話框送出：

   ```text
   請先讀取 .agents/skills/pptx/SKILL.md 與其提到的依賴說明，列出本機缺少的工具，並依手冊提供安裝指令。請先完成環境確認，再做五頁簡報；不能只回傳大綱或 Markdown 冒充 PPTX。
   ```

   依清單完成安裝後再送出五頁任務。**驗收**：在檔案總管找到實際的 intro.pptx，用 PowerPoint、Keynote 或 LibreOffice 開啟，確認恰有 5 頁且對應指定主題，文字沒有溢出、圖片沒有遺失。若沒有可開啟 PPTX 的軟體，先安裝其中一種，不能只用檔案存在判定通過。讓 AI 依 Skill 的渲染／檢查步驟確認成品，若依賴無法安裝則明確記錄哪一步未完成。

   上面的暫存來源可保留作比對；練完用檔案總管移除本次 mktemp 產生的來源資料夾即可。重做時先確認專案沒有同名 pptx Skill，避免複製成巢狀資料夾。

4. **不想用了怎麼刪**：
   打開檔案總管（顯示隱藏資料夾）將 `.agents/skills/pptx` 資料夾移到垃圾桶，回到 `agy` 輸入 `/skills reload` 就移除了。

> [!CAUTION]
> Skill 可以包含腳本或操作指示。使用來路不明的外部 Skill 前，**請先打開 `SKILL.md` 看過內容**，確認沒有危險指令再載入。

---

## 4. 自訂 Skill：兩個學生可直接動手做的範例

以下兩個範例不需要複雜專案環境，**任何程式碼或筆記資料夾都能立刻測試**。

### 範例 1（區域・專案 Skill）：用一句話請 AI 建立「程式碼白話解說員」

適合放在課堂專案的 `.agents/skills/`，組員 pull 下來就能一起用。

#### 步驟 1：先請 AI 生一段測試用的程式碼

如果目前資料夾是空的，先在 `agy` 對話框請 AI 建立一個小程式來當練習素材：

```text
請幫我建立一個簡單的 Python 猜數字小遊戲 guess.py，功能包含 1 到 100 隨機取數、最多猜 5 次、每次提示太大或太小。
```

#### 步驟 2：請 AI 建立 Skill

接著在 `agy` 對話框輸入：

```text
請幫我在這個專案建立一個 skill，名稱叫 explain-code，
用途是用初學者聽得懂的繁體中文解說指定程式碼，必須包含：
1. 一句話總結這段程式在做什麼
2. 用一個生活比喻說明核心邏輯
3. 逐段拆解關鍵步驟
4. 提醒一個初學者常踩的坑
```

AI 會自動建立 `.agents/skills/explain-code/SKILL.md`。接著重新載入並測試：

```text
/skills reload
```

#### 步驟 3：拿剛建立的 `guess.py` 來測試

```text
/explain-code 請解說 guess.py
```

---

### 範例 2（全域・個人 Skill）：自己動手寫「複習出題小老師」

這個 Skill 放在**全域目錄**，以後不管寫哪一科的作業都能叫它出題考你！

#### 步驟 1：在全域目錄建立資料夾與 `SKILL.md`

**建立前先確認**：若 `~/.gemini/config/skills/study-quiz/SKILL.md` 已存在，改用 `study-quiz-lab` 作為資料夾、name 與呼叫名稱，全程不覆蓋原檔。

在檔案總管（Mac Finder 按 `Cmd + Shift + .` 顯示隱藏資料夾、Windows 勾選「顯示隱藏的項目」）建立 `~/.gemini/config/skills/study-quiz` 資料夾，再用文字編輯器在裡面新增 **`SKILL.md`**，貼入以下內容並儲存：

````markdown
---
name: study-quiz
description: 根據指定的程式碼或筆記內容，出 3 題繁體中文選擇題幫助學生複習。當使用者想複習、自我測驗或輸入 /study-quiz 時使用。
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

```text
/skills reload
```

用兩種方式試試看：

| 測試方式 | 輸入範例 | 預期結果 |
| :--- | :--- | :--- |
| **手動斜線呼叫** | `/study-quiz 根據 guess.py 出題考我` | 出現 3 題選擇題，等你作答 |
| **自然語言觸發** | `幫我針對 guess.py 出幾題測驗複習一下` | AI 自動載入 `study-quiz` 並出題 |

---

### 自訂 Skill 的實際驗收：不只看它說「已載入」

1. 完成 explain-code 建立後，打開 `.agents/skills/explain-code/SKILL.md`，確認第一行為 `---`，有 `name: explain-code`、明確 description，以及四個輸出要求。若 AI 存錯位置，先移到正確資料夾再 `/skills reload`。
2. 送出 `/explain-code 請解說 guess.py`。**驗收**：輸出有一句總結、生活比喻、逐段說明與一個常見坑；對照 guess.py，確實包含 1～100、最多 5 次、太大太小提示。
3. 要測試遊戲本身，請 AI 把猜測函式加上可測試的參數，或在一般終端機直接執行 `python3 guess.py` 並輸入 50、25、75 等數字。**驗收**：每次猜測都有提示，最多五次後結束；若非數字造成錯誤，記下此邊界問題再請 AI 改善。
4. study-quiz 建好後送出 `/study-quiz 根據 guess.py 出題考我`。**驗收**：恰有三題、各四個選項，先不公布答案。接著送出自己的答案（例如 `1A 2C 3B`，依實際題目作答），確認逐題批改與解釋。
5. 測試全域範圍：另建空資料夾並建立一份含「串列用中括號、字典用大括號」的 `notes.md`，在該資料夾啟動 agy，使用 study-quiz 對 notes.md 出題；應能使用全域 Skill。局部的 explain-code 不應從原專案自動帶過去。

### 全域測試的建立步驟

用檔案總管建立 `~/terminal-ai-labs/agy/05-global-check` 資料夾，再用文字編輯器在裡面建立 **`notes.md`**：

```markdown
# 複習筆記

串列用中括號，字典用大括號。
```

接著在一般終端機切換進去並啟動 `agy`：

```bash
cd ~/terminal-ai-labs/agy/05-global-check
agy
```

在新對話送出 `/study-quiz 根據 notes.md 出三題測驗`，確認全域 Skill 可用。沒有讀過原專案的 guess.py 也能正常出題，這才是跨資料夾測試。答完後輸入 `/exit`，回到本章原資料夾繼續停用與清理。

上面的輸出格式只示範第一題排版；實際題目必須依檔案內容重新設計三題，不能直接複製範本固定題。

### 停用、恢復、刪除的完整操作

1. **暫時停用**：用檔案總管打開專案的 `.agents/skills/explain-code/`（顯示隱藏資料夾），將 **`SKILL.md` 改名為 `SKILL.md.bak`**。
2. **確認已停用**：回到 `agy` 輸入 `/skills reload`，再 `/skills`，確認 `explain-code` 不在可用清單。
3. **恢復啟用**：在檔案總管把檔名改回 **`SKILL.md`**，回到 `agy` 再執行 `/skills reload`。

**驗收**：explain-code 重新出現且可呼叫。練完在對話框送出 `請只刪除本次練習建立的 .agents/skills/explain-code 與全域的 ~/.gemini/config/skills/study-quiz，保留其他 Skill。`，依提示處理權限，再 `/skills reload`、`/skills` 確認這兩個名稱消失。建立全域 Skill 前就先確認同名路徑不存在；若原本已有，不要覆蓋或刪除它，請改用 study-quiz-lab 並同步更改 name 與呼叫名稱。

## 5. 看懂 `SKILL.md` 結構

### 資料夾結構

```text
<skill-名稱>/
├── SKILL.md       # 必要：設定欄位與操作步驟
├── scripts/       # 選用：輔助腳本
├── examples/      # 選用：參考範例
├── resources/     # 選用：範本或資料檔
└── references/    # 選用：比較長的參考文件
```

大多數自訂 Skill 只需要一個 `SKILL.md`。

### 開頭的設定欄位（Frontmatter）

`SKILL.md` 最上面兩條 `---` 之間的內容：

| 欄位 | 必填 | 說明 |
| :--- | :---: | :--- |
| `name` | ✅ | Skill 名稱，小寫英文＋連字號（例如 `study-quiz`），也是 `/` 後面的指令名稱 |
| `description` | ✅ | **最重要的欄位**：寫清楚「做什麼」和「什麼時候用」 |
| `disable-slash-command` | | 設為 `true` 時不會出現在 `/` 選單，但 AI 仍可自動觸發 |

### `description` 決定 AI 會不會自動用它

AI 平常只看得到每個 Skill 的 `name` 和 `description`，寫太短就不會被觸發：

| | 範例 | 原因 |
| :---: | :--- | :--- |
| ❌ | `出題` | 太模糊，AI 不知道要出什麼題、何時用 |
| ✅ | `根據程式碼或筆記出 3 題繁體中文選擇題幫助複習。當使用者想自我測驗時使用。` | 清楚說明功能與觸發時機 |

---

## 6. 建立、停用與刪除總整理（區域 vs 全域）

| 操作 | 區域（專案 Skill） | 全域（個人 Skill） | 外部外掛（Plugin） |
| :--- | :--- | :--- | :--- |
| **查看已載入** | 在對話框輸入 `/skills` | 在對話框輸入 `/skills` | `agy plugin list` 或 `/plugin` |
| **建立** | 用檔案總管建立 `.agents/skills/<名稱>` 資料夾，<br>再用編輯器新增 `SKILL.md` | 用檔案總管建立 `~/.gemini/config/skills/<名稱>` 資料夾，<br>再用編輯器新增 `SKILL.md` | `/plugin` 或<br>`agy plugin install <名稱>` |
| **套用變更** | `/skills reload` | `/skills reload` | 安裝後自動生效 |
| **暫時停用** | 用檔案總管把 `SKILL.md` 改名為 `SKILL.md.bak`<br>再輸入 `/skills reload` | 用檔案總管把 `SKILL.md` 改名為 `SKILL.md.bak`<br>再輸入 `/skills reload` | `agy plugin disable <名稱>` |
| **徹底刪除（檔案總管）** | 用檔案總管刪除 `.agents/skills/<名稱>` 資料夾<br>再輸入 `/skills reload` | 用檔案總管刪除 `~/.gemini/config/skills/<名稱>` 資料夾<br>再輸入 `/skills reload` | `agy plugin uninstall <名稱>`<br>或透過 `/plugin` 解除安裝 |
| **徹底刪除（免打指令・叫 AI 刪）** | 對 AI 說：`請幫我刪除這個專案的 <名稱> skill`<br>再輸入 `/skills reload` | 對 AI 說：`請幫我刪除全域的 <名稱> skill`<br>再輸入 `/skills reload` | 輸入 `/plugin` 從管理面板移除 |
| **分享給同學** | Commit `.agents/skills/` 進 Git | 把該資料夾壓縮或複製給對方 | 請對方執行相同的 `install` 指令 |

> [!TIP]
> 也可以直接打開檔案總管 / Mac Finder（按 `Cmd + Shift + .` 顯示隱藏資料夾），把對應的 `<名稱>` 資料夾拖進垃圾桶，再輸入 `/skills reload`。

---

## 7. 好 Skill 的四個原則

1. **一個 Skill 只做一件事**：「程式碼解說」和「自動部署」請分開。
2. **主檔保持精簡**：長篇參考資料放進 `references/`，AI 需要時才會去讀。
3. **寫出輸出格式或驗證方式**：告訴 AI 怎麼算做對（例如「先不要公布答案」、「執行 `npm test` 確認全部通過」）。
4. **不寫 AI 已經會的廢話**：只寫你的專屬流程與規則，「要寫乾淨的程式碼」這種話不用寫。

---

## 8. 常見問題

| 狀況 | 檢查方向 |
| :--- | :--- |
| 輸入 `/` 加名稱卻找不到 | 輸入 `/skills reload`，或確認路徑是 `.agents/skills/<名稱>/SKILL.md`（區域）或 `~/.gemini/config/skills/<名稱>/SKILL.md`（全域） |
| 還是找不到 | 確認資料夾是 `.agents`（有 s），檔名是全大寫 `SKILL.md` |
| Skill 載入失敗 | 確認 `SKILL.md` 第一行就是 `---`，且 `name` 與 `description` 都有填寫 |
| AI 沒有自動觸發 | 把 `description` 寫得更具體，或直接用 `/<skill-名稱>` 呼叫 |
| 區域和全域同時有同名 Skill | 區域（專案）會優先覆蓋全域；想用全域版請改名或刪除區域版 |

---

## 9. 課堂動手練習（10 分鐘完成）

1. **建立一個區域 Skill**：用第 4 節的「範例 1」請 AI 建立 `explain-code`，輸入 `/skills reload` 後，找一段專案裡的程式碼試用 `/explain-code`。
2. **建立一個全域 Skill**：用第 4 節的「範例 2」手動建立 `~/.gemini/config/skills/study-quiz/SKILL.md`，重載後用 `/study-quiz` 考自己 3 題。
3. **體驗刪除流程**：請 AI 幫忙刪除剛建立的 `explain-code`（「`請幫我刪除這個專案的 explain-code skill`」），再輸入 `/skills reload` 和 `/skills` 確認它已消失。
4. **探索外部 Skill**：輸入 `/plugin` 逛逛官方外掛市集，看看有哪些現成的工具包可以用。

---

[← 04 環境配置](04-config.md)　｜　[章節首頁](./README.md)　｜　下一站：[06 專案規範與規則 →](06-agents-md.md)

延伸實作｜[用 Rules 或自訂 Skill 讓 agy 指揮 OpenCode，切換上課資料夾並驗收 SDD 成果](../herdr/07-sdd-workflow/README.md)
