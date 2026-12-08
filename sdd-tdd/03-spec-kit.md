# 03　GitHub Spec Kit：從規格做到驗收

> ★★ 進階　｜　[← 02 用測試推動實作](02-tdd.md)　｜　[章節首頁](./)

**這一站你會學到**怎麼用 Antigravity CLI（agy）或 OpenCode 搭配 GitHub Spec Kit，把前兩站的 SDD 和 TDD 串成一條完整流程。這一站先用範例三「成績等第」完整走一遍，再用同樣的方法重做範例二「密碼檢查」和範例一「番茄鐘文章」。[GitHub Spec Kit](https://github.com/github/spec-kit)

---

## 為什麼要用 Spec Kit？

前兩站的流程都是你自己記得「先問問題、再寫規格、再做計畫、先寫測試」。題目一多、一急，很容易就跳過某一步。

Spec Kit 把這些步驟做成固定的斜線指令，每一步都有範本：

- **不會漏步驟**：規格、計畫、任務、實作、驗收各有一個指令，照順序走就好。
- **規格有固定格式**：範本會提醒 AI 寫出範圍、驗收條件、有疑問的地方，不靠你每次記得要求。
- **檔案位置固定**：每個功能的 `spec.md`、`plan.md`、`tasks.md` 會放在 `specs/` 底下同一個資料夾，之後回頭查很方便。

你在前兩站學到的「為什麼」，到這裡一樣適用；Spec Kit 只是讓你不必每次從頭交代。

## 這一站的三個範例

| 範例 | 怎麼做 | 為什麼這樣安排 |
| :---: | :--- | :--- |
| 三 | 成績等第：每一步都帶你做、帶你檢查 | 規格你在 01 站已經想清楚，可以專心看 Spec Kit 每一步產出了什麼 |
| 二 | 密碼檢查：自己照同樣步驟做一次 | 確認你不看教材也能走完流程 |
| 一 | 番茄鐘文章：用 Spec Kit 寫非程式的內容 | 體會哪些步驟對文章有用、哪些是程式專用 |

---

## 開始前：安裝 Spec Kit 並建立練習專案

先確認 `uv` 已安裝，並選一套能正常連線的 agent。Antigravity CLI 的 Spec Kit Skills 需要 `agy` v1.0.0 以上。[課堂練習準備](../practice/) · [Antigravity 整合說明](https://github.github.com/spec-kit/integrations/agy.html)

先用檔案總管建立 `~/terminal-ai-labs` 資料夾，再在**一般終端機**安裝並切換進去：

```bash
uv tool install specify-cli
specify version
cd ~/terminal-ai-labs
```

接著選一組指令，初始化專案後啟動 agent。若要用兩套工具各做一次，第二次換一個新的專案名稱。[Spec Kit 安裝說明](https://github.com/github/spec-kit/blob/main/docs/installation.md)

**Antigravity CLI**：

```bash
specify init spec-kit-grade --integration agy --script sh
cd spec-kit-grade
agy
```

**OpenCode**：

```bash
specify init spec-kit-grade --integration opencode --script sh
cd spec-kit-grade
opencode
```

> **為什麼要從專案根目錄啟動 agent？** `specify init` 會在專案裡放好斜線指令和範本。agent 要從這個資料夾啟動，才找得到它們。

## 1. 看懂六個步驟

下表的斜線指令都輸入在 **agent 的對話框**。[Antigravity 整合](https://github.github.com/spec-kit/integrations/agy.html) · [OpenCode 整合](https://github.github.com/spec-kit/integrations/opencode.html)

![操作位置：用一般終端機初始化專案並啟動 agent，再到對話框輸入斜線指令。Antigravity CLI 用 /speckit-specify，OpenCode 用 /speckit.specify](assets/spec-kit-inputs.svg)

| 步驟 | Antigravity CLI | OpenCode | 對應前兩站的哪一步 | 為什麼需要這一步 |
| :--- | :--- | :--- | :--- | :--- |
| 1. 專案原則 | `/speckit-constitution` | `/speckit.constitution` | （新步驟） | 寫下整個專案都要遵守的規矩，例如「一律先寫測試」，之後每個功能都會自動套用 |
| 2. 寫規格 | `/speckit-specify` | `/speckit.specify` | 01 站步驟 1、2 | 把需求變成有驗收條件的 `spec.md` |
| 3. 寫計畫 | `/speckit-plan` | `/speckit.plan` | 01 站步驟 3 | 決定檔案放哪、用什麼測試，改計畫比改程式便宜 |
| 4. 拆任務 | `/speckit-tasks` | `/speckit.tasks` | 01 站步驟 3 | 把驗收案例排成一小步一小步的任務 |
| 5. 實作 | `/speckit-implement` | `/speckit.implement` | 02 站的 Red → Green → Refactor | 依任務逐項完成，每項都先看到測試失敗 |
| 6. 對照驗收 | `/speckit-converge` | `/speckit.converge` | 01 站步驟 5 | 回頭比對規格、計畫與任務，找出缺項 |

> **為什麼每一步都要停下來看產出？** 每一步的產出都是下一步的輸入。規格錯了，計畫就會跟著錯，程式也會跟著錯。越早發現，越容易修正。

## 2. 用成績等第跑一次完整流程

### 步驟 1：設定專案原則

把這段話接在 constitution 指令後面：

```text
使用 Python 標準函式庫與 unittest。每項新增行為都用測試驗證，先確認測試因缺少行為而失敗，再實作。既有測試通過後才算完成。
```

> **為什麼要寫成原則？** 第 02 站你得每次提醒 AI「先寫測試」。寫進專案原則後，之後所有功能的計畫和任務都會照這個規矩安排。

### 步驟 2：寫規格

把需求接在 specify 指令後面：

```text
新增課堂用的成績等第轉換函式。輸入 0 到 100 的整數分數，回傳 A、B、C、D 或 F。
90–100 為 A、80–89 為 B、70–79 為 C、60–69 為 D、0–59 為 F，每個等第包含下限。
小於 0 或大於 100 的分數要拋出 ValueError。這次的範圍是函式與自動化測試。
請為每個等第的下限、剛好低於下限的分數、0 分、100 分，以及 -1、101 都列出驗收案例。
```

打開 `specs/` 底下產生的 `spec.md`，確認驗收案例包含以下這些（編號可能不同）：

| 編號 | 輸入 | 預期 | 驗證的行為 |
| --- | --- | --- | --- |
| AC-01 | `100` | `"A"` | 滿分 |
| AC-02 | `90` | `"A"` | A 的下限 |
| AC-03 | `89` | `"B"` | 剛好低於 A |
| AC-04 | `80` | `"B"` | B 的下限 |
| AC-05 | `70` | `"C"` | C 的下限 |
| AC-06 | `60` | `"D"` | D 的下限 |
| AC-07 | `59` | `"F"` | 剛好不及格 |
| AC-08 | `0` | `"F"` | 最低分 |
| AC-09 | `101` | `ValueError` | 超過上限 |
| AC-10 | `-1` | `ValueError` | 低於下限 |

這張表應該和你在 [01 站範例三](01-sdd.md#範例三python-分數轉成績等第)寫的規格一致。不一致的地方，先請 AI 修正 `spec.md` 再往下走。

> **為什麼要和自己寫的規格比對？** Spec Kit 的範本很完整，產出的規格看起來都很專業，但「看起來專業」不等於「符合你的需求」。你在 01 站已經想清楚邊界和錯誤輸入，正好用來檢查 AI 有沒有猜錯。

### 步驟 3：寫計畫

把實作方向接在 plan 指令後面：

```text
把 score_to_grade 放在專案根目錄的 grade.py，測試放在同層的 test_grade.py。使用 Python 標準函式庫，測試指令使用 python3 -m unittest -v。
```

打開 `plan.md`，確認檔名和測試指令跟你說的一樣。

> **為什麼要自己指定檔名和測試指令？** 這些決定會影響你之後怎麼驗收。指定清楚，等一下在一般終端機自己跑測試時，才知道要跑哪一條指令、看哪個檔案。

### 步驟 4：拆任務

執行 tasks 指令，打開 `tasks.md`，檢查兩件事：

1. 每個驗收案例都有對應的任務。
2. 每一輪都是「**寫測試 → 觀察失敗 → 補程式 → 重跑**」的順序。

如果發現某一輪先寫程式、後寫測試，請 AI 調整順序。

> **為什麼要檢查順序？** 先寫程式再補測試，測試通常只是「照著程式寫」，抓不到程式本身的錯。先寫測試，才能確保測試是照著規格寫的。

### 步驟 5：實作

執行 implement 指令。先讓 AI 只完成第一小輪，並請它回報：

```text
先只做第一輪任務。告訴我新增了哪個測試、實作前它為什麼失敗、實作後全部測試的結果。
```

確認它真的先看到紅燈，再讓它繼續完成其餘任務。實際的 Red → Green → Refactor 長什麼樣子，可以回頭對照[第 02 站](02-tdd.md)。

> **為什麼先只做一輪？** 先確認 AI 有照 TDD 的節奏做。如果一開始就讓它全部做完，你只會看到最後的結果，無法確認每條規則都經過「先失敗、再通過」。

AI 寫的測試應該會用到 `assertEqual` 和 `assertRaises`，寫法和 [02 站範例三](02-tdd.md#範例三成績等第)相同。

### 步驟 6：對照驗收

執行 converge 指令，讀它的回報。如果有缺項，請 AI 依回報補上，再跑一次驗收。[Spec Kit 工作流程](https://github.github.com/spec-kit/quickstart)

最後在**一般終端機**自己跑一次測試，應看到 `Ran 10 tests` 和 `OK`（若規格多列了案例，數字會更多）：

```bash
cd ~/terminal-ai-labs/spec-kit-grade
python3 -m unittest -v
```

> **為什麼 AI 說完成了，還要自己跑？** AI 的回報是它對結果的描述，測試輸出才是實際的結果。自己親眼看到 `OK`，才算真正驗收。

對照[完成版函式](examples/03-grade/grade.py)和[完成版測試](examples/03-grade/test_grade.py)，看看你的版本有沒有漏掉哪個邊界。

## 驗收與疑難排解

| 情況 | 檢查方式 |
| :--- | :--- |
| 斜線指令沒出現在選單 | 從練習專案根目錄重新啟動 agent。agy 可檢查 `.agents/skills/`，OpenCode 可檢查 `.opencode/commands/` |
| 規格有產出，計畫或程式寫不進去 | 確認 agent 目前可以修改檔案。OpenCode 可用 `Shift+Tab` 切到 Build，再執行需要寫檔的步驟 |
| 測試顯示 `OK`，但案例數偏少 | 對照 `spec.md` 的驗收案例和測試名稱，找出沒被測到的條件。`Ran 0 tests` 時，先檢查目前目錄與 `test_grade.py` 檔名 |
| AI 回報「完成」，想自己確認 | 打開 `spec.md`、`plan.md`、`tasks.md`，再從一般終端機看實際的測試輸出 |


## 用 Spec Kit 重做另外兩個範例

### 範例二：密碼檢查

另外建一個新專案，從頭走一次六個步驟。用 OpenCode 的話，把 `agy` 換成 `opencode`：

```bash
cd ~/terminal-ai-labs
specify init spec-kit-password --integration agy --script sh
cd spec-kit-password
agy
```

寫規格時可以這樣說：

```text
新增課堂用的密碼規則檢查函式。輸入為字串，結果為 True 或 False。
合格密碼至少 8 個字元，且至少各含一個 A–Z、a–z 與 0–9。其他字元可保留並計入長度。
請列出剛好 8 字元、7 字元、分別缺少大寫／小寫／數字、含有標點，以及全形數字等驗收案例。
```

最後應看到 `Ran 7 tests` 和 `OK`。這次試著**不看上面的說明**，自己判斷每一步該檢查什麼。

> **為什麼要自己再做一次？** 跟著教材做，只是照著步驟走；不看教材也能做出來，才代表你真的懂每一步在檢查什麼。

### 範例一：番茄鐘文章

Spec Kit 是為軟體開發設計的，但規格、計畫、任務、驗收這些步驟，寫文章一樣用得上。照上面的方式另建一個 `spec-kit-article` 專案，寫規格時這樣說：

```text
寫一篇 Markdown 短文 pomodoro.md，向沒聽過番茄鐘的高中生介紹番茄鐘工作法。
內容包含番茄鐘是什麼、4 個步驟、常見問題，不寫歷史和 App 推薦，內文 300 到 600 字。
請把驗收條件寫成可以逐條檢查的清單。
```

做完後想一想：

| 步驟 | 對文章有用嗎？ |
| :--- | :--- |
| 專案原則 | 部分有用。「先寫測試」不一定適用，可以改成「語氣一致、不推薦產品」 |
| 寫規格、寫計畫 | 有用，計畫就是大綱 |
| 拆任務 | 有用，可以一段一段寫 |
| 實作時先寫測試 | 只對能自動檢查的條件有用，見 [02 站範例一](02-tdd.md#範例一文章的自動檢查) |
| 對照驗收 | 有用，記得請 AI 引用原句當證據 |

> **為什麼要拿文章來試？** 看看工具的哪些部分是通用的「想清楚再做」，哪些是程式專用的。以後遇到報告、企劃書這類工作，你就知道怎麼借用這套方法。

## 動手練習

需求變更：學校改成「A+ 為 95–100」。回到 `spec-kit-grade`，從**修改規格**開始，再讓 Spec Kit 更新計畫與任務，最後用 TDD 加上新的測試。想一想：哪幾個既有的驗收案例要跟著改？

[← 上一站：TDD](02-tdd.md)　｜　[章節首頁](./)　｜　[回到教材總覽](../#教材總覽)
