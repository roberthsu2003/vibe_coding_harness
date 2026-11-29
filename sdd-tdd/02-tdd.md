# 02　TDD：用測試推動實作

> ★★ 進階　｜　[← 01 先寫出可驗收的規格](01-sdd.md)　｜　[章節首頁](./)　｜　[03 GitHub Spec Kit →](03-spec-kit.md)

**這一站你會學到**如何把 `spec.md` 裡的驗收案例改寫成自動化測試，透過 **Red → Green → Refactor** 完成密碼檢查函式。[Kent Beck 的 TDD 說明](https://newsletter.kentbeck.com/p/canon-tdd)

| 階段 | 你要看到什麼 |
| :--- | :--- |
| **Red（紅燈）** | 新測試跑得起來，且因為預期行為尚未實作而失敗 |
| **Green（綠燈）** | 以足以通過新測試的實作補上行為，新舊測試都通過 |
| **Refactor（重構）** | 視需要改善程式結構，再跑測試確認行為一致 |

---

## 開始前：準備兩個檔案

接續第 01 站，在**一般終端機**進入練習資料夾：

```bash
cd ~/terminal-ai-labs/password-rules
```

建立 `password_check.py`。這個起始版本先接受所有輸入，讓你能看出測試何時抓到缺的規則。

```python
def is_valid_password(password: str) -> bool:
    return True
```

建立同層的 `test_password_check.py`，先放一個合格案例（AC-01）。`assertTrue` 會檢查結果是否為真，下一步的 `assertFalse` 則會檢查結果是否為假。

```python
import unittest

from password_check import is_valid_password


class PasswordRuleTests(unittest.TestCase):
    def test_accepts_valid_password_at_minimum_length(self):
        self.assertTrue(is_valid_password("Abcdefg1"))
```

每次改完程式或測試，都在**一般終端機**執行同一條指令。現在先確認它找到並通過 1 個測試。

```bash
python3 -m unittest -v
```

## 1. 第一輪：加上長度限制

### Red：先觀察 7 個字元被錯誤接受

把下面的方法加到 `test_password_check.py` 的 `PasswordRuleTests` 類別裡，縮排和前一個 `def` 一樣。這是 AC-02。

```python
    def test_rejects_password_shorter_than_eight_characters(self):
        self.assertFalse(is_valid_password("Abcdef1"))
```

再跑一次測試。這一輪共 2 個測試，應有 1 個 `FAIL`。`AssertionError: True is not false` 表示目前的函式接受了只有 7 個字元的輸入。若看到 `ImportError` 或 `Ran 0 tests`，先檢查工作資料夾與檔名，等到看見這項斷言失敗再進入下一步。

### Green：補上長度規則

把 `password_check.py` 的函式改成以下版本，再跑測試。預期 2 個都通過。

```python
def is_valid_password(password: str) -> bool:
    return len(password) >= 8
```

這一步只有一個清楚的判斷式，可以直接進入下一輪。

## 2. 第二輪：要求至少一個半形數字

![第二輪的 TDD 循環：少了數字的測試先失敗，補規則後 3 個測試都通過，重構後再跑一次，接著挑下一項行為](assets/tdd-cycle.svg)

**Red**。在同一個測試類別加入 AC-05 的方法。它有 8 個字元，也有大小寫英文字母，唯獨缺少數字。再跑測試，預期 3 個測試中有 1 個失敗。

```python
    def test_rejects_missing_digit(self):
        self.assertFalse(is_valid_password("Abcdefgh"))
```

**Green**。在函式裡加上 `0` 到 `9` 的檢查，再跑測試，預期 3 個都通過。

```python
def is_valid_password(password: str) -> bool:
    has_digit = any("0" <= character <= "9" for character in password)
    return len(password) >= 8 and has_digit
```

**Refactor**。用標準函式庫的 `string.digits` 表示同一組字元，讓判斷式直接顯示是在查這組數字。再跑一次測試確認仍全部通過。

```python
from string import digits


def is_valid_password(password: str) -> bool:
    has_digit = any(character in digits for character in password)
    return len(password) >= 8 and has_digit
```

## 3. 用剩下的驗收案例完成規格

| 案例 | 接下來怎麼做 |
| :--- | :--- |
| AC-03 `abcdefg1` | 先確認測試抓到缺少大寫字母的輸入，再加 `string.ascii_uppercase` 判斷 |
| AC-04 `ABCDEFG1` | 重跑一輪，先觀察失敗，再加 `string.ascii_lowercase` 判斷 |
| AC-06 `Abcdef1!` | 加入應通過的案例，確認標點符號會計入長度 |
| AC-07 `Abcdefg１` | 加入應拒絕的案例，確認全形數字沒有被算進 `0–9` |

有些邊界案例在第一次加入時就會通過，例如目前的數字判斷已經排除全形數字。這些測試可以保留下來，日後有人改判斷式時，測試就能保護原本的規格。

### 交給 AI 跑一輪

可以在 `agy` 或 `opencode` 的對話框使用這個提示，每次只交付一個驗收案例：

```text
請閱讀 spec.md。這一輪只做 AC-03。
先新增「缺少大寫」的測試，執行 python3 -m unittest -v，回報失敗的測試名稱與原因。
確認失敗來自尚未實作的規則後，再補上最小實作並重跑全部測試。
最後列出改過的檔案、失敗與通過的測試結果。既有測試的預期值請保留。
```

## 驗收與動手練習

1. 在練習資料夾執行 `python3 -m unittest -v`，完成 AC-01 至 AC-07 後，應看到 `Ran 7 tests` 和 `OK`。
2. 對照[完成版函式](examples/password_check.py)和[完成版測試](examples/test_password_check.py)，找出每個驗收案例對應的測試。也可以從教材根目錄執行 `python3 -m unittest discover -s sdd-tdd/examples -v`，直接跑完成版。
3. 想練習需求變更時，先在 `spec.md` 把長度調成至少 10 個字元，更新受影響的邊界案例，再觀察新測試如何指出要改的地方。

[← 上一站：SDD](01-sdd.md)　｜　[章節首頁](./)　｜　[下一站：GitHub Spec Kit →](03-spec-kit.md)
