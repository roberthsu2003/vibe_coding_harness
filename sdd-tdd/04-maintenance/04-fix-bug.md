# 4-4　空白成績不等於零分（約 15 分鐘）

老師回報「名冊有一格空白就不能算」。訪談後確認輸入端以空字串 `""` 表示缺成績，應保留學生並顯示「未評分」。整數 0 仍是 F。這是名冊匯入時漏掉的約定，先在[錯誤回報](../templates/bug-report.md)補記。若業務方以前從未要求支援空白，就要先當作需求變更討論。

## 重現

```bash
changes="$PWD/sdd-tdd/examples/04-students"
lab=$(mktemp -d)
cp sdd-tdd/examples/03-grade/*.py "$lab/"
cd "$lab"
for version in 11 12; do
  git apply "$changes/$version-red.patch" "$changes/$version-green.patch"
done
python3 -B -m unittest -v
git apply "$changes/13-red.patch"
python3 -B -m unittest -v
```

原來 15 項通過。加入 `test_blank_is_not_zero` 後出現 1 個 ERROR。從 traceback 最後幾行往回讀，會看到空字串被傳到數字範圍比較，造成 TypeError。這裡的 ERROR 來自待修的程式，若遇到 ImportError，先檢查前面的版本有沒有套好。

## 修正輸入的處理位置

```bash
cat "$changes/13-green.patch"
git apply "$changes/13-green.patch"
python3 -B -m unittest test_students.ClassTests.test_blank_is_not_zero -v
python3 -B -m unittest -v
```

**驗收**：單項與全部 16 項皆通過。名冊層只攔截空字串。若寫成 `if not score`，0 也會變成「未評分」。新的測試把兩筆資料放在一起，正好能抓出這種錯。

**延伸**：只有空格的字串是否算缺成績？先詢問資料提供者，避免順手改動尚未確認的規則。

---

[← 上一頁](03-change-feature.md) ｜ [課程總目錄](../README.md) ｜ [下一頁 →](05-refactoring.md)
