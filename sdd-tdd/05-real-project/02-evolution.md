# 5-2　讓成績系統逐版成長

沿用 5-1 的練習庫。每一版先看需求，再讀 red 差異、執行測試、分析失敗，最後看 green。**每次看到非預期錯誤就先停下來，全部通過才提交。**

## v1.1　改變規則

先填[變更單](../templates/change-request.md)。100 的預期要更新，94 與 95 分別測到新門檻兩側。90 仍是 A。

```bash
echo 'v1.1 95–100 改為 A+，90–94 維持 A。' >> spec.md
cat "$changes/11-red.patch"
git apply "$changes/11-red.patch"
python3 -B -m unittest -v
```

12 項中 95、100 失敗。調整由高到低的門檻。

```bash
git apply "$changes/11-green.patch"
python3 -B -m unittest -v
git diff
git add spec.md grade.py test_grade.py
git commit -m "v1.1 新增 A+ 並保護 94 分邊界"
```

## v1.2　新增名冊

新增 `grade_class(rows)`，每筆資料是一組姓名和整數分數。用清單保留順序與同名者。空名冊應回傳空清單。

```bash
echo 'v1.2 逐人轉換，保留同名與順序，空名冊回傳空清單，越界中止。' >> spec.md
cat "$changes/12-red.patch"
git apply "$changes/12-red.patch"
python3 -B -m unittest -v
```

15 項中 2 項失敗。暫時回傳空清單已滿足空名冊，仍無法處理有效資料或報錯。

```bash
git apply "$changes/12-green.patch"
python3 -B -m unittest -v
git add spec.md students.py test_students.py
git diff --cached
git commit -m "v1.2 支援全班與同名學生"
```

## v1.3　修正空白成績

老師確認漏記的名冊約定。先用[錯誤回報](../templates/bug-report.md)記錄空字串和零分的差別。

```bash
echo 'v1.3 名冊收到空字串顯示未評分，整數 0 仍為 F。' >> spec.md
cat "$changes/13-red.patch"
git apply "$changes/13-red.patch"
python3 -B -m unittest -v
```

16 項中 1 項發生 TypeError。修正名冊輸入，保持單筆評分函式的數字契約。

```bash
git apply "$changes/13-green.patch"
python3 -B -m unittest -v
git add spec.md students.py test_students.py
git commit -m "v1.3 區分未評分與零分"
```

## v1.4　匯出 CSV

教務處希望用試算表讀取名冊。用含逗號的姓名測試，讀回 CSV 後應仍是兩欄。這版刻意保留重複判斷，下一頁再整理。

```bash
echo 'v1.4 export_csv 回傳 CSV 文字，標題為姓名、等級。空表只有標題，姓名可含逗號。' >> spec.md
cat "$changes/14-red.patch"
git apply "$changes/14-red.patch"
python3 -B -m unittest -v
```

18 項中兩個報表測試失敗。完成後確認第一欄的逗號用雙引號包住。

```bash
git apply "$changes/14-green.patch"
python3 -B -m unittest -v
python3 -B -c 'from report import export_csv; print(export_csv([("陳,小明",95),("李","")]))'
git add spec.md report.py test_report.py
git diff --cached
git commit -m "v1.4 匯出含標題的 CSV"
git status --short
```

工作目錄應乾淨。若剛才只看 `git diff`，可能漏掉尚未追蹤的新檔案。用 `git status --short` 搭配暫存區差異再確認。

---

[← 上一頁](01-create-project.md) ｜ [課程總目錄](../README.md) ｜ [下一頁 →](03-regression.md)
