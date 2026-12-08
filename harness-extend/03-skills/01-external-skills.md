# 3-1　先體驗外部 Skill：安裝、檢查、實測與移除

> 📍 第 03 章：Skill 技能（第 1 / 3 頁：外部 Skill 體驗篇）

**這一頁你會學到**：先不急著背名詞，直接從 GitHub 安裝 **2 個高人氣、效果肉眼可見的外部 Skill**（`frontend-design` 與 `theme-factory`），接著檢查它們是不是真的裝進專案裡、開新 Session 實測它們怎麼做出課程網頁並一鍵換膚，最後練習乾淨移除並驗收。體驗完這一輪後，下一頁再來拆解 Skill 背後為什麼這麼好用。

| 項目 | 說明 |
| :--- | :--- |
| 🧰 需要工具 | `agy` 或 `opencode`（擇一）、檔案總管、文字編輯器、瀏覽器；Node.js（含 `npx`，僅方式 A 指令安裝時需要） |
| 📚 先讀過 | [第 01 章：先看全貌](../01-overview/README.md) 或 [第 02 章：Rules 規則](../02-rules/README.md) |

| 步驟 | 你會親手做什麼 | 體驗到的重點 |
| :---: | :--- | :--- |
| **步驟 1** | 準備練習資料夾並檢查外部來源安全 | 引入任何外部 Skill 前先看過內容與來源 |
| **步驟 2** | 從 `anthropics/skills` 安裝 `frontend-design` 與 `theme-factory` | 體驗指令、手動複製、請 AI 幫忙三種裝法 |
| **步驟 3** | 用面板、終端機與 Prompt 檢查是否安裝成功 | 看出只有 `SKILL.md` 與附帶 `themes/` 主題庫的結構差異 |
| **步驟 4** | 開新 Session 實測做網頁與一鍵換膚 | 前後兩份 HTML 並排對比，直接看見 Skill 帶來的差異 |
| **步驟 5** | 移除 2 個外部 Skill 並驗收清單 | 學會乾淨退場，把資料夾留給 3-3 自訂實作 |

![外部 Skill 安全檢查、安裝、檢查、實測與移除五步驟流程圖](../assets/external-skill-flow.svg)

---

## 1. 準備練習資料夾與安全確認

先用**檔案總管**建立練習資料夾 `~/terminal-ai-labs/handout/03`（後面 3-3 自己動手作時也會沿用同一個資料夾）。

我們這裡選用 Anthropic 官方 GitHub 倉庫 [`anthropics/skills`](https://github.com/anthropics/skills) 裡兩個**免額外程式環境、實測前後視覺差異立刻看得見**的外部 Skill：

1. **`frontend-design`**：前端介面設計指南，結構很單純（核心只有一份 `SKILL.md`），專門避免 AI 做出千篇一律的制式模板，會主動雕琢版面、字體層次與視覺識別。
2. **`theme-factory`**：主題配色與字體工廠，除了 `SKILL.md` 與主題預覽檔 `theme-showcase.pdf` 外，還附帶一個 **`themes/` 資料夾（內含 10 套完整的主題配色與字體設定檔**，如 `ocean-depths.md`、`sunset-boulevard.md`、`midnight-galaxy.md`、`botanical-garden.md` 等），可替網頁或簡報一鍵換膚。

> [!CAUTION]
> **外部 Skill 安裝前一定要先看過內容**：Skill 裡可以寫操作指示，甚至夾帶腳本檔案。動手安裝前，請先在瀏覽器點開 [`frontend-design`](https://github.com/anthropics/skills/tree/main/skills/frontend-design) 與 [`theme-factory`](https://github.com/anthropics/skills/tree/main/skills/theme-factory)，確認它們來自官方倉庫，打開各自的 `SKILL.md` 瀏覽一遍，確定只有文字設計指南與主題設定檔、沒有可疑的系統指令再安裝。

---

## 2. 安裝 2 個外部 Skill（三種方式任選一種）

不管用哪一種方式，專案層的 Skill 都會放進 `.agents/skills/` 底下，**`agy` 和 `OpenCode` 都能共用**。下面三種裝法任選一種即可：

### 方式 A：用終端機指令安裝（`npx skills`，需已安裝 Node.js）

在**一般終端機**切換進 `03/` 資料夾後依序執行：

```bash
cd ~/terminal-ai-labs/handout/03

# 先預覽這個 GitHub 倉庫裡有哪些 Skill（只查看，不會先安裝）
npx -y skills add anthropics/skills --list

# 安裝第 1 個外部 Skill：frontend-design 到目前專案（.agents/skills/frontend-design/）
npx -y skills add anthropics/skills --skill frontend-design -y

# 安裝第 2 個外部 Skill：theme-factory 到目前專案（.agents/skills/theme-factory/）
npx -y skills add anthropics/skills --skill theme-factory -y
```

如果想把這兩個外部 Skill 裝到**全域**讓所有專案都用得到，在安裝指令最後加上 `-g` 即可。

### 方式 B：手動從 GitHub 下載複製（不需 Node.js）

在一般終端機把倉庫淺複製到暫存資料夾（或直接在 GitHub 網頁下載兩個資料夾的內容）：

```bash
tmp_dir=$(mktemp -d)
git clone --depth 1 https://github.com/anthropics/skills.git "$tmp_dir"
echo "$tmp_dir"
```

用**檔案總管**前往印出的暫存路徑（Mac Finder 按 `Cmd + Shift + G` 貼上路徑），把 `skills/frontend-design` 與 `skills/theme-factory` 這兩個資料夾複製到 `03/.agents/skills/` 底下。

> [!TIP]
> 在檔案總管看不到 `.agents` 開頭的隱藏資料夾時，Mac Finder 按 `Cmd + Shift + .`，Windows 檔案總管請在檢視選項勾選「顯示隱藏的項目」。複製完成後就可以把暫存資料夾刪掉。

### 方式 C：用 Prompt 請 AI 幫忙安裝

在 `~/terminal-ai-labs/handout/03` 啟動 `agy` 或 `opencode`，直接送出這段請求：

```text
請幫我從 GitHub 倉庫 anthropics/skills 取得 frontend-design 與 theme-factory 這兩個 Skill，安裝到目前專案的 .agents/skills/ 底下。
要求：
1. 安裝前先檢查兩個 Skill 的 SKILL.md，各自用兩句話摘要用途，並確認裡面有沒有需要執行的外部腳本。
2. 確認安全後，分別放到 .agents/skills/frontend-design/ 與 .agents/skills/theme-factory/，保留完整資料夾內容（包含 themes/ 主題檔）。
```

---

## 3. 檢查是否安裝成功（三種做法）

裝好之後，用下面三種方法確認兩個 Skill 都已經就位：

### 1. 對話內面板檢查

先在對話框執行重新載入（`agy` 輸入 `/skills reload`；`OpenCode` 輸入 `/reload`），接著輸入 `/skills`。你應該能在清單裡同時看到 **`frontend-design`** 與 **`theme-factory`**。

### 2. 終端機與資料夾檢查

在一般終端機執行（位在 `~/terminal-ai-labs/handout/03`）：

```bash
# 查看透過 npx skills 管理的專案 Skill（加上 -g 可查全域）
npx -y skills list

# 查看專案資料夾裡實際的 Skill 結構
ls -la .agents/skills
ls -la .agents/skills/frontend-design .agents/skills/theme-factory
ls .agents/skills/theme-factory/themes
```

停下來看一下兩個資料夾的差別：

| Skill 名稱 | 資料夾裡有什麼 | 先留意的現象 |
| :--- | :--- | :--- |
| **`frontend-design`** | `SKILL.md`、`LICENSE.txt` | 所有設計原則都寫在主檔 `SKILL.md` 裡 |
| **`theme-factory`** | `SKILL.md`、`LICENSE.txt`、`theme-showcase.pdf`、`themes/`（10 套主題檔） | 10 套色票與字體規格沒有塞進 `SKILL.md`，而是拆進 `themes/` 資料夾 |

### 3. 用 Prompt 請 AI 盤點

你也可以直接在對話框送出：

```text
請幫我檢查目前專案 .agents/skills/ 與全域目錄裡總共裝了哪些 Skill，用表格列出名稱、存放位置（專案或全域）、裡面有哪些檔案或子資料夾，以及一句話用途。
```

---

## 4. 實測這 2 個外部 Skill

為了讓 AI 乾淨讀進最新清單，**每次實測前都輸入 `/clear` 開新 Session**，並直接用瀏覽器打開產出的 HTML 檔案，親眼比較差別。

### 實測 1：測試 `frontend-design`（製作高質感單檔課程首頁）

先輸入 `/clear` 開新 Session，再送出：

```text
請幫我製作一個單檔 HTML 課程介紹首頁 course-intro.html，主題是「終端機 AI 開發入門工作坊」，包含主視覺區塊、三個學習階段與常見問題。請注重整體視覺設計、字體層次與版面留白，做出有設計感的風格，不要用千篇一律的制式模板。
```

**預期看到**：

1. 畫面顯示 AI 自動載入了 **`frontend-design`** Skill。
2. 專案根目錄產生 `course-intro.html`。在檔案總管雙擊打開它（或在一般終端機用 Mac `open course-intro.html`／Windows `start course-intro.html`），可以看到排版、字體比例、視覺節奏明顯比一般隨口生成的網頁更有設計感。

### 實測 2：測試 `theme-factory`（一鍵套用專業主題換膚）

再輸入 `/clear` 開新 Session，送出換膚請求（刻意不提供任何色碼）：

```text
請幫我把 course-intro.html 套用 Ocean Depths 主題的配色與字體風格，另存成 course-intro-ocean.html，保留原本的文字與版面結構。
```

**預期看到**：

1. 畫面顯示 AI 自動載入了 **`theme-factory`** Skill。
2. 接著畫面出現 AI **只讀取 `.agents/skills/theme-factory/themes/ocean-depths.md`** 的紀錄，其餘 9 套主題檔（如 `sunset-boulevard.md`、`midnight-galaxy.md`）完全沒有去翻開。
3. 在瀏覽器把 `course-intro.html` 和 `course-intro-ocean.html` **並排打開**：整份網頁立刻換成深海藍（`#1a2332`）、青綠（`#2d8b8b`）、海沫綠（`#a8dadc`）與米白（`#f1faee`）的統一視覺主題！

> [!TIP]
> **先體會一個現象（也可以再試其他主題）**：想玩看看其他風格的話，還可以請 AI 套用 `Sunset Boulevard` 或 `Midnight Galaxy` 另存新檔對照。重點在於——你完全沒給色碼，AI 卻能精準抓出 `Ocean Depths` 的四個配色，而且 10 套主題檔裡**只翻開了你點名的那 1 份**。下一頁 [3-2 觀念篇](02-concepts.md) 就會帶你看懂這個「按需翻開附錄」的機制！

---

## 5. 移除外部 Skill 並驗收

學會裝也要學會拆。為了練習完整的管理流程，同時讓 `03/.agents/skills/` 保持乾淨方便進入 3-3 自訂實作，我們把剛才裝的兩個外部 Skill 移除（你產出的 `course-intro.html` 等網頁檔案可以保留或自行整理）。

### 三種移除方式（任選一種）

- **方式 A：用終端機指令移除**（適用透過 `npx skills` 安裝的 Skill；若是全域安裝請加上 `-g`）：
  ```bash
  # 先逐一移除（也可以合併成一行：npx -y skills remove frontend-design theme-factory -y）
  npx -y skills remove frontend-design -y
  npx -y skills remove theme-factory -y
  ```
- **方式 B：手動刪除（檔案總管／文字編輯器）**：用檔案總管把 `.agents/skills/frontend-design` 與 `.agents/skills/theme-factory` 這兩個資料夾整個刪除。如果未來遇到「只是想暫時停用、不想整個刪掉」的情況，可以把該資料夾裡的 `SKILL.md` 改名為 `SKILL.md.bak`。
- **方式 C：用 Prompt 請 AI 移除**：
  ```text
  請只幫我移除目前專案的 frontend-design 與 theme-factory 這兩個 Skill（刪除 .agents/skills/frontend-design/ 與 .agents/skills/theme-factory/），不要更動資料夾裡的其他檔案（例如我剛產出的 HTML 網頁）。
  ```

### 移除後驗收

執行以下兩個確認步驟：

1. 在 `agy` 輸入 `/skills reload`（或 `OpenCode` 輸入 `/reload`），再輸入 `/skills`，確認 `frontend-design` 與 `theme-factory` 都已從清單中消失。
2. 在一般終端機執行 `npx -y skills list` 或 `ls -la .agents/skills`，確認專案裡已不再有這兩個外部 Skill。

---

## 6. 卡關排解

| 常見問題 | 檢查方向 |
| :--- | :--- |
| `npx -y skills` 安裝失敗或找不到指令 | 確認已安裝 Node.js（`npx --version`）與網路正常，或改用「方式 B：手動從 GitHub 下載」或「方式 C：請 AI 幫忙安裝」 |
| 輸入 `/skills` 看不到剛裝的 Skill | 確認路徑是 `.agents/skills/<名稱>/SKILL.md`（`.agents` 有 **s**、檔名全大寫 `SKILL.md`），並執行 `/skills reload`（或 `/reload`） |
| 實測時 AI 沒有自動載入 `frontend-design` 或 `theme-factory` | 確認有先執行 `/clear` 開新 Session，且請求裡提到「設計網頁視覺風格」或「套用 Ocean Depths 主題配色」 |
| 實測 2 時 AI 沒有打開 `themes/ocean-depths.md` | 確認 `.agents/skills/theme-factory/themes/` 資料夾完整複製進來，且請求明確寫出主題名稱（如 `Ocean Depths`） |
| 移除資料夾後 `/skills` 還是看得到 | 忘記執行 `/skills reload`（`agy`）或 `/reload`（`OpenCode`），重新載入後再看一次 |

---

## ✅ 3-1 驗收清單

- [ ] 安裝前已在 GitHub 看過 `frontend-design` 與 `theme-factory` 的 `SKILL.md`，確認來源與內容安全。
- [ ] 已在 `~/terminal-ai-labs/handout/03` 安裝這 2 個外部 Skill。
- [ ] 用 `/skills` 與資料夾檢查確認兩者皆已安裝，並觀察到 `theme-factory` 多了 `themes/` 主題資料夾。
- [ ] 在新 Session 成功實測產出 `course-intro.html` 與套用 `Ocean Depths` 主題的 `course-intro-ocean.html`，並在瀏覽器並排對比過效果。
- [ ] 已順利移除這 2 個外部 Skill，並在重新載入後確認清單與資料夾已恢復乾淨。

---

[← 上一頁：2-2 動手建立規則](../02-rules/02-hands-on.md)　｜　[📖 課程總目錄](../README.md)　｜　[下一頁：3-2 Skill 技能觀念 →](02-concepts.md)
