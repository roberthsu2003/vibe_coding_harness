# 02　TDD：用測試推動實作

> ★★ 進階　｜　[← 01 先寫規格](01-sdd.md)　｜　[章節首頁](./)　｜　[03 GitHub Spec Kit →](03-spec-kit.md)

**這一站你會學到**怎麼把 `spec.md` 的驗收案例改寫成自動化測試，再用 **Red → Green → Refactor** 一小步一小步完成程式。這一站接續 01 站的三個範例：

| 範例 | 這一站做什麼 |
| :---: | :--- |
| 二 | 密碼檢查：一步一步帶你跑完 Red → Green → Refactor |
| 三 | 成績等第：自己再跑一遍，並學會測試「應該出錯」的情況 |
| 一 | 番茄鐘文章：把能自動檢查的驗收案例寫成測試，看測試怎麼保護文章 |[Kent Beck 的 TDD 說明](https://newsletter.kentbeck.com/p/canon-tdd)

---

## 為什麼需要 TDD？

上一站的文章靠人工逐條核對。程式也可以這樣驗收，但有兩個問題：

- **程式會一改再改。** 每改一次都要重新手動試七種輸入，很快就會懶得試，然後漏掉。
- **改 A 會壞 B。** 修好「缺少數字」的判斷，可能不小心讓「長度」的判斷失效，你卻沒發現。

TDD 把每條驗收案例寫成**一段會自己執行的檢查程式（測試）**。之後不管改了什麼，一條指令就能在幾秒內重跑全部驗收。而且順序是**先寫測試、再寫程式**：

| 階段 | 你要做什麼 | 為什麼 |
| :--- | :--- | :--- |
| **Red（紅燈）** | 先寫一個新測試，執行後看到它失敗 | 證明這個測試真的抓得到「功能還沒做」。一個從來沒失敗過的測試，可能什麼都沒在檢查 |
| **Green（綠燈）** | 只補上足以讓測試通過的程式，跑到全部通過 | 每一行程式都有測試在保護，不會多寫用不到的東西 |
| **Refactor（重構）** | 在全部通過的狀態下整理程式，再跑一次測試 | 有測試當安全網，可以放心改寫法；只要還是綠燈，就代表行為沒變 |

---

## 範例二：密碼規則檢查

### 開始前：回到範例二的資料夾

在**一般終端機**進入 01 站建立的資料夾，裡面應該已經有 `spec.md`、`plan.md`、`tasks.md`：

```bash
cd ~/terminal-ai-labs/password-rules
ls
```

還沒做 01 站的話，先回去完成[範例二的規格](01-sdd.md#範例二python-密碼規則檢查)。

> **為什麼一定要先有規格？** TDD 的測試從驗收案例來。沒有規格就寫測試，等於邊寫邊決定需求，測試只會反映你當下的猜測。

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

### 準備兩個起始檔案

建立 `password_check.py`。這個起始版本**故意接受所有輸入**：

```python
def is_valid_password(password: str) -> bool:
    return True
```

> **為什麼要先寫一個「錯的」函式？** 如果檔案或函式根本不存在，測試會因為 `ImportError` 失敗，那是「找不到東西」，不是「規則沒做」。先讓函式存在，接下來看到的失敗才會是你想看的那種：規則還沒實作。

建立同層的 `test_password_check.py`，先放一個合格案例（AC-01）。`assertTrue` 會檢查結果是不是 `True`；等一下用到的 `assertFalse` 則檢查是不是 `False`。

```python
import unittest

from password_check import is_valid_password


class PasswordRuleTests(unittest.TestCase):
    def test_accepts_valid_password_at_minimum_length(self):
        self.assertTrue(is_valid_password("Abcdefg1"))
```

在**一般終端機**執行測試，確認看到 `Ran 1 test` 和 `OK`：

```bash
python3 -m unittest -v
```

> **為什麼要先跑一次？** 確認環境沒問題：Python 找得到檔案、測試有被執行。看到 `Ran 0 tests` 就代表檔名或資料夾不對，這時先修環境，免得之後把環境問題誤當成程式問題。

### 第一輪：加上長度限制（AC-02）

#### Red：先看到 7 個字元被錯誤接受

把下面的方法加到 `PasswordRuleTests` 類別裡，縮排和前一個 `def` 一樣：

```python
    def test_rejects_password_shorter_than_eight_characters(self):
        self.assertFalse(is_valid_password("Abcdef1"))
```

再跑一次測試。2 個測試中應有 1 個 `FAIL`，訊息是 `AssertionError: True is not false`。

> **為什麼要看清楚失敗的原因？** 這行訊息的意思是：「函式回傳了 `True`，但測試預期 `False`」，正好說明長度規則還沒做。如果看到的是 `ImportError` 或拼字錯誤，那是測試本身有問題，要先修好，再進入下一步。

#### Green：只補上長度規則

把函式改成：

```python
def is_valid_password(password: str) -> bool:
    return len(password) >= 8
```

再跑測試，2 個都通過。

> **為什麼不一次把所有規則寫完？** 一次只補一條規則，萬一測試失敗，你只需要檢查剛剛改的那一行。一次寫完全部規則，壞掉時就得在整段程式裡找問題。
>
> **為什麼要跑「全部」測試，而不只跑新的？** 要確認新加的程式沒有弄壞 AC-01。這就是 TDD 能抓到「改 A 壞 B」的原因。

這一步的判斷式已經很簡單，不用重構，直接進入下一輪。

### 第二輪：要求至少一個半形數字（AC-05）

![第二輪的 TDD 循環：少了數字的測試先失敗，補規則後 3 個測試都通過，重構後再跑一次，接著挑下一項行為](assets/tdd-cycle.svg)

**Red**。加入 AC-05 的測試。`Abcdefgh` 有 8 個字元、也有大小寫，唯獨缺少數字。再跑測試，3 個中應有 1 個失敗。

```python
    def test_rejects_missing_digit(self):
        self.assertFalse(is_valid_password("Abcdefgh"))
```

**Green**。在函式裡加上 `0` 到 `9` 的檢查，再跑測試，3 個都通過。

```python
def is_valid_password(password: str) -> bool:
    has_digit = any("0" <= character <= "9" for character in password)
    return len(password) >= 8 and has_digit
```

**Refactor**。`"0" <= character <= "9"` 要想一下才看得懂。改用標準函式庫的 `string.digits`（內容就是 `0123456789`），一眼就能看出在檢查數字。改完再跑一次測試，確認仍全部通過。

```python
from string import digits


def is_valid_password(password: str) -> bool:
    has_digit = any(character in digits for character in password)
    return len(password) >= 8 and has_digit
```

> **為什麼要等到綠燈才重構？** 重構的目標是「行為不變、寫法變好」。只有在全部通過的狀態下開始，改完後再看到綠燈，才能證明行為真的沒變。如果在紅燈時邊修功能邊整理，失敗時就分不出是哪一個改動造成的。

### 用剩下的驗收案例完成規格

每個案例都照同一個節奏：**加測試 → 看它失敗 → 補程式 → 全部通過 → 需要就重構**。

| 案例 | 接下來怎麼做 |
| :--- | :--- |
| AC-03 `abcdefg1` | 先看到缺少大寫的測試失敗，再加 `string.ascii_uppercase` 判斷 |
| AC-04 `ABCDEFG1` | 同樣先看到失敗，再加 `string.ascii_lowercase` 判斷 |
| AC-06 `Abcdef1!` | 加入應該通過的案例，確認標點符號會計入長度 |
| AC-07 `Abcdefg１` | 加入應該拒絕的案例，確認全形數字不算 `0–9` |

你會發現 AC-06 和 AC-07 一加上去就通過了，因為目前的判斷剛好已經正確。

> **一加上就通過的測試，還要留著嗎？** 要。它現在通過，是因為你剛好用了 `string.digits`。未來有人把判斷改成 `character.isdigit()`，全形 `１` 就會被當成數字，這時 AC-07 會立刻變紅燈提醒你。測試保護的是**規格**，而不只是現在這版程式。

#### 交給 AI 跑一輪

熟悉節奏後，可以請 AI 照同樣的步驟做。每次只交付一個驗收案例：

```text
請閱讀 spec.md，這一輪只做 AC-03。
先寫測試並執行，把失敗的原因告訴我；確認是因為規則還沒做才失敗後，再補程式並跑全部測試。
不要修改既有測試的預期結果。
```

> **為什麼要 AI 回報失敗原因？** 這樣你能確認它真的走了 Red 這一步，而不是先寫好程式再補測試。
>
> **為什麼要說「不要修改既有測試的預期結果」？** 測試失敗時，最省事的「修法」就是把測試改到通過。但測試代表規格，改測試等於偷偷改需求。

對照[完成版函式](examples/02-password/password_check.py)和[完成版測試](examples/02-password/test_password_check.py)，找出每個驗收案例對應的測試。完成後執行 `python3 -m unittest -v`，應看到 `Ran 7 tests` 和 `OK`。

---

## 範例三：成績等第

同樣的節奏，換一題自己跑。這一題會多學兩種測試寫法：檢查回傳值「等於」某個值，以及檢查程式「應該出錯」。

### 開始前：準備起始檔案

```bash
cd ~/terminal-ai-labs/grade-rules
```

建立 `grade.py`，一樣先放一個**故意不完整**的版本，讓函式存在：

```python
def score_to_grade(score: int) -> str:
    return "A"
```

建立 `test_grade.py`，先放 AC-01。`assertEqual(實際值, 預期值)` 會檢查兩者是否相等：

```python
import unittest

from grade import score_to_grade


class ScoreToGradeTests(unittest.TestCase):
    def test_full_score_is_a(self):
        self.assertEqual(score_to_grade(100), "A")
```

執行 `python3 -m unittest -v`，確認 `Ran 1 test` 和 `OK`。

### 第一輪：分出 A 和 B（AC-03）

**Red**。加入 89 分的測試，執行後會看到 `AssertionError: 'A' != 'B'`，意思是「拿到 `'A'`，但預期 `'B'`」。

```python
    def test_eighty_nine_is_b(self):
        self.assertEqual(score_to_grade(89), "B")
```

**Green**。只補上剛好能區分 A 和 B 的程式：

```python
def score_to_grade(score: int) -> str:
    if score >= 90:
        return "A"
    return "B"
```

> **為什麼明知道還有 C、D、F，現在只寫到 B？** 目前的測試只要求 A 和 B。多寫的程式沒有測試保護，寫錯了也不會有人發現。等下一個測試要求 C，再寫 C。

接著加入 AC-02（90 分是 A）。它一加上就通過，因為 `>= 90` 剛好寫對了。

> **為什麼還要加 AC-02？** 如果有人把 `>=` 改成 `>`，89 分的測試照樣通過，只有 90 分的測試會變紅燈。這條測試是專門用來守住邊界的。

### 第二輪：補上 C、D、F（AC-04 到 AC-08）

照同樣的方式，一次加一個測試：

| 加入的測試 | 結果 | 接著做什麼 |
| :--- | :--- | :--- |
| AC-04 `80 → "B"` | 一加就通過 | 目前 90 分以下都回傳 B，剛好正確，不用改程式 |
| AC-05 `70 → "C"` | 紅燈：`'B' != 'C'` | 加上 `score >= 80` 回傳 B，其餘回傳 C |
| AC-06 `60 → "D"` | 紅燈：`'C' != 'D'` | 加上 `score >= 70` 回傳 C，其餘回傳 D |
| AC-07 `59 → "F"` | 紅燈：`'D' != 'F'` | 加上 `score >= 60` 回傳 D，其餘回傳 F |
| AC-08 `0 → "F"` | 一加就通過 | 不用改程式，留著守住最低分 |

做完 AC-04 到 AC-08 後，程式大概長這樣：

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

### 第三輪：拒絕不合理的分數（AC-09、AC-10）

**Red**。測試「應該出錯」要用 `assertRaises`。下面的寫法表示：`with` 裡面那行一定要拋出 `ValueError`，沒有拋出就算失敗。

```python
    def test_rejects_score_above_one_hundred(self):
        with self.assertRaises(ValueError):
            score_to_grade(101)
```

執行後會看到 `AssertionError: ValueError not raised`：目前 101 分會得到 `"A"`，沒有出錯。

**Green**。在函式最前面加上範圍檢查，再加入 AC-10（`-1`）的測試確認也會被拒絕：

```python
    if not 0 <= score <= 100:
        raise ValueError("score must be between 0 and 100")
```

> **為什麼「會出錯」也要測試？** 「101 分得到 A」不會讓程式當掉，所以平常很難發現。只有寫成測試，這種「安靜的錯誤」才會在每次執行時被抓出來。

### Refactor：把一長串 if 整理成表格

全部 10 個測試都通過後，四個長得差不多的 `if` 可以整理成一張「下限 → 等第」的表格。改完再跑一次測試，確認仍然是 `Ran 10 tests` 和 `OK`。

```python
def score_to_grade(score: int) -> str:
    if not 0 <= score <= 100:
        raise ValueError("score must be between 0 and 100")
    for minimum, grade in ((90, "A"), (80, "B"), (70, "C"), (60, "D")):
        if score >= minimum:
            return grade
    return "F"
```

> **為什麼這次值得重構？** 等第的分數線都集中在一行，之後要改成「85 分以上 A」，只要改一個數字。而 10 個測試會確認改寫前後的結果完全一樣。

對照[完成版函式](examples/03-grade/grade.py)和[完成版測試](examples/03-grade/test_grade.py)。

---

## 範例一：文章的自動檢查

01 站的番茄鐘文章是靠人工逐條核對。其中有幾條驗收案例只是在數數量、找字句，其實可以交給測試：

| 驗收案例 | 能自動檢查嗎？ | 原因 |
| :--- | :---: | :--- |
| AC-01 只有一個 `#` 標題，含「番茄鐘」 | 可以 | 數開頭是 `# ` 的行 |
| AC-03 剛好 4 個編號步驟 | 可以 | 數開頭是 `1.`、`2.`……的行 |
| AC-04 寫出 25、5、15 到 30 分鐘 | 可以 | 搜尋這些字句 |
| AC-08 300 到 600 字 | 可以 | 計算字數 |
| AC-02 第一段說清楚番茄鐘是什麼 | 不行 | 「說清楚」要人判斷 |
| AC-07 結尾給一個今天就能做的行動 | 不行 | 要讀懂內容才能判斷 |

### 試試看

進入 01 站的文章資料夾，請 AI 寫測試：

```bash
cd ~/terminal-ai-labs/sdd-article
```

```text
請閱讀 spec.md，把 AC-01、AC-03、AC-04、AC-08 寫成 test_article.py，用 unittest 檢查 pomodoro.md。
其他需要人判斷的驗收案例不用寫成測試。
```

執行 `python3 -m unittest -v`，4 個測試應該都通過。接著**故意弄壞文章**：刪掉「怎麼開始」裡的第 4 步，再跑一次測試。你會看到 AC-03 失敗，顯示 `AssertionError: 3 != 4`。看完再把第 4 步加回去。

> **為什麼文章寫好了才補測試，不算 TDD？** 沒錯，這一題是「先寫文章、後寫測試」。重點在體會測試的另一個用途：**保護已經符合規格的成果**。之後你或 AI 修改文章時，一跑測試就知道有沒有不小心改壞結構。
>
> **為什麼不全部自動化？** 「說得清不清楚」只能靠人判斷。自動檢查能做的就交給測試，剩下的仍然照 01 站逐條核對。

可以對照[完成版測試](examples/01-article/test_article.py)。

---

## 三個範例比一比

| | 範例二：密碼 | 範例三：等第 | 範例一：文章 |
| :--- | :--- | :--- | :--- |
| 主要的斷言 | `assertTrue`、`assertFalse` | `assertEqual`、`assertRaises` | `assertEqual`、`assertIn` |
| 測試從何而來 | 規格的每一條驗收案例 | 規格的每一條驗收案例 | 只取能自動判斷的驗收案例 |
| 先寫測試嗎？ | 是，Red → Green → Refactor | 是，Red → Green → Refactor | 文章先寫好，測試用來防止改壞 |

## 驗收與動手練習

1. 在 `password-rules` 執行 `python3 -m unittest -v`，應看到 `Ran 7 tests` 和 `OK`。
2. 在 `grade-rules` 執行同一條指令，應看到 `Ran 10 tests` 和 `OK`。
3. 在 `sdd-article` 執行同一條指令，應看到 4 個測試通過。
4. 練習需求變更：把密碼長度改成至少 10 個字元。先改 `spec.md` 的 AC-01、AC-02，再改測試，看測試如何指出程式要改的地方。

[← 上一站：SDD](01-sdd.md)　｜　[章節首頁](./)　｜　[下一站：GitHub Spec Kit →](03-spec-kit.md)
