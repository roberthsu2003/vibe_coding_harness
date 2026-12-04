# 02　TDD：用測試推動實作

> ★★ 進階　｜　[← 01 先寫規格](01-sdd.md)　｜　[章節首頁](./)　｜　[03 GitHub Spec Kit →](03-spec-kit.md)

**這一站你會學到**怎麼把 `spec.md` 的驗收案例改寫成自動化測試，再用 **Red → Green → Refactor** 一小步一小步完成程式。範例二是一個 Python 密碼檢查函式。[Kent Beck 的 TDD 說明](https://newsletter.kentbeck.com/p/canon-tdd)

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

## 開始前：準備規格

在**一般終端機**建立這一題的資料夾，並在這裡啟動 `agy` 或 `opencode`：

```bash
mkdir -p ~/terminal-ai-labs/password-rules
cd ~/terminal-ai-labs/password-rules
```

TDD 的測試從哪裡來？從規格的驗收案例來。所以就算是程式題，也要先走一遍上一站的 SDD。請 AI 跟你釐清需求：

```text
我要做一個 Python 函式來檢查課堂練習的密碼規則。
請先列出需要我決定的問題，特別是長度邊界、字元範圍、輸入與回傳值。
等我回答後，建立 spec.md，寫出目標、範圍、規則與具體驗收案例。這一輪只建立規格。
```

本次練習的決定是：長度**至少 8 個字元**，且至少各含一個 `A–Z`、`a–z`、`0–9`；驚嘆號等其他字元可以出現並計入長度；回傳 `True` 或 `False`。整理出的驗收案例如下：

| 編號 | 輸入 | 預期 | 驗證的行為 |
| --- | --- | --- | --- |
| AC-01 | `Abcdefg1` | `True` | 剛好 8 個字元，三種必要字元都具備 |
| AC-02 | `Abcdef1` | `False` | 只有 7 個字元 |
| AC-03 | `abcdefg1` | `False` | 缺少大寫英文字母 |
| AC-04 | `ABCDEFG1` | `False` | 缺少小寫英文字母 |
| AC-05 | `Abcdefgh` | `False` | 缺少數字 |
| AC-06 | `Abcdef1!` | `True` | 驚嘆號可出現並計入長度 |
| AC-07 | `Abcdefg１` | `False` | 全形 `１` 不符合 `0–9` |

> **為什麼要剛好 8 和 7 這兩個案例？** 程式最常錯在邊界：`>` 和 `>=` 只差一個符號，`9` 個字元的測試抓不到這種錯，`8` 和 `7` 才抓得到。
>
> **為什麼每個案例只差一個條件？** 例如 `Abcdefg1` 和 `Abcdef1` 都有大寫、小寫、數字，只差長度。所以 AC-02 失敗時，你能確定問題出在長度判斷，而不是別的地方。

![追蹤 AC-02：規格要求 Abcdef1 回傳 False，任務安排長度測試，驗收時確認 7 個字元的輸入被拒絕](assets/sdd-acceptance.svg)

## 準備兩個起始檔案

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

## 第一輪：加上長度限制（AC-02）

### Red：先看到 7 個字元被錯誤接受

把下面的方法加到 `PasswordRuleTests` 類別裡，縮排和前一個 `def` 一樣：

```python
    def test_rejects_password_shorter_than_eight_characters(self):
        self.assertFalse(is_valid_password("Abcdef1"))
```

再跑一次測試。2 個測試中應有 1 個 `FAIL`，訊息是 `AssertionError: True is not false`。

> **為什麼要看清楚失敗的原因？** 這行訊息的意思是：「函式回傳了 `True`，但測試預期 `False`」，正好說明長度規則還沒做。如果看到的是 `ImportError` 或拼字錯誤，那是測試本身有問題，要先修好，再進入下一步。

### Green：只補上長度規則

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

## 第二輪：要求至少一個半形數字（AC-05）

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

## 用剩下的驗收案例完成規格

每個案例都照同一個節奏：**加測試 → 看它失敗 → 補程式 → 全部通過 → 需要就重構**。

| 案例 | 接下來怎麼做 |
| :--- | :--- |
| AC-03 `abcdefg1` | 先看到缺少大寫的測試失敗，再加 `string.ascii_uppercase` 判斷 |
| AC-04 `ABCDEFG1` | 同樣先看到失敗，再加 `string.ascii_lowercase` 判斷 |
| AC-06 `Abcdef1!` | 加入應該通過的案例，確認標點符號會計入長度 |
| AC-07 `Abcdefg１` | 加入應該拒絕的案例，確認全形數字不算 `0–9` |

你會發現 AC-06 和 AC-07 一加上去就通過了，因為目前的判斷剛好已經正確。

> **一加上就通過的測試，還要留著嗎？** 要。它現在通過，是因為你剛好用了 `string.digits`。未來有人把判斷改成 `character.isdigit()`，全形 `１` 就會被當成數字，這時 AC-07 會立刻變紅燈提醒你。測試保護的是**規格**，而不只是現在這版程式。

### 交給 AI 跑一輪

熟悉節奏後，可以請 AI 照同樣的步驟做。每次只交付一個驗收案例：

```text
請閱讀 spec.md，這一輪只做 AC-03。
先寫測試並執行，把失敗的原因告訴我；確認是因為規則還沒做才失敗後，再補程式並跑全部測試。
不要修改既有測試的預期結果。
```

> **為什麼要 AI 回報失敗原因？** 這樣你能確認它真的走了 Red 這一步，而不是先寫好程式再補測試。
>
> **為什麼要說「不要修改既有測試的預期結果」？** 測試失敗時，最省事的「修法」就是把測試改到通過。但測試代表規格，改測試等於偷偷改需求。

## 驗收與動手練習

1. 執行 `python3 -m unittest -v`，完成 AC-01 至 AC-07 後，應看到 `Ran 7 tests` 和 `OK`。
2. 對照[完成版函式](examples/02-password/password_check.py)和[完成版測試](examples/02-password/test_password_check.py)，找出每個驗收案例對應的測試。
3. 練習需求變更：先在 `spec.md` 把長度改成至少 10 個字元，更新 AC-01、AC-02 的輸入，再跑測試。看看測試如何指出要改的地方。

[← 上一站：SDD](01-sdd.md)　｜　[章節首頁](./)　｜　[下一站：GitHub Spec Kit →](03-spec-kit.md)
