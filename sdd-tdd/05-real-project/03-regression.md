# 5-3　只改一行，為什麼四個測試失敗？

在 v1.4 的練習庫執行。先確認工作目錄乾淨。以下差異故意把 95 分以上的 A+ 寫成 A。預測只跑空白成績測試時會看到什麼。

```bash
git status --short
git apply "$changes/regression.patch"
git diff -- grade.py
python3 -B -m unittest test_students.ClassTests.test_blank_is_not_zero -v
python3 -B -m unittest -v
```

單項通過，整套卻有 4 項失敗。沿著資料流追查。

| 失敗的位置 | 為什麼會受影響 |
| --- | --- |
| 單筆評分的 95、100 | 門檻回傳了錯誤的字母 |
| 名冊的同名案例 | 第一位學生剛好考 95 |
| CSV 讀回測試 | 報表也使用 95 分，讀到 A |

這三處都指向同一條規則。若 AI 想把四個預期都改成 A，請它先指出哪一條需求取消了 A+。

## 復原未提交的練習差異

```bash
git apply -R --check "$changes/regression.patch"
git apply -R "$changes/regression.patch"
python3 -B -m unittest -v
git status --short
```

反向套用只撤回這個練習差異。若檢查失敗，先看 `git diff` 確認是否混入其他修改。預期 18 項通過，沒有待提交變更。

## v1.5　把重複判斷移回名冊

```bash
git apply "$changes/15-refactor.patch"
git diff -- report.py
python3 -B -m unittest -v
```

確認報表改為呼叫 `grade_class`，測試與規格都沒有改，18 項仍通過。需要逐字比較時，可參考 [4-5 的 CSV 比對](../04-maintenance/05-refactoring.md)。

```bash
git add report.py
git commit -m "v1.5 報表沿用名冊評分邏輯"
git tag v1.5
git log --oneline --decorate -6
```

現在只要名冊能選擇學期，報表就能沿用同一套規則。下一步要確保既有呼叫仍能正常工作。

---

[← 上一頁](02-evolution.md) ｜ [課程總目錄](../README.md) ｜ [下一頁 →](04-release.md)
