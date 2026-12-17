# 規格書 (SPEC.md)：模型參數與超參數（Model Parameters & Hyperparameters）

## 1. 專案概述
- **目標目錄**：`2026_12_17_上午/`
- **產出檔案**：
  1. `2026_12_17_上午/模型參數與超參數說明.md`（完整教學講義）
  2. `2026_12_17_上午/model_parameters.ipynb`（可執行的 Python 教學實作 Notebook）
- **目標受眾**：Python 機器學習初學者～進階者
- **撰寫風格**：延續 `2026_12_15_下午/特徵工程說明.md` 的清晰結構與教學口吻（繁體中文、搭配比較表格、ASCII 流程圖、核心心法提示、程式碼範例與常見陷阱）。
- **執行環境**：使用專案 `uv` 虛擬環境（`uv run`），搭配 `scikit-learn`、`numpy`、`pandas`、`matplotlib`（需支援繁體中文顯示或妥善處理字體）。

---

## 2. 功能與內容規格

### 2.1 講義規格：`模型參數與超參數說明.md`
需包含以下章節與內容：
1. **標頭與學習目標**
   - 適用對象、搭配套件、撰寫日期（2026-12-17）。
   - 條列式學習目標（6～8 項）。
2. **第 1 章：什麼是模型參數與超參數？**
   - **模型參數 (Model Parameters)** 定義：由演算法在訓練（`fit`）過程中自動從資料學到的內部變數（例如：線性迴歸的權重 $w$ 與截距 $b$、邏輯斯迴歸係數、決策樹的分裂特徵與門檻、神經網路權重）。
   - **超參數 (Hyperparameters)** 定義：訓練前由開發者設定、用來控制訓練過程與模型複雜度的外部設定（例如：`max_depth`、`C`、`alpha`、`n_estimators`、`learning_rate`、`n_neighbors`）。
   - **核心對比表**：從「決定者、時機、能否從資料學得、scikit-learn 慣例（建構子參數 vs 結尾底線屬性如 `coef_` / `intercept_`）、調整方式」完整比較。
3. **第 2 章：常見演算法的參數與超參數全覽**
   - 線性模型 / 邏輯斯迴歸（`coef_`, `intercept_` vs `alpha`, `C`, `penalty`）
   - K-近鄰演算法 KNN（無傳統權重參數，屬於 Instance-based vs `n_neighbors`, `weights`, `metric`）
   - 決策樹與隨機森林（樹結構節點門檻與特徵重要性 `feature_importances_` vs `max_depth`, `min_samples_split`, `n_estimators`）
   - 支援向量機 SVM（支援向量與對偶係數 vs `C`, `kernel`, `gamma`）
4. **第 3 章：超參數如何影響模型？— 欠擬合、適度擬合與過擬合**
   - Bias-Variance Tradeoff（偏差與變異數權衡）白話與圖解概念。
   - 模型複雜度過低（Underfitting）vs 過高（Overfitting）的診斷特徵（Train Score vs Validation Score）。
   - 驗證曲線（Validation Curve）與學習曲線（Learning Curve）的判讀方式。
5. **第 4 章：超參數調校（Hyperparameter Tuning）實戰方法**
   - 切分資料的重要性（Train / Validation / Test 三分法與 K-Fold 交叉驗證，避免用 Test Set 調參導致資料洩漏）。
   - **手動調參**：快速建立基準（Baseline）。
   - **網格搜尋 (`GridSearchCV`)**：窮舉組合、優缺點、適用時機。
   - **隨機搜尋 (`RandomizedSearchCV`)**：機率分佈抽樣、為何在維度較高時常比 GridSearch 更有效率。
   - 進階策略簡介（貝氏最佳化 / Optuna / HalvingGridSearch 概念補充）。
6. **第 5 章：scikit-learn 實務慣例與常見陷阱**
   - 建構子超參數 vs 訓練後屬性（結尾 `_` 慣例：`best_params_`, `best_score_`, `best_estimator_`, `cv_results_`）。
   - **Pipeline + GridSearchCV 雙底線語法**（例如 `scaler` + `svc__C`），避免交叉驗證中的 Data Leakage。
   - 常見陷阱清單（直接拿測試集調參、忘記固定 `random_state`、未縮放特徵就調 `C`/`gamma`/`alpha`、搜尋空間過大導致運算爆炸）。
7. **第 6 章：總結與調參檢查清單**
   - 實務工作流檢查表。

### 2.2 實作檔規格：`model_parameters.ipynb`
- **資料集**：僅使用 `scikit-learn` 內建經典資料集（例如 `load_breast_cancer`、`load_wine`、`load_digits` 或 `fetch_california_housing` 等，無需外部檔案；若使用需確認無須聯網下載，優先使用本機內建的 `load_breast_cancer`、`load_wine`、`load_diabetes` 等）。
- **結構與細胞要求**：
  - 每個主要實驗前均有清晰的 **Markdown 說明儲存格**（目的、觀察重點）。
  - 程式碼註解與 print 輸出使用繁體中文，易於課堂教學展示。
  - 必須**實際執行所有儲存格**（保留執行後的輸出與圖表），且不得有任何 Error / Exception。
- **必備實作單元**：
  1. **環境設定與中文字體處理**：匯入套件、設定隨機種子 `random_state=42`、設定 matplotlib 支援繁體中文（如 Mac 常見字體 `Arial Unicode MS` / `PingFang TC` / `Heiti TC` 並加上 `axes.unicode_minus = False`）。
  2. **實驗一：認識「參數」與「超參數」（線性迴歸 / 邏輯斯迴歸）**：展示訓練前後差異，印出建構子超參數（`get_params()`）與訓練後學到的模型參數（`coef_`, `intercept_`）。
  3. **實驗二：超參數對過擬合與欠擬合的影響（決策樹 `max_depth` 或 KNN `n_neighbors`）**：走訪多個超參數值，計算並繪製「訓練集分數 vs 驗證集分數」曲線（Validation Curve），視覺化標出欠擬合區、最佳點與過擬合區。
  4. **實驗三：正則化超參數的影響（Ridge `alpha` 或 LogisticRegression `C`）**：觀察超參數如何抑制模型參數（權重大小）與改善泛化能力，並視覺化權重變化或分數變化。
  5. **實驗四：`Pipeline` + `GridSearchCV` 實戰調參**：建立包含 `StandardScaler` 與模型（如 `SVC` 或 `RandomForestClassifier` / `LogisticRegression`）的 `Pipeline`，使用雙底線語法設定 `param_grid`，展示 `best_params_`、`best_score_`，並將 `cv_results_` 整理為 DataFrame 排序檢視。
  6. **實驗五：`RandomizedSearchCV` 與最終測試集評估**：示範隨機搜尋（搭配 `scipy.stats` 或離散清單），比較搜尋時間與效果，最後使用 `best_estimator_` 在保留的測試集（Test Set）上進行最終評估（Accuracy / Classification Report）。

---

## 3. 驗收標準
1. `2026_12_17_上午/模型參數與超參數說明.md` 內容完整、邏輯連貫、繁體中文通順，無錯別字或未完成的佔位符。
2. `2026_12_17_上午/model_parameters.ipynb` 可透過 `uv run jupyter nbconvert --to notebook --execute --inplace`（或等效 `uv run` 指令）完整執行無錯誤，所有儲存格皆有執行結果與圖表輸出。
3. 講義與實作內容相互呼應，且完全使用本機可用之 `scikit-learn` 內建資料集（無網路依賴）。
