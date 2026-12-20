# 2-1　TDD：先寫測試，再寫程式

> 📍 第 02 章：TDD 測試驅動開發（第 1 / 2 頁：觀念篇）

**這一頁你會學到**：為什麼程式光靠人工驗收不夠、Red → Green → Refactor 三個階段各自的用意，以及實作篇會用到的 `unittest` 基本寫法。

---

## 1. 為什麼人工驗收不夠？

第 01 章的文章靠人工逐條核對。程式也可以這樣驗收，但有兩個問題：

- **程式會一改再改**：每改一次都要重新手動試七種輸入，很快就會懶得試，然後漏掉。
- **改 A 會壞 B**：修好「缺少數字」的判斷，可能不小心讓「長度」的判斷失效，你卻沒發現。

**TDD（Test-Driven Development，測試驅動開發）** 把每條驗收案例寫成**一段會自己執行的檢查程式（測試）**。之後不管改了什麼，一條指令就能在幾秒內重跑全部驗收。

> [!TIP]
> **SDD 與 TDD 怎麼接起來？** 規格裡的「輸入 `Abcdef1` → 預期 `False`」，寫成測試就是一行 `self.assertFalse(is_valid_password("Abcdef1"))`。驗收案例表的每一列，就是一個測試。

---

## 2. Red → Green → Refactor

TDD 的順序是**先寫測試、再寫程式**，一次只做一條驗收案例，每一輪都走三個階段：

![TDD 循環範例：少了數字的測試先失敗，補規則後 3 個測試都通過，重構後再跑一次，接著挑下一項行為](../assets/tdd-cycle.svg)

| 階段 | 你要做什麼 | 為什麼 |
| :--- | :--- | :--- |
| **Red（紅燈）** | 先寫一個新測試，執行後看到它失敗 | 證明這個測試真的抓得到「功能還沒做」。從來沒失敗過的測試，可能什麼都沒在檢查 |
| **Green（綠燈）** | 只補上足以讓測試通過的程式，跑到全部通過 | 每一行程式都有測試在保護，不會多寫用不到的東西 |
| **Refactor（重構）** | 在全部通過的狀態下整理程式，再跑一次測試 | 有測試當安全網，可以放心改寫法；只要還是綠燈，就代表行為沒變 |

### 三個常被問的問題

| 問題 | 答案 |
| :--- | :--- |
| **為什麼不一次把所有規則寫完？** | 一次只補一條，測試失敗時只要看剛改的那一行；一次寫完，壞掉時就得在整段程式裡找問題 |
| **為什麼每次都跑「全部」測試？** | 要確認新加的程式沒有弄壞舊的規則，這就是 TDD 能抓到「改 A 壞 B」的原因 |
| **一加上就通過的測試，還要留著嗎？** | 要。它現在通過是剛好寫對，未來有人改壞時它會立刻變紅燈。測試保護的是**規格**，不只是現在這版程式 |

> [!WARNING]
> **測試失敗時，不能把測試改到通過。** 測試代表規格，改測試的預期結果等於偷偷改需求。請 AI 實作時，記得加一句「不要修改既有測試的預期結果」。

---

## 3. `unittest` 基本寫法

實作篇使用 Python 內建的 `unittest`，不用另外安裝。一份測試檔長這樣：

```python
import unittest

from password_check import is_valid_password      # 匯入要測試的函式


class PasswordRuleTests(unittest.TestCase):         # 測試類別要繼承 unittest.TestCase
    def test_accepts_valid_password_at_minimum_length(self):   # 方法名稱以 test_ 開頭
        self.assertTrue(is_valid_password("Abcdefg1"))
```

實作篇會用到四種**斷言（Assertion）**，也就是「檢查結果對不對」的寫法：

| 斷言 | 意思 | 範例 |
| :--- | :--- | :--- |
| `assertTrue(x)` | `x` 應該是 `True` | `self.assertTrue(is_valid_password("Abcdefg1"))` |
| `assertFalse(x)` | `x` 應該是 `False` | `self.assertFalse(is_valid_password("Abcdef1"))` |
| `assertEqual(實際, 預期)` | 兩者應該相等 | `self.assertEqual(score_to_grade(89), "B")` |
| `assertRaises(錯誤類型)` | 裡面那行應該拋出這種錯誤 | `with self.assertRaises(ValueError):` |

### 怎麼執行測試、怎麼看結果？

在**一般終端機**、測試檔所在的資料夾執行：

```bash
python3 -m unittest -v
```

| 看到的訊息 | 意思 | 接下來 |
| :--- | :--- | :--- |
| `Ran 3 tests` … `OK` | 3 個測試全部通過（綠燈） | 可以重構，或進入下一輪 |
| `FAIL` … `AssertionError: True is not false` | 函式回傳 `True`，但測試預期 `False`（紅燈） | 這是你想看到的 Red，去補程式 |
| `ERROR` … `ImportError` | 找不到檔案或函式 | 測試本身有問題，先修好檔名或函式名稱 |
| `Ran 0 tests` | 一個測試都沒跑到 | 檢查目前資料夾，以及測試檔名是否以 `test_` 開頭 |

> [!IMPORTANT]
> **紅燈要「紅得對」**：Red 階段的失敗應該是 `FAIL` 加上 `AssertionError`，代表「規則還沒做」。如果看到的是 `ERROR` 或 `ImportError`，那是測試寫錯了，不算 Red。

---

[← 上一頁：1-3 專案的持續開發與維護](../01-sdd/03-project-maintenance.md)　｜　[📖 課程總目錄](../README.md)　｜　[下一頁：2-2 動手跑 TDD →](02-hands-on.md)
