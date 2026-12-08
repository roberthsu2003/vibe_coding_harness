# 3-1　先體驗外部 Skill：安裝、檢查、實測與移除

> 📍 第 03 章：Skill 技能（第 1 / 3 頁：外部 Skill 體驗篇）

**這一頁你會學到**：先不急著背名詞，直接從 GitHub 安裝 **2 個開源外部 Skill**（`doc-coauthoring` 與 `internal-comms`），接著檢查它們是不是真的裝進專案裡、開新 Session 實測它們怎麼自動接手工作，最後練習乾淨移除並驗收。體驗完這一輪後，下一頁再來拆解 Skill 背後為什麼這麼好用。

| 項目 | 說明 |
| :--- | :--- |
| 🧰 需要工具 | `agy` 或 `opencode`（擇一）、檔案總管、文字編輯器；Node.js（含 `npx`，僅方式 A 指令安裝時需要） |
| 📚 先讀過 | [第 01 章：先看全貌](../01-overview/README.md) 或 [第 02 章：Rules 規則](../02-rules/README.md) |

| 步驟 | 你會親手做什麼 | 體驗到的重點 |
| :---: | :--- | :--- |
| **步驟 1** | 準備練習資料夾並檢查外部來源安全 | 引入任何外部 Skill 前先看過內容與來源 |
| **步驟 2** | 從 `anthropics/skills` 安裝 `doc-coauthoring` 與 `internal-comms` | 體驗指令、手動複製、請 AI 幫忙三種裝法 |
| **步驟 3** | 用面板、終端機與 Prompt 檢查是否安裝成功 | 看出只有 `SKILL.md` 與附帶 `examples/` 的結構差異 |
| **步驟 4** | 開新 Session 實測 2 個外部 Skill | 不用背指令，AI 會自己挑選並照著專業流程做 |
| **步驟 5** | 移除 2 個外部 Skill 並驗收清單 | 學會乾淨退場，把資料夾留給 3-3 自訂實作 |

---

## 1. 準備練習資料夾與安全確認

先用**檔案總管**建立練習資料夾 `~/terminal-ai-labs/handout/03`（後面 3-3 自己動手作時也會沿用同一個資料夾）。

我們這裡選用 Anthropic 官方 GitHub 倉庫 [`anthropics/skills`](https://github.com/anthropics/skills) 裡兩個**純 Markdown、不需額外程式環境**的外部 Skill：

1. **`doc-coauthoring`**：結構化文件協作引導手冊，整個資料夾裡只有一份 `SKILL.md`。
2. **`internal-comms`**：團隊內部溝通文件手冊，裡面除了 `SKILL.md`，還多了一個 `examples/` 資料夾（包含 `3p-updates.md`、`company-newsletter.md`、`faq-answers.md`、`general-comms.md` 等範本）。

> [!CAUTION]
> **外部 Skill 安裝前一定要先看過內容**：Skill 裡可以寫操作指示，甚至夾帶腳本檔案。動手安裝前，請先在瀏覽器點開 [`doc-coauthoring`](https://github.com/anthropics/skills/tree/main/skills/doc-coauthoring) 與 [`internal-comms`](https://github.com/anthropics/skills/tree/main/skills/internal-comms)，確認它們來自官方倉庫，打開 `SKILL.md` 瀏覽一遍，確定只有文字流程、沒有可疑的系統指令再安裝。

---

## 2. 安裝 2 個外部 Skill（三種方式任選一種）

不管用哪一種方式，專案層的 Skill 都會放進 `.agents/skills/` 底下，**`agy` 和 `OpenCode` 都能共用**。下面三種裝法任選一種即可：

### 方式 A：用終端機指令安裝（`npx skills`，需已安裝 Node.js）

在**一般終端機**切換進 `03/` 資料夾後依序執行：

```bash
cd ~/terminal-ai-labs/handout/03

# 先預覽這個 GitHub 倉庫裡有哪些 Skill（只查看，不會先安裝）
npx -y skills add anthropics/skills --list

# 安裝第 1 個外部 Skill：doc-coauthoring 到目前專案（.agents/skills/doc-coauthoring/）
npx -y skills add anthropics/skills --skill doc-coauthoring -y

# 安裝第 2 個外部 Skill：internal-comms 到目前專案（.agents/skills/internal-comms/）
npx -y skills add anthropics/skills --skill internal-comms -y
```

如果想把這兩個外部 Skill 裝到**全域**讓所有專案都用得到，在安裝指令最後加上 `-g` 即可。

### 方式 B：手動從 GitHub 下載複製（不需 Node.js）

在一般終端機把倉庫淺複製到暫存資料夾（或直接在 GitHub 網頁下載兩個資料夾的內容）：

```bash
tmp_dir=$(mktemp -d)
git clone --depth 1 https://github.com/anthropics/skills.git "$tmp_dir"
echo "$tmp_dir"
```

用**檔案總管**前往印出的暫存路徑（Mac Finder 按 `Cmd + Shift + G` 貼上路徑），把 `skills/doc-coauthoring` 與 `skills/internal-comms` 這兩個資料夾複製到 `03/.agents/skills/` 底下。

> [!TIP]
> 在檔案總管看不到 `.agents` 開頭的隱藏資料夾時，Mac Finder 按 `Cmd + Shift + .`，Windows 檔案總管請在檢視選項勾選「顯示隱藏的項目」。複製完成後就可以把暫存資料夾刪掉。

### 方式 C：用 Prompt 請 AI 幫忙安裝

在 `~/terminal-ai-labs/handout/03` 啟動 `agy` 或 `opencode`，直接送出這段請求：

```text
請幫我從 GitHub 倉庫 anthropics/skills 取得 doc-coauthoring 與 internal-comms 這兩個 Skill，安裝到目前專案的 .agents/skills/ 底下。
要求：
1. 安裝前先檢查兩個 Skill 的 SKILL.md，各自用兩句話摘要用途，並確認裡面有沒有需要執行的外部腳本。
2. 確認安全後，分別放到 .agents/skills/doc-coauthoring/ 與 .agents/skills/internal-comms/，保留完整資料夾內容。
```

---

## 3. 檢查是否安裝成功（三種做法）

裝好之後，用下面三種方法確認兩個 Skill 都已經就位：

### 1. 對話內面板檢查

先在對話框執行重新載入（`agy` 輸入 `/skills reload`；`OpenCode` 輸入 `/reload`），接著輸入 `/skills`。你應該能在清單裡同時看到 **`doc-coauthoring`** 與 **`internal-comms`**。

### 2. 終端機與資料夾檢查

在一般終端機執行（位在 `~/terminal-ai-labs/handout/03`）：

```bash
# 查看透過 npx skills 管理的專案 Skill（加上 -g 可查全域）
npx -y skills list

# 查看專案資料夾裡實際的 Skill 結構
ls -la .agents/skills
ls -la .agents/skills/doc-coauthoring .agents/skills/internal-comms
```

停下來看一下兩個資料夾的差別：

| Skill 名稱 | 資料夾裡有什麼 | 先留意的現象 |
| :--- | :--- | :--- |
| **`doc-coauthoring`** | 只有 `SKILL.md` | 所有步驟都寫在主檔裡 |
| **`internal-comms`** | `SKILL.md`、`LICENSE.txt`、`examples/`（含 4 份範本） | 範本沒有全部塞進 `SKILL.md`，而是另外放在 `examples/` 裡 |

### 3. 用 Prompt 請 AI 盤點

你也可以直接在對話框送出：

```text
請幫我檢查目前專案 .agents/skills/ 與全域目錄裡總共裝了哪些 Skill，用表格列出名稱、存放位置（專案或全域）、裡面有哪些檔案或子資料夾，以及一句話用途。
```

---

## 4. 實測這 2 個外部 Skill

為了讓 AI 乾淨讀進最新清單，**每次實測前都輸入 `/clear` 開新 Session**，而且用自然的中文提出需求，觀察 AI 怎麼自動挑選並照著 Skill 做。

### 實測 1：測試 `doc-coauthoring`（結構化文件協作）

先輸入 `/clear` 開新 Session，再送出：

```text
我想寫一份「新學期 Markdown 講義寫作規範提案」文件，請用結構化的文件協作流程引導我開始第一步（先不要直接幫我寫完，先介紹流程並列出你要向我收集哪些背景資訊）。
```

**預期看到**：

1. 畫面顯示 AI 自動載入了 **`doc-coauthoring`** Skill。
2. AI 先說明三階段協作流程（背景收集 Context Gathering、結構調整 Refinement & Structure、讀者測試 Reader Testing），並列出問題向你收集背景資訊，**而不是**直接幫你寫出一整篇提案草稿。

### 實測 2：測試 `internal-comms`（3P 團隊週報）

再輸入 `/clear` 開新 Session，送出一段團隊週報需求：

```text
請幫「Markdown 講義團隊」寫一份本週（12/1–12/7）的 3P 週報（Progress, Plans, Problems）。
素材如下：
- 進度：完成第 01、02 章初稿，修正 4 個排版錯誤。
- 計畫：下週開始編寫第 03 章外部 Skill 實測範例與驗收清單。
- 阻礙：缺一位助教協助在 Windows 環境實測指令。
```

**預期看到**：

1. 畫面顯示 AI 自動載入了 **`internal-comms`** Skill。
2. 接著畫面出現 AI **讀取 `.agents/skills/internal-comms/examples/3p-updates.md`** 的紀錄。
3. AI 照著該範本的嚴格格式輸出：第一行是一個代表團隊氣氛的 emoji 加上 `Markdown 講義團隊 (12/1–12/7)`，底下分為 `Progress:`、`Plans:`、`Problems:`，每段都是精簡扼要的 1～3 句話。

> [!TIP]
> **先體會一個現象**：在實測 2 裡，你完全沒有在 Prompt 裡教 AI「3P 週報要配 emoji、每段只能 1～3 句」，它卻能一次寫對；而且 `examples/` 裡還有電子報、FAQ 等另外三份檔案，AI 卻**只打開了 `3p-updates.md`**。下一頁 [3-2 觀念篇](02-concepts.md) 就會帶你看懂這個「按需翻開附錄」的機制！

---

## 5. 移除外部 Skill 並驗收

學會裝也要學會拆。為了練習完整的管理流程，同時讓 `03/.agents/skills/` 保持乾淨方便進入 3-3 自訂實作，我們把剛才裝的兩個外部 Skill 移除。

### 三種移除方式（任選一種）

- **方式 A：用終端機指令移除**（適用透過 `npx skills` 安裝的 Skill；若是全域安裝請加上 `-g`）：
  ```bash
  # 先逐一移除（也可以合併成一行：npx -y skills remove doc-coauthoring internal-comms -y）
  npx -y skills remove doc-coauthoring -y
  npx -y skills remove internal-comms -y
  ```
- **方式 B：手動刪除（檔案總管／文字編輯器）**：用檔案總管把 `.agents/skills/doc-coauthoring` 與 `.agents/skills/internal-comms` 這兩個資料夾整個刪除。如果未來遇到「只是想暫時停用、不想整個刪掉」的情況，可以把該資料夾裡的 `SKILL.md` 改名為 `SKILL.md.bak`。
- **方式 C：用 Prompt 請 AI 移除**：
  ```text
  請只幫我移除目前專案的 doc-coauthoring 與 internal-comms 這兩個 Skill（刪除 .agents/skills/doc-coauthoring/ 與 .agents/skills/internal-comms/），不要更動資料夾裡的其他檔案。
  ```

### 移除後驗收

執行以下兩個確認步驟：

1. 在 `agy` 輸入 `/skills reload`（或 `OpenCode` 輸入 `/reload`），再輸入 `/skills`，確認 `doc-coauthoring` 與 `internal-comms` 都已從清單中消失。
2. 在一般終端機執行 `npx -y skills list` 或 `ls -la .agents/skills`，確認專案裡已不再有這兩個外部 Skill。

---

## 6. 卡關排解

| 常見問題 | 檢查方向 |
| :--- | :--- |
| `npx -y skills` 安裝失敗或找不到指令 | 確認已安裝 Node.js（`npx --version`）與網路正常，或改用「方式 B：手動從 GitHub 下載」或「方式 C：請 AI 幫忙安裝」 |
| 輸入 `/skills` 看不到剛裝的 Skill | 確認路徑是 `.agents/skills/<名稱>/SKILL.md`（`.agents` 有 **s**、檔名全大寫 `SKILL.md`），並執行 `/skills reload`（或 `/reload`） |
| 實測時 AI 沒有自動載入 `doc-coauthoring` 或 `internal-comms` | 確認有先執行 `/clear` 開新 Session，且測試詞裡有提到對應情境（例如「文件協作流程」「3P 週報」） |
| 移除資料夾後 `/skills` 還是看得到 | 忘記執行 `/skills reload`（`agy`）或 `/reload`（`OpenCode`），重新載入後再看一次 |

---

## ✅ 3-1 驗收清單

- [ ] 安裝前已在 GitHub 看過 `doc-coauthoring` 與 `internal-comms` 的 `SKILL.md`，確認來源與內容安全。
- [ ] 已在 `~/terminal-ai-labs/handout/03` 安裝這 2 個外部 Skill。
- [ ] 用 `/skills` 與資料夾檢查確認兩者皆已安裝，並觀察到 `internal-comms` 多了 `examples/` 子資料夾。
- [ ] 在新 Session 成功實測 `doc-coauthoring` 的背景資訊引導與 `internal-comms` 的 3P 週報格式。
- [ ] 已順利移除這 2 個外部 Skill，並在重新載入後確認清單與資料夾已恢復乾淨。

---

[← 上一頁：2-2 動手建立規則](../02-rules/02-hands-on.md)　｜　[📖 課程總目錄](../README.md)　｜　[下一頁：3-2 Skill 技能觀念 →](02-concepts.md)
