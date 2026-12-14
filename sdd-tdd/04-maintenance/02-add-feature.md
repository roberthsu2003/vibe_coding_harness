# 4-2　新增全班成績功能（約 15 分鐘）

「能不能一次算全班？」先確認要算平均還是逐人轉換、同名怎麼辦、遇到錯誤要跳過還是停止。本例採逐人轉換，保留順序和同名資料，超出範圍就讓整次呼叫拋出 ValueError。空名冊回傳空清單。本次只處理整數分數，沿用已支援 A+ 的 v1.1。

## 先讀測試

```bash
changes="$PWD/sdd-tdd/examples/04-students"
lab=$(mktemp -d)
cp sdd-tdd/examples/03-grade/*.py "$lab/"
cd "$lab"
git apply "$changes/11-red.patch" "$changes/11-green.patch"
python3 -B -m unittest -v
cat "$changes/12-red.patch"
```

預期 12 項通過。試想如果用姓名當字典的鍵，第二位「林」會不會蓋掉第一位？把這個風險寫進[功能規格](../templates/spec-template.md)。

## 從可呼叫的空函式開始

```bash
git apply "$changes/12-red.patch"
python3 -B -m unittest -v
```

暫時回傳空清單的函式已能通過空名冊案例，但同名與超出範圍兩項失敗。先自行想想如何沿用 `score_to_grade`，再看答案。

```bash
cat "$changes/12-green.patch"
git apply "$changes/12-green.patch"
python3 -B -m unittest -v
```

**驗收**：15 項通過。新增的 `students.py` 逐筆呼叫原函式，評分門檻仍只存在 `grade.py`。挑戰自己加入「第二筆才出現負分」的測試，確認例外會傳回呼叫端。

---

[← 上一頁](01-project-analysis.md) ｜ [課程總目錄](../README.md) ｜ [下一頁 →](03-change-feature.md)
