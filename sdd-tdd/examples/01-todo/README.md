# 待辦清單｜從零開發與驗收

請在自己的空資料夾跟著情境開發。準備 Python 3.9 以上版本與文字編輯器。Windows 可將 `python3` 換成 `py`。

| 實作入口 | 這次遇到的問題 | 累計測試 |
| --- | --- | --- |
| [建立清單](../../01-sdd/03-project-maintenance.md) | 怎麼記住要買牛奶？買完如何標記？ | 1 → 2 |
| [優先順序](../../01-sdd/03-01-priority.md) | 如何辨認重要事項？三個等級夠用嗎？ | 6 → 8 |
| [截止日期](../../01-sdd/03-02-deadline.md) | 作業到底哪天要交？ | 12 |

本目錄的[規格](SPEC.md)、[計畫](PLAN.md)與[任務](TASKS.md)示範功能 001 的規劃寫法。全部實作後可對照完成版的[規格](solution/SPEC.md)、[計畫](solution/PLAN.md)、[任務](solution/TASKS.md)與[程式](solution/todo.py)。

## 用參考測試檢查自己的程式

把 [完成版測試](solution/test_todo.py) **複製**到 `todo-app`，將副本改名為 `reference_checks.py`，與自己的 `todo.py` 並排。保留自己寫的 `test_todo.py`。參考測試會在暫存資料夾啟動你的程式，每次指令都會重新讀取資料。

```sh
python3 -m unittest -v reference_checks
```

- 完成標記功能後，可先執行 `python3 -m unittest -v reference_checks -k core`。
- 完成功能 001 後，執行 `python3 -m unittest -v reference_checks -k test_001`，應通過 6 項。
- 完成功能 002 後，完整執行應看到 `Ran 12 tests` 與 `OK`。例如 `test_002_ac03` 失敗時，請回查[截止日期規格](solution/specs/002_deadline_spec.md)的清除案例。

## 直接試用完成版

在 `solution` 資料夾開啟終端機，從空清單開始操作。若已有資料，請將下方的 `1` 換成新增後顯示的編號。

```sh
python3 todo.py add "交作業" --priority 高 --due 2027-06-01
python3 todo.py edit 1 --priority 最高
python3 todo.py edit 1 --clear-due
python3 todo.py done 1
python3 todo.py list
```

最後一行應顯示 `1. [已完成] 交作業｜優先順序：最高｜截止日期：未設定`。

[⬅️ 範例總覽](../README.md) ｜ [🏠 章節總覽](../../01-sdd/README.md) ｜ [開始實作 ➔](../../01-sdd/03-project-maintenance.md)
