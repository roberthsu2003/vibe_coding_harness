# SDD 與 TDD 開發方式

你要請 AI 做一個密碼檢查函式。只說「幫我檢查密碼夠不夠強」，AI 還得猜多長才算合格、數字怎麼認定，以及檢查後要回傳什麼。這一章用同一個 Python 範例，帶你先說清楚這些規則，再用測試一步步完成程式。

| 開發方式 | 先做什麼 | 怎麼檢查成果 |
| :--- | :--- | :--- |
| **SDD（Spec-Driven Development，規格驅動開發）** | 寫規格，確認要做的功能、範圍與驗收條件 | 依規格規劃與實作，完成後逐條驗收 |
| **TDD（Test-Driven Development，測試驅動開發）** | 把下一項預期行為寫成一個可執行的測試 | 確認測試先失敗、再通過，視需要重構後重新測試 |

## 開始實作

- **一般終端機**用來建立練習資料夾與跑測試。先用 `python3 --version` 確認有 Python 3。範例使用標準函式庫的 `unittest`。
- **AI 視窗**選你已學過的工具即可。安裝與連線見 [Antigravity CLI 第 01 站](../agy/01-install.md)或 [OpenCode 第 01 站](../opencode/01-install.md)。
- 第 01、02 站共用 `password-rules` 練習專案。第 03 站另建 `spec-kit-password`，用 GitHub Spec Kit 重做同一題。

---

## 學習路線

![三站學習路線：先用 SDD 寫規格，再用 TDD 寫測試與程式，最後用 Spec Kit 重做並驗收](assets/learning-path.svg)

| 站 | 主題 | 難度 | 你會學到 |
| :---: | :--- | :---: | :--- |
| 01 | [SDD：先寫出可驗收的規格](01-sdd.md) | ★ | 釐清「密碼夠強」的意思，從 `spec.md` 寫出實作計畫和任務 |
| 02 | [TDD：用測試推動實作](02-tdd.md) | ★★ | 觀察測試先失敗、再通過，把長度和字元規則一步步做出來 |
| 03 | [GitHub Spec Kit：從規格做到驗收](03-spec-kit.md) | ★★ | 用 Antigravity CLI 或 OpenCode 跑一遍工作流程，將驗收條件接到 TDD |

> [!TIP]
> 想先看看完成後的效果？從教材根目錄執行 `python3 -m unittest discover -s sdd-tdd/examples -v`，會看到密碼檢查的 7 個測試案例。第 02 站會帶你從測試失敗開始做到這個結果。

---

## 參考資料

| 文件 | 用途 |
| :--- | :--- |
| [GitHub Spec Kit](https://github.com/github/spec-kit) | 規格驅動開發工具組與官方範本 |
| [Canon TDD](https://newsletter.kentbeck.com/p/canon-tdd) | Kent Beck 說明如何挑選測試案例、逐一實作與重構 |
| [Herdr 第 3 關：測試當裁判](../herdr/practice/03-test-loop/) | 練習讓 AI 根據失敗的測試修正程式 |

← [回到專案首頁](../#教材總覽)
