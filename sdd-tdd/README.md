# SDD 與 TDD 開發方式

請 AI 做事時，只說一句「幫我寫一篇介紹番茄鐘的文章」或「幫我檢查密碼夠不夠強」，AI 就得自己猜很多事：寫給誰看、要多長、幾個字元才合格、做完怎麼算對。猜錯了，你只能一次次重來。

這一章教你兩種方法，讓 AI 不用猜：

| 開發方式 | 先做什麼 | 為什麼要這樣做 |
| :--- | :--- | :--- |
| **SDD（Spec-Driven Development，規格驅動開發）** | 先寫規格，寫清楚要做什麼、不做什麼、怎麼算完成 | 你和 AI 看同一份標準，做完可以逐條驗收，而不是憑感覺 |
| **TDD（Test-Driven Development，測試驅動開發）** | 先把一條驗收案例寫成會自動執行的測試，看它失敗後再寫程式 | 每一行程式都有測試在保護，之後不管怎麼改，都能在幾秒內重新驗收 |

兩者的關係是：**SDD 決定「什麼算完成」，TDD 把「完成」變成可以自動檢查的測試。**

## 三個範例

| 範例 | 題目 | 用到的方法 | 在哪一站 |
| :---: | :--- | :--- | :--- |
| 一 | Markdown 短文：番茄鐘工作法入門 | SDD | [01 站](01-sdd.md) |
| 二 | Python：密碼規則檢查 | SDD → TDD | [02 站](02-tdd.md) |
| 三 | Python：分數轉成績等第 | SDD → TDD，用 GitHub Spec Kit 串起來 | [03 站](03-spec-kit.md) |

範例一不用寫程式，讓你先專心理解「規格」本身；範例二加上測試；範例三用工具把整套流程跑一遍。每一步都會說明**為什麼**要這樣做，以及跳過這一步會發生什麼事。

## 開始實作

- **一般終端機**用來建立練習資料夾、查看檔案與跑測試。先用 `python3 --version` 確認有 Python 3。範例使用標準函式庫的 `unittest`。
- **AI 視窗**選你已學過的工具即可。安裝與連線見 [Antigravity CLI 第 01 站](../agy/01-install.md)或 [OpenCode 第 01 站](../opencode/01-install.md)。
- 每個範例都有自己的練習資料夾，放在 `~/terminal-ai-labs/` 底下。

---

## 學習路線

![三站學習路線：範例一用 SDD 寫 Markdown 短文，範例二用 TDD 完成密碼檢查，範例三用 Spec Kit 完成成績等第](assets/learning-path.svg)

| 站 | 主題 | 難度 | 你會學到 |
| :---: | :--- | :---: | :--- |
| 01 | [SDD：先寫規格，再請 AI 動手](01-sdd.md) | ★ | 讓 AI 先反問、寫出可驗收的 `spec.md`、先做大綱、逐條驗收、需求變更先改規格 |
| 02 | [TDD：用測試推動實作](02-tdd.md) | ★★ | 把驗收案例寫成測試，理解 Red → Green → Refactor 每個階段的用意 |
| 03 | [GitHub Spec Kit：從規格做到驗收](03-spec-kit.md) | ★★ | 用 Antigravity CLI 或 OpenCode 跑完規格、計畫、任務、實作、驗收六個步驟 |

> [!TIP]
> 想先看看完成後的樣子？[examples/](examples/) 有三個範例的完成版。從教材根目錄執行下面兩條指令，可以跑完兩個 Python 範例的測試：
>
> ```bash
> python3 -m unittest discover -s sdd-tdd/examples/02-password -v
> python3 -m unittest discover -s sdd-tdd/examples/03-grade -v
> ```

---

## 參考資料

| 文件 | 用途 |
| :--- | :--- |
| [GitHub Spec Kit](https://github.com/github/spec-kit) | 規格驅動開發工具組與官方範本 |
| [Canon TDD](https://newsletter.kentbeck.com/p/canon-tdd) | Kent Beck 說明如何挑選測試案例、逐一實作與重構 |
| [Herdr 第 3 關：測試當裁判](../herdr/practice/03-test-loop/) | 練習讓 AI 根據失敗的測試修正程式 |

← [回到專案首頁](../#教材總覽)
