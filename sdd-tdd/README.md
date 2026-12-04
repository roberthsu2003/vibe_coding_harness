# SDD 與 TDD 開發方式

請 AI 做事時，只說一句「幫我寫一篇介紹番茄鐘的文章」或「幫我檢查密碼夠不夠強」，AI 就得自己猜很多事：寫給誰看、要多長、幾個字元才合格、做完怎麼算對。猜錯了，你只能一次次重來。

這一章教你兩種方法，讓 AI 不用猜：

| 開發方式 | 先做什麼 | 為什麼要這樣做 |
| :--- | :--- | :--- |
| **SDD（Spec-Driven Development，規格驅動開發）** | 先寫規格，寫清楚要做什麼、不做什麼、怎麼算完成 | 你和 AI 看同一份標準，做完可以逐條驗收，而不是憑感覺 |
| **TDD（Test-Driven Development，測試驅動開發）** | 先把一條驗收案例寫成會自動執行的測試，看它失敗後再寫程式 | 每一行程式都有測試在保護，之後不管怎麼改，都能在幾秒內重新驗收 |

兩者的關係是：**SDD 決定「什麼算完成」，TDD 把「完成」變成可以自動檢查的測試。**

## 三個範例

整章都用同樣三個範例，每一站各做一次，讓你看到同一題在不同方法下怎麼進行：

| 範例 | 題目 | 01 SDD | 02 TDD | 03 Spec Kit |
| :---: | :--- | :--- | :--- | :--- |
| 一 | Markdown 短文：番茄鐘工作法入門 | 規格 → 大綱 → 文章 → 逐條驗收 | 把能自動檢查的驗收案例寫成測試 | 用工具寫非程式的內容 |
| 二 | Python：密碼規則檢查 | 規格 → 計畫與任務 | 一步一步帶你跑 Red → Green → Refactor | 自己從頭跑一次 |
| 三 | Python：分數轉成績等第 | 規格 → 計畫與任務，練習處理不合理的輸入 | 自己跑一次，學會測試「應該出錯」 | 每一步帶你做、帶你檢查 |

範例一不用寫程式，讓你先專心理解「規格」本身；範例二、三再把同樣的想法用在程式上。每一步都會說明**為什麼**要這樣做，以及跳過這一步會發生什麼事。

## 開始實作

- **一般終端機**用來建立練習資料夾、查看檔案與跑測試。先用 `python3 --version` 確認有 Python 3。範例使用標準函式庫的 `unittest`。
- **AI 視窗**選你已學過的工具即可。安裝與連線見 [Antigravity CLI 第 01 站](../agy/01-install.md)或 [OpenCode 第 01 站](../opencode/01-install.md)。
- 每個範例都有自己的練習資料夾，放在 `~/terminal-ai-labs/` 底下。

---

## 學習路線

![三站學習路線：01 站為三個範例寫規格，02 站把驗收案例寫成測試，03 站用 Spec Kit 串起整個流程](assets/learning-path.svg)

| 站 | 主題 | 難度 | 你會學到 |
| :---: | :--- | :---: | :--- |
| 01 | [SDD：先寫規格，再請 AI 動手](01-sdd.md) | ★ | 讓 AI 先反問、寫出可驗收的 `spec.md`、先做計畫、逐條驗收、需求變更先改規格 |
| 02 | [TDD：用測試推動實作](02-tdd.md) | ★★ | 把驗收案例寫成測試，理解 Red → Green → Refactor 每個階段的用意 |
| 03 | [GitHub Spec Kit：從規格做到驗收](03-spec-kit.md) | ★★ | 用 Antigravity CLI 或 OpenCode 跑完規格、計畫、任務、實作、驗收六個步驟 |

> [!TIP]
> 想先看看完成後的樣子？[examples/](examples/) 有三個範例的完成版。從教材根目錄執行下面三條指令，可以跑完三個範例的測試：
>
> ```bash
> python3 -m unittest discover -s sdd-tdd/examples/01-article -v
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
