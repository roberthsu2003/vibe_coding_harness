# 4-1　接手專案，從一筆資料追到輸出（約 10 分鐘）

老師問「為什麼 89 分只有 B？」先用[接手專案提示詞](../templates/ai-prompts.md)讓 AI 列出可查證的事實。對陌生專案，先閱讀測試與設定，確認不會連到正式服務，再執行測試。

## 找出目前版本

在教材根目錄檢查工作狀態，再複製範例。看到其他人的修改時先記下，避免一併提交或覆蓋。

```bash
git status --short
lab=$(mktemp -d)
cp sdd-tdd/examples/03-grade/*.py "$lab/"
cd "$lab"
grep -n score_to_grade *.py
python3 -B -m unittest -v
python3 -B -c 'from grade import score_to_grade as grade; print(grade(89), grade(90))'
```

## 寫下交接摘要

| 要查的問題 | 這個版本的證據 |
| --- | --- |
| 從哪裡呼叫？ | `test_grade.py` 匯入 `grade.py` 的 `score_to_grade`，副本沒有其他應用程式入口 |
| 89 分怎麼算？ | 先檢查範圍，再由高往低比對門檻。89 未達 90，符合 80，因此印出 `B A` |
| 怎麼知道沒有改壞？ | 10 項測試通過，包含 89、90、負分與超過 100 |
| 還不知道什麼？ | 測試只能證明目前的約定，無法證明老師想調整規則，也無法排除外部使用者 |

**練習**：若老師其實要把 89 分調成 A，哪些地方需要更新？先填[變更單](../templates/change-request.md)，至少列出 88、89、90。若老師只問原因，解釋現行規則就能結案。

在較大的專案也要找設定檔、API、排程與匯出程式。若缺少測試，先把已確認要保留的輸入與輸出寫成通過的測試，再開始改。

---

[← 上一頁](README.md) ｜ [課程總目錄](../README.md) ｜ [下一頁 →](02-add-feature.md)
