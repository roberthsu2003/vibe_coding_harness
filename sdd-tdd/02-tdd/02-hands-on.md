# 2-2　動手做：用 TDD 完成密碼檢查與成績等級

> 📍 第 02 章：TDD 測試驅動開發（第 2 / 2 頁：實作篇）

**這一頁你會學到**：把 `spec.md` 的驗收案例一條一條改寫成測試，用 Red → Green → Refactor 完成兩個 Python 函式。範例 1 一步一步帶你做；範例 2 換你自己跑，並學會測試「應該出錯」的情況。

| 項目 | 說明 |
| :--- | :--- |
| ⏱️ 預估時間 | 範例 1 約 40 分鐘、範例 2 約 40 分鐘 |
| 🧰 需要工具 | Python 3（`python3 --version` 確認）、文字編輯器、`agy` 或 `opencode`（擇一） |
| 📚 先讀過 | [2-1 TDD 觀念](01-concepts.md)、完成 [1-2 範例 2 的密碼規格](../01-sdd/02-hands-on.md#2-範例-2python-密碼規則檢查) |

| 範例 | 題目 | 怎麼做 | 用到的斷言 | 學到的重點 |
| :---: | :--- | :--- | :--- | :--- |
| **範例 1** | 密碼規則檢查 | 一步一步帶你跑，最後交給 AI 跑一輪 | `assertTrue`、`assertFalse` | Red → Green → Refactor 的完整節奏 |
| **範例 2** | 分數轉成績等級 | 先補規格，再自己照節奏跑 | `assertEqual`、`assertRaises` | 守住邊界，以及測試「應該出錯」 |

> [!TIP]
> **自學小撇步**：範例 1 的程式碼請**自己打或貼進檔案**，每次改完都親手執行 `python3 -m unittest -v`。看到紅燈、綠燈的那一刻，才是這一頁真正要你體會的地方。

---

## 測試失敗時，先判斷原因

請 AI 說明「輸入、預期、實際結果、規格依據」再動手。若規格仍要求 90 分得到 A，改成期待 B 只會掩蓋錯誤。若老師正式新增 A+，100 分的預期才需要更新。做完本頁可以接著比較 [4-3 修改需求](../04-maintenance/03-change-feature.md)與 [4-4 修正錯誤](../04-maintenance/04-fix-bug.md)。

## 1. 範例 1：密碼規則檢查（一步一步帶你做）

**情境**：第 01 章已經寫好密碼的規格和任務，現在要把七個驗收案例變成測試，再一條一條讓它們通過。

### 準備：回到範例資料夾

在**一般終端機**進入第 01 章建立的資料夾，確認裡面已經有 `spec.md`、`plan.md`、`tasks.md`：

```bash
cd ~/terminal-ai-labs/password-rules
ls
```

這一題的七個驗收案例：

| 編號 | 輸入 | 預期 | 驗證的行為 |
| --- | --- | --- | --- |
| AC-01 | `Abcdefg1` | `True` | 剛好 8 個字元，三種必要字元都具備 |
| AC-02 | `Abcdef1` | `False` | 只有 7 個字元 |
| AC-03 | `abcdefg1` | `False` | 缺少大寫英文字母 |
| AC-04 | `ABCDEFG1` | `False` | 缺少小寫英文字母 |
| AC-05 | `Abcdefgh` | `False` | 缺少數字 |
| AC-06 | `Abcdef1!` | `True` | 驚嘆號可出現並計入長度 |
| AC-07 | `Abcdefg１` | `False` | 全形 `１` 不符合 `0–9` |

### 步驟 1：準備兩個起始檔案

用文字編輯器建立 **`password_check.py`**。這個起始版本**故意接受所有輸入**：

```python
def is_valid_password(password: str) -> bool:
    return True
```

> [!NOTE]
> **為什麼要先寫一個「錯的」函式？** 如果函式根本不存在，測試會因為 `ImportError` 失敗，那是「找不到東西」，不是「規則沒做」。先讓函式存在，接下來看到的失敗才會是你想看的那種。

建立同層的 **`test_password_check.py`**，先放一個合格案例（AC-01）：

```python
import unittest

from password_check import is_valid_password


class PasswordRuleTests(unittest.TestCase):
    def test_accepts_valid_password_at_minimum_length(self):
        self.assertTrue(is_valid_password("Abcdefg1"))
```

執行測試：

```bash
python3 -m unittest -v
```

**預期看到**：`Ran 1 test` 和 `OK`。這一步是在確認環境沒問題；看到 `Ran 0 tests` 就代表檔名或資料夾不對，先修好再往下。

### 步驟 2：第一輪，加上長度限制（AC-02）

**Red**：把下面的方法加到 `PasswordRuleTests` 類別裡，縮排和前一個 `def` 一樣：

```python
    def test_rejects_password_shorter_than_eight_characters(self):
        self.assertFalse(is_valid_password("Abcdef1"))
```

再跑一次測試。**預期看到**：2 個測試中有 1 個 `FAIL`，訊息是 `AssertionError: True is not false`，意思是「函式回傳了 `True`，但測試預期 `False`」，正好說明長度規則還沒做。

**Green**：把函式改成：

```python
def is_valid_password(password: str) -> bool:
    return len(password) >= 8
```

再跑測試。**預期看到**：`Ran 2 tests`、`OK`。

這一步的判斷式已經很簡單，不用重構，直接進入下一輪。

### 步驟 3：第二輪，要求至少一個半形數字（AC-05）

![第二輪的 TDD 循環：少了數字的測試先失敗，補規則後 3 個測試都通過，重構後再跑一次，接著挑下一項行為](../assets/tdd-cycle.svg)

**Red**：加入 AC-05 的測試。`Abcdefgh` 有 8 個字元、也有大小寫，唯獨缺少數字：

```python
    def test_rejects_missing_digit(self):
        self.assertFalse(is_valid_password("Abcdefgh"))
```

**預期看到**：3 個測試中有 1 個 `FAIL`。

**Green**：加上 `0` 到 `9` 的檢查：

```python
def is_valid_password(password: str) -> bool:
    has_digit = any("0" <= character <= "9" for character in password)
    return len(password) >= 8 and has_digit
```

**預期看到**：`Ran 3 tests`、`OK`。

**Refactor**：`"0" <= character <= "9"` 要想一下才看得懂。改用標準函式庫的 `string.digits`（內容就是 `0123456789`），一眼就能看出在檢查數字：

```python
from string import digits


def is_valid_password(password: str) -> bool:
    has_digit = any(character in digits for character in password)
    return len(password) >= 8 and has_digit
```

改完再跑一次。**預期看到**：仍然是 `Ran 3 tests`、`OK`，代表寫法變了、行為沒變。

### 步驟 4：交給 AI 跑剩下的案例

熟悉節奏後，剩下的 AC-03、AC-04、AC-06、AC-07 可以請 AI 照同樣步驟做。啟動 `agy` 或 `opencode`，**每次只交付一個驗收案例**：

```text
請閱讀 spec.md，這一輪只做 AC-03。
先寫測試並執行，把失敗的原因告訴我；確認是因為規則還沒做才失敗後，再補程式並跑全部測試。
不要修改既有測試的預期結果。
```

AC-03 做完後，把請求裡的 `AC-03` 依序換成 `AC-04`、`AC-06`、`AC-07` 再送出。

**預期看到**：

| 案例 | AI 應該回報的結果 |
| :--- | :--- |
| AC-03 `abcdefg1` | 先紅燈，再加上 `string.ascii_uppercase` 判斷後轉綠燈 |
| AC-04 `ABCDEFG1` | 先紅燈，再加上 `string.ascii_lowercase` 判斷後轉綠燈 |
| AC-06 `Abcdef1!` | **一加上就通過**，因為標點本來就會計入長度 |
| AC-07 `Abcdefg１` | **一加上就通過**，因為 `string.digits` 不包含全形數字 |

> [!NOTE]
> **AC-06、AC-07 沒有紅燈，算偷懶嗎？** 不算。它們通過是因為目前寫法剛好正確。未來有人把判斷改成 `character.isdigit()`，全形 `１` 就會被當成數字，這時 AC-07 會立刻變紅燈提醒你。

### ✅ 範例 1 驗收清單

- [ ] 在 `password-rules/` 執行 `python3 -m unittest -v`，看到 `Ran 7 tests` 和 `OK`。
- [ ] 第一輪與第二輪，你都親眼看到 `FAIL` 之後才補程式。
- [ ] AI 跑的每一輪，都有回報「實作前為什麼失敗」。
- [ ] 對照[完成版函式](../examples/02-password/password_check.py)和[完成版測試](../examples/02-password/test_password_check.py)，找得到每個驗收案例對應的測試。

---

## 2. 範例 2：分數轉成績等級（換你自己跑）

**情境**：把 0 到 100 的分數換成 A 到 F。這一題會多學兩種測試寫法：用 `assertEqual` 檢查回傳值「等於」某個等級，以及用 `assertRaises` 檢查程式「應該出錯」。

### 步驟 1：先補規格（SDD）

做過第 01 章自我挑戰的話，直接進入 `~/terminal-ai-labs/grade-rules` 並對照下表。還沒做的話，用**檔案總管**建立這個資料夾，在一般終端機切換進去並啟動 AI，送出：

```bash
cd ~/terminal-ai-labs/grade-rules
```

```text
我要做一個 Python 函式 score_to_grade，把 0 到 100 的整數分數轉成 A 到 F。
90–100 為 A、80–89 為 B、70–79 為 C、60–69 為 D、0–59 為 F，每個等級包含下限；超出 0–100 要拋出 ValueError。
請整理成 spec.md，驗收案例涵蓋每個等級的下限、剛好低於 A 的分數、0 分、100 分，以及 -1、101。這一輪只建立 spec.md。
```

打開 `spec.md`，確認驗收案例包含以下十條（編號可能不同）：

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

> [!NOTE]
> **為什麼不測 75、85 這種「中間」的分數？** 如果程式把 `>= 90` 寫成 `> 90`，85 分一樣會得到正確的 B，只有測 90 分才抓得到這個錯。邊界兩側的分數最能抓出錯誤。

### 步驟 2：準備起始檔案

建立 **`grade.py`**，一樣先放一個**故意不完整**的版本：

```python
def score_to_grade(score: int) -> str:
    return "A"
```

建立 **`test_grade.py`**，先放 AC-01：

```python
import unittest

from grade import score_to_grade


class ScoreToGradeTests(unittest.TestCase):
    def test_full_score_is_a(self):
        self.assertEqual(score_to_grade(100), "A")
```

執行 `python3 -m unittest -v`。**預期看到**：`Ran 1 test`、`OK`。

### 步驟 3：第一輪，分出 A 和 B（AC-03、AC-02）

**Red**：加入 89 分的測試：

```python
    def test_eighty_nine_is_b(self):
        self.assertEqual(score_to_grade(89), "B")
```

**預期看到**：`AssertionError: 'A' != 'B'`，意思是「拿到 `'A'`，但預期 `'B'`」。

**Green**：**只補上剛好能區分 A 和 B 的程式**，先不要寫 C、D、F：

```python
def score_to_grade(score: int) -> str:
    if score >= 90:
        return "A"
    return "B"
```

接著加入 AC-02（`90 → "A"`）的測試。**預期看到**：一加上就通過。它是專門守住 `>=` 的：如果有人改成 `>`，89 分的測試照樣通過，只有這條會變紅燈。

### 步驟 4：第二輪，自己補上 C、D、F（AC-04 到 AC-08）

這一輪請**自己動手**，一次加一個測試、跑一次、看結果，再決定要不要改程式。先預測每一條會紅燈還是綠燈，再對照下表：

| 加入的測試 | 預期結果 | 接著做什麼 |
| :--- | :--- | :--- |
| AC-04 `80 → "B"` | 一加就通過 | 目前 90 分以下都回傳 B，剛好正確，不用改程式 |
| AC-05 `70 → "C"` | 紅燈：`'B' != 'C'` | 加上 `score >= 80` 回傳 B，其餘回傳 C |
| AC-06 `60 → "D"` | 紅燈：`'C' != 'D'` | 加上 `score >= 70` 回傳 C，其餘回傳 D |
| AC-07 `59 → "F"` | 紅燈：`'D' != 'F'` | 加上 `score >= 60` 回傳 D，其餘回傳 F |
| AC-08 `0 → "F"` | 一加就通過 | 不用改程式，留著守住最低分 |

<details>
<summary>💡 卡住了？打開看第二輪做完的程式</summary>

```python
def score_to_grade(score: int) -> str:
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"
```

</details>

### 步驟 5：第三輪，拒絕不合理的分數（AC-09、AC-10）

**Red**：測試「應該出錯」要用 `assertRaises`。下面的寫法表示：`with` 裡面那行一定要拋出 `ValueError`，沒有拋出就算失敗：

```python
    def test_rejects_score_above_one_hundred(self):
        with self.assertRaises(ValueError):
            score_to_grade(101)
```

**預期看到**：`AssertionError: ValueError not raised`，目前 101 分會安靜地得到 `"A"`。

**Green**：在函式**最前面**加上範圍檢查：

```python
    if not 0 <= score <= 100:
        raise ValueError("score must be between 0 and 100")
```

再自己仿照上面的寫法，加入 AC-10（`-1`）的測試，確認也會被拒絕。

> [!NOTE]
> **為什麼「會出錯」也要測試？** 「101 分得到 A」不會讓程式當掉，所以平常很難發現。只有寫成測試，這種「安靜的錯誤」才會在每次執行時被抓出來。

### 步驟 6：Refactor，把一長串 if 整理成表格

全部 10 個測試都通過後，四個長得差不多的 `if` 可以整理成一張「下限 → 等級」的表格：

```python
def score_to_grade(score: int) -> str:
    if not 0 <= score <= 100:
        raise ValueError("score must be between 0 and 100")
    for minimum, grade in ((90, "A"), (80, "B"), (70, "C"), (60, "D")):
        if score >= minimum:
            return grade
    return "F"
```

改完再跑一次。**預期看到**：仍然是 `Ran 10 tests`、`OK`。之後要改成「85 分以上 A」，只要改一個數字，10 個測試會確認其他等級都沒被影響。

### ✅ 範例 2 驗收清單

- [ ] 在 `grade-rules/` 執行 `python3 -m unittest -v`，看到 `Ran 10 tests` 和 `OK`。
- [ ] 第二輪動手前，你先預測過每一條會紅燈還是綠燈。
- [ ] 測試裡有兩個 `assertRaises`，分別檢查 `101` 和 `-1`。
- [ ] 重構前後都是綠燈。
- [ ] 對照[完成版函式](../examples/03-grade/grade.py)和[完成版測試](../examples/03-grade/test_grade.py)，看看有沒有漏掉哪個邊界。

---

## 3. 兩個範例比一比

| | 範例 1：密碼 | 範例 2：等級 |
| :--- | :--- | :--- |
| 主要的斷言 | `assertTrue`、`assertFalse` | `assertEqual`、`assertRaises` |
| 誰來跑 | 前兩輪你跑，後面交給 AI | 全部自己跑 |
| 一加上就通過的測試 | AC-06、AC-07 | AC-02、AC-04、AC-08 |
| 重構的重點 | 用 `string.digits` 讓判斷更好讀 | 用表格把分數線集中在一行 |

---

## 4. 卡關排解

| 遇到的狀況 | 先檢查這幾件事 |
| :--- | :--- |
| **`Ran 0 tests`** | 確認你在正確的資料夾，測試檔名以 `test_` 開頭，測試方法名稱以 `test_` 開頭 |
| **`ImportError` 或 `ModuleNotFoundError`** | 測試檔和程式檔要放在同一層，檔名要和 `from ... import` 寫的一樣 |
| **`IndentationError`** | 新加的 `def` 要和前一個 `def` 對齊（類別裡縮排 4 個空格） |
| **該紅燈的測試卻直接通過** | 檢查測試的輸入和預期是不是打錯，或程式已經提前寫好了這條規則 |
| **AI 直接把程式寫完，沒有先跑紅燈** | 請它回報「實作前測試的失敗訊息」；沒有的話，請它刪掉新程式重做 |
| **AI 把測試的預期結果改掉來通過** | 請它還原測試，並在請求中加上「不要修改既有測試的預期結果」 |

---

## 5. 自我挑戰（不看答案試試看）

1. **需求變更**：把密碼長度改成「至少 10 個字元」。先改 `spec.md` 的 AC-01、AC-02，再改測試，看紅燈如何指出程式要改的地方。
2. **替文章加上自動檢查**：回到第 01 章的 `~/terminal-ai-labs/sdd-article`，請 AI 把能自動檢查的驗收案例寫成 `test_article.py`。然後**故意弄壞文章**：刪掉「怎麼開始」的第 4 步，再跑一次測試，看會不會被抓到。

<details>
<summary>💡 參考方向（先自己想再打開）</summary>

1. 新的邊界是 10 與 9 個字元，例如 `Abcdefghi1`（10 個，`True`）和 `Abcdefgh1`（9 個，`False`）。改完測試會看到 AC-02 紅燈，把 `>= 8` 改成 `>= 10` 後轉綠燈。注意 AC-03 到 AC-07 的輸入也只有 8 個字元，要一起加長，否則它們會因為「長度不夠」而通過，測不到原本要測的規則。
2. 能自動檢查的是 AC-01（只有一個 `#` 標題）、AC-03（剛好 4 個步驟）、AC-04（三個數字都出現）、AC-08（字數）；AC-02、AC-07 要人判斷，不寫成測試。請求範例：「請閱讀 spec.md，把 AC-01、AC-03、AC-04、AC-08 寫成 test_article.py，用 unittest 檢查 pomodoro.md。」刪掉第 4 步後應看到 `AssertionError: 3 != 4`。可對照[完成版測試](../examples/01-article/test_article.py)。這一題是「文章先寫好、測試後補」，不算 TDD，但能體會測試的另一個用途：**保護已經符合規格的成果**。

</details>

---

## ✅ 第 02 章自我檢查

- [ ] 能說出 Red、Green、Refactor 各自要做什麼，以及為什麼要先看到紅燈。
- [ ] 能分辨 `FAIL`（規則還沒做）和 `ERROR`（測試本身有問題）的差別。
- [ ] 會用 `assertTrue`、`assertFalse`、`assertEqual`、`assertRaises` 四種斷言。
- [ ] 完成範例 1，`password-rules` 顯示 `Ran 7 tests`、`OK`。
- [ ] 完成範例 2，`grade-rules` 顯示 `Ran 10 tests`、`OK`。

---

[← 上一頁：2-1 TDD 觀念](01-concepts.md)　｜　[📖 課程總目錄](../README.md)　｜　[下一頁：3-1 Spec Kit 觀念 →](../03-spec-kit/01-concepts.md)
