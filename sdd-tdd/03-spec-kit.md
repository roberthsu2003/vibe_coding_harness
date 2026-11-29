# 03　GitHub Spec Kit：從規格做到驗收

> ★★ 進階　｜　[← 02 用測試推動實作](02-tdd.md)　｜　[章節首頁](./)

**這一站你會學到**如何用 Antigravity CLI（agy）或 OpenCode，讓 GitHub Spec Kit 依序產出規格、實作計畫和任務清單，再把第 02 站的 TDD 循環放進實作步驟。[GitHub Spec Kit](https://github.com/github/spec-kit)

---

## 開始前：安裝 Spec Kit 並建立練習專案

本節另開 `spec-kit-password` 專案，用相同題目練習 Spec Kit 的工作流程。先確認 `uv` 已安裝，並選擇一套能正常連線的 agent。Antigravity CLI 的 Spec Kit Skills 需要 `agy` v1.0.0 以上。[課堂練習準備](../practice/) · [Antigravity 整合說明](https://github.github.com/spec-kit/integrations/agy.html)

先在**一般終端機**執行：

```bash
uv tool install specify-cli
specify version
mkdir -p ~/terminal-ai-labs
cd ~/terminal-ai-labs
```

接著選一組指令，初始化後從專案根目錄啟動 agent。若要用兩套工具各做一次，第二次換一個新的專案名稱。[Spec Kit 安裝說明](https://github.com/github/spec-kit/blob/main/docs/installation.md)

**Antigravity CLI**：

```bash
specify init spec-kit-password --integration agy --script sh
cd spec-kit-password
agy
```

**OpenCode**：

```bash
specify init spec-kit-password --integration opencode --script sh
cd spec-kit-password
opencode
```

## 1. 看懂兩套工具的指令

下表的斜線指令都輸入在 **agent 的對話框**。每一步完成後，先看產出的檔案或回報，再進到下一步。[Antigravity 整合](https://github.github.com/spec-kit/integrations/agy.html) · [OpenCode 整合](https://github.github.com/spec-kit/integrations/opencode.html)

![操作位置：用一般終端機初始化專案並啟動 agent，再到對話框輸入斜線指令。Antigravity CLI 用 /speckit-specify，OpenCode 用 /speckit.specify](assets/spec-kit-inputs.svg)

| 步驟 | Antigravity CLI | OpenCode | 要檢查什麼 |
| :--- | :--- | :--- | :--- |
| 1. 設定專案原則 | `/speckit-constitution` | `/speckit.constitution` | 專案採用 Python 標準函式庫和 `unittest` |
| 2. 寫規格 | `/speckit-specify` | `/speckit.specify` | `spec.md` 有輸入、輸出、範圍和能逐條驗證的案例 |
| 3. 寫計畫 | `/speckit-plan` | `/speckit.plan` | `plan.md` 有要修改或建立的檔案，以及測試方式 |
| 4. 拆任務 | `/speckit-tasks` | `/speckit.tasks` | `tasks.md` 把驗收案例拆成可依序完成的任務 |
| 5. 實作 | `/speckit-implement` | `/speckit.implement` | 先觀察新增測試失敗，再補上程式並重跑測試 |
| 6. 對照驗收 | `/speckit-converge` | `/speckit.converge` | 根據規格、計畫與任務清單回報完成情況與缺項 |

## 2. 用密碼規則跑一次完整流程

### 設定原則與寫規格

先執行第 1 步，把這句話接在指令後面。專案原則通常每個專案設定一次。

```text
使用 Python 標準函式庫與 unittest。每項新增行為都用測試驗證，先確認測試因缺少行為而失敗，再實作。既有測試通過後才算完成。
```

接著執行第 2 步，把以下需求接在你使用的 `specify` 斜線指令後面：

```text
新增課堂用的密碼規則檢查函式。輸入為字串，結果為 True 或 False。
合格密碼至少 8 個字元，且至少各含一個 A–Z、a–z 與 0–9。
其他字元可保留並計入長度。這次的範圍是函式與自動化測試。
請列出剛好 8 字元、7 字元、分別缺少大寫／小寫／數字、含有標點，以及全形數字等驗收案例。
```

打開產出的 `spec.md`，對照[第 01 站的規格範例](01-sdd.md#2-寫下可驗收的規格)。例如 `Abcdefg１` 雖然有 8 個字元，全形 `１` 仍不符合 `0–9`，結果應是 `False`。如有歧義，先請 AI 修正規格再繼續。

### 規劃、拆任務，再用 TDD 實作

執行第 3 步時，把這段實作方向接在 `plan` 指令後面：

```text
把 is_valid_password 放在專案根目錄的 password_check.py，測試放在同層的 test_password_check.py。使用 Python 標準函式庫，測試指令使用 python3 -m unittest -v。
```

執行第 4 步後，打開 `tasks.md`。確認長度、數字與大小寫都有對應測試，也能找到標點與全形數字的邊界案例。如果任務把寫測試排在實作之後，先請 AI 把每輪改成「寫測試 → 觀察失敗 → 補最小實作 → 重跑」。

執行第 5 步時，先讓 AI 依任務清單完成第一小輪。請它回報測試名稱、實作前的失敗原因，以及實作後的測試結果。確認跑過一輪，再接著完成其餘案例。若想看每一輪的實際程式與測試，對照[第 02 站](02-tdd.md)。

### 對照規格驗收

執行第 6 步，打開回報，核對每個驗收案例的結果。如果回報有缺項，請 AI 按照補出的任務修正，再跑一次驗收。[Spec Kit 工作流程](https://github.github.com/spec-kit/quickstart)

在**一般終端機**進入練習專案，自己再跑一次測試：

```bash
cd ~/terminal-ai-labs/spec-kit-password
python3 -m unittest -v
```

## 驗收與疑難排解

| 情況 | 檢查方式 |
| :--- | :--- |
| 斜線指令沒出現在選單 | 從練習專案根目錄重新啟動 agent。agy 可檢查 `.agents/skills/`，OpenCode 可檢查 `.opencode/commands/` |
| 規格有產出，計畫或程式寫不進去 | 確認 agent 目前可以修改檔案。OpenCode 可用 `Shift+Tab` 切到 Build，再執行需要寫檔的步驟 |
| 測試顯示 `OK`，但案例數偏少 | 對照七個驗收案例與測試名稱，找出未覆蓋的條件。`Ran 0 tests` 時，先檢查目前目錄與 `test_password_check.py` 檔名 |
| AI 回報「完成」，想自己確認 | 打開 `spec.md`、`plan.md`、`tasks.md`，再從一般終端機看實際的測試輸出 |

[← 上一站：TDD](02-tdd.md)　｜　[章節首頁](./)　｜　[回到教材總覽](../#教材總覽)
