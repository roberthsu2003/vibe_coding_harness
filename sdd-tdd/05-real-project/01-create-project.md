# 5-1　從需求建立第一個可交付版本

「幫我做成績系統」還不能驗收。先用[釐清需求提示詞](../templates/ai-prompts.md)模擬訪談，再對照課堂採用的決策。

| 先問老師 | 本次決策 | 對設計的影響 |
| --- | --- | --- |
| 要逐人查詢還是計算全班平均？ | 先處理一筆整數分數 | 一個函式，不建資料庫 |
| 90 分包含在 A 嗎？ | 包含 | 同時測 89、90 |
| 101 分要自動改為滿分嗎？ | 要指出錯誤 | 拋出 ValueError |

## 建立獨立練習庫

需要 Git、Python 3 和 macOS 或 Linux shell。以下從教材儲存庫根目錄開始，建立新的暫存資料夾。記下印出的路徑。若要長期保存，請另存練習庫。Git 提交需要姓名與信箱，若尚未設定，可在練習庫內使用 `git config --local user.name "Student"` 與 `git config --local user.email "student@example.invalid"`。

```bash
course="$PWD/sdd-tdd/examples"
changes="$course/04-students"
lab=$(mktemp -d)
cd "$lab" && git init -q
pwd
git rev-parse --show-toplevel
```

確認顯示的是新練習庫，才繼續。中途重開終端機時要重新設定 `course`、`changes` 並回到原練習庫，勿重跑初始化。

## 先定規格，再驗收

沿用第 2 章的十個測試。先用可匯入的空函式觀察紅燈，再取用完成版。

```bash
echo 'v1.0 整數 90–100 A、80–89 B、70–79 C、60–69 D、0–59 F，越界拋出 ValueError。' > spec.md
cp "$course/03-grade/test_grade.py" .
printf 'def score_to_grade(score):\n    return None\n' > grade.py
python3 -B -m unittest -v
```

預期 10 項失敗，包含應拋出例外的兩項。若只出現 1 個匯入錯誤，先檢查函式名稱。

```bash
cp "$course/03-grade/grade.py" .
python3 -B -m unittest -v
git add spec.md grade.py test_grade.py
git diff --cached --stat
git commit -m "v1.0 建立單筆評分與邊界測試"
git tag v1.0
git switch -c classroom
```

確認 10 項通過後才提交。這裡的 `-B` 避免產生 Python 快取。標籤記住第一版，分支用來演練後續變更。若 Git 沒有 switch，可用 `git checkout -b classroom`。

**搭配 Spec Kit**：若在已有工具的專案實作，把本頁決策放進對應功能的規格，計畫標明以 Python 標準函式庫完成，任務依測試、實作、回歸排序。後續各版將變更寫回同一份有效規格，保留版本歷史。本練習用一份依序追加的規則紀錄，後列版本只取代明確變更的項目。

---

[← 上一頁](README.md) ｜ [課程總目錄](../README.md) ｜ [下一頁 →](02-evolution.md)
