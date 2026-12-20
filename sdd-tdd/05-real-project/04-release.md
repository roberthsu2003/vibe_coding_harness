# 5-4　讓舊成績單仍能重印

老師重印上學期的成績單時，發現 95 分也變成了 A+。要保留當時的制度，先確認用哪個欄位選擇規則。

## v2.0 的相容性約定

| 呼叫方式 | 95 分 | 100 分 | 89 分 |
| --- | --- | --- | --- |
| 未指定學期或指定 current | A+ | A+ | B |
| 指定 previous | A | A | B |
| 未知學期 | 拋出 ValueError，即使名冊為空也要拒絕 | 同左 | 同左 |

教學版只支援兩套規則，呼叫端負責傳入學期。正式系統若要長期重印，應保存固定的學期或規則版本識別碼，不能每年把同一份資料解讀成不同學期。

```bash
echo 'v2.0 名冊與報表可指定 term。預設 current 沿用新制，previous 將 A+ 還原為 A。未知值一律拋出 ValueError。' >> spec.md
cat "$changes/20-red.patch"
git apply "$changes/20-red.patch"
python3 -B -m unittest -v
```

兩項新測試都因舊介面不接受 term 發生 TypeError。先看差異，找出報表把學期交給名冊的那一行，再驗收。

```bash
git apply "$changes/20-green.patch"
python3 -B -m unittest -v
python3 -B -c 'from report import export_csv; rows=[("林",95),("張",100),("李",89)]; print(export_csv(rows, term="previous")); print(export_csv(rows))'
git diff --check
git diff v1.5
```

核對 20 項通過，兩份報表分別是 A、A、B 與 A+、A+、B。這項修改沒有重寫歷史資料，也沒有替舊資料自動推斷學期。

## 本機交付

依[驗收單](../templates/acceptance-checklist.md)確認後才執行。這裡只在練習庫建立版本標籤。

```bash
echo 'v2.0 新增學期參數。舊呼叫維持新制，重印舊制請傳入 previous。20 項測試通過。' > CHANGELOG.md
git add spec.md students.py report.py test_report.py CHANGELOG.md
git diff --cached --stat
git commit -m "v2.0 支援新舊學期成績單"
git tag v2.0
git diff --stat v1.0 v2.0
git status --short
```

## 演練撤回已提交的版本

在獨立演練分支用反向提交保留歷史。先確定沒有待提交的變更，且最新提交就是 v2.0。

```bash
git switch -c rollback-demo v2.0
git revert --no-edit v2.0
git diff --exit-code v1.5 HEAD
python3 -B -m unittest -v
git switch classroom
python3 -B -m unittest -v
git status --short
```

演練分支與 v1.5 應無檔案差異，18 項通過。回到 classroom 後恢復 20 項。若正式環境已有呼叫端傳入 term，撤回前必須協調呼叫端，暫停舊制重印；已送出的錯誤報表還需個別更正。

**結業挑戰**：下一學期把 A+ 門檻調成 97。先提出如何辨識三套規則，為 94、95、96、97 與 100 寫出各學期對照表，再用[提示詞](../templates/ai-prompts.md)請 AI 審查遺漏的案例。

---

[← 上一頁](03-regression.md) ｜ [課程總目錄](../README.md) ｜ [回到專案首頁 →](../../README.md#教材總覽)
