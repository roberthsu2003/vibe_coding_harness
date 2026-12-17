# 實作計畫 (PLAN.md)：模型參數與超參數講義與實作

## 階段一：環境確認與文件架構設計
- [x] 確認 `2026_12_17_上午` 目錄與 `uv` 環境可用套件（`scikit-learn`, `pandas`, `numpy`, `matplotlib`, `jupyter`/`nbconvert` 等）
- [x] 規劃講義章節與 Notebook 實驗對應關係

## 階段二：撰寫教學講義 (`模型參數與超參數說明.md`)
- [x] 撰寫標頭、學習目標與第 1 章（模型參數 vs 超參數核心概念與對比）
- [x] 撰寫第 2 章（常見演算法的參數與超參數全覽表）
- [x] 撰寫第 3 章（欠擬合、過擬合與偏差-變異數權衡）
- [x] 撰寫第 4 章（超參數調校方法：切分資料、手動、GridSearchCV、RandomizedSearchCV）
- [x] 撰寫第 5～6 章（Pipeline 整合、scikit-learn 慣例、常見陷阱與實務檢查清單）

## 階段三：建立並執行實作 Notebook (`model_parameters.ipynb`)
- [x] 建立 Notebook 結構與環境設定儲存格（含中文字體與 `random_state` 設定）
- [x] 實作實驗一：參數 vs 超參數（`get_params()` 與 `coef_` / `intercept_`）
- [x] 實作實驗二：超參數與過擬合／欠擬合視覺化（`max_depth` / 驗證曲線）
- [x] 實作實驗三：正則化超參數（`C` 或 `alpha`）對權重與效能的影響
- [x] 實作實驗四：`Pipeline` + `GridSearchCV` 調參與 `cv_results_` 分析
- [x] 實作實驗五：`RandomizedSearchCV` 與最終測試集評估
- [x] 使用 `uv run` 執行整個 Notebook 並確認所有儲存格輸出正常、圖表正確顯示

## 階段四：驗收與定稿
- [x] Supervisor 檢查講義與 Notebook 品質並進行評分（評分：98 / 100，通過驗收）
- [x] 依驗收結果修正問題並更新 `PLAN.md` 與 `tasks.md` 狀態
