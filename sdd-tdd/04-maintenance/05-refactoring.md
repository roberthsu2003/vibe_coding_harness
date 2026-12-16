# 4-5　只保留一份評分邏輯（約 10 分鐘）

在 v1.4，名冊和 CSV 報表都會判斷是否缺成績。下次新增規則時很容易只改到一邊。這次只整理內部寫法，輸出、順序與例外都要保持原樣。

```bash
changes="$PWD/sdd-tdd/examples/04-students"
lab=$(mktemp -d)
cp sdd-tdd/examples/03-grade/*.py "$lab/"
cd "$lab"
for version in 11 12 13 14; do
  git apply "$changes/$version-red.patch" "$changes/$version-green.patch"
done
grep -n 未評分 students.py report.py
python3 -B -m unittest -v
python3 -B -c 'from report import export_csv; print(export_csv([("陳,明",95),("林",""),("許",0)]))' > before.csv
```

先確認 18 項通過，兩個模組都含「未評分」。打開 `report.py`，找出哪段應交回 `grade_class`，哪段仍屬於 CSV 的責任。

```bash
cat "$changes/15-refactor.patch"
git apply "$changes/15-refactor.patch"
python3 -B -m unittest -v
python3 -B -c 'from report import export_csv; print(export_csv([("陳,明",95),("林",""),("許",0)]))' > after.csv
diff -u before.csv after.csv
grep -n 未評分 students.py report.py
```

**驗收**：仍為 18 項通過，`diff` 沒有輸出，只有名冊模組負責「未評分」。報表保留標題與 CSV 編碼。新寫法會先建立整班清單，若資料量很大，要再評估記憶體用量。

**想一想**：如果順便把欄名「等級」改成「成績」，就改變了對外介面。應另開變更單，確認使用報表的人是否能接受。

---

[← 上一頁](04-fix-bug.md) ｜ [課程總目錄](../README.md) ｜ [第 05 章 →](../05-real-project/README.md)
