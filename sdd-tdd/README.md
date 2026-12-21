# SDD 與 TDD：先定規格，再用測試驗收

請 AI 做事時，只說一句「幫我寫一篇介紹番茄鐘的文章」或「幫我檢查密碼夠不夠強」，AI 就得自己猜很多事：寫給誰看、要多長、幾個字元才合格、做完怎麼算對。猜錯了，你只能一次次重來。這門課教你兩種方法，讓 AI 不用猜，用 GitHub Spec Kit 把兩者串成固定流程，再練習如何修改、驗收和交付既有專案。

| 開發方式 | 生活比喻 | 先做什麼 | 解決什麼問題 |
| :--- | :--- | :--- | :--- |
| **SDD（Spec-Driven Development，規格驅動開發）** | 蓋房子前先畫設計圖 | 先寫規格：要做什麼、不做什麼、怎麼算完成 | 你和 AI 看同一份標準，做完逐條驗收，不再憑感覺 |
| **TDD（Test-Driven Development，測試驅動開發）** | 每道工序都有自動檢查員 | 先把一條驗收案例寫成測試，看它失敗後再寫程式 | 之後不管怎麼改，幾秒內就能重新驗收 |
| **GitHub Spec Kit** | 照表操課的施工流程 | 用固定的斜線指令走完規格、計畫、任務、實作、驗收 | 題目一多、一急也不會漏掉步驟 |

兩者的關係是：**SDD 決定「什麼算完成」，TDD 把「完成」變成可以自動檢查的測試。**

---

## 學習路線

- **從零建立專案**：先學下圖的三個基礎章節，再做第 04、05 章。
- **手上已有專案**：直接讀[第 04 章](04-maintenance/README.md)，依需求變更、修錯或重構選擇做法。
- **想練完整專案**：從[第 05 章](05-real-project/README.md)建立獨立練習庫，依序交付七個版本。

![三章學習路線：第 01 章替文章與密碼寫規格，第 02 章用測試完成密碼與等級，第 03 章用 Spec Kit 重做等級與文章](assets/learning-path.svg)

---

## 收到需求後從哪裡開始？

```mermaid
flowchart TD
    A{已有專案嗎？} -->|沒有| B[釐清需求並建立規格]
    A -->|有| C[讀規格與呼叫端，執行原有測試]
    C --> D{本次目的}
    D -->|新增功能| E[增加規格與驗收案例]
    D -->|修改功能| F[對照新舊規則與生效範圍]
    D -->|修正錯誤| G[確認預期並重現錯誤]
    D -->|重構| H[確認既有行為與測試覆蓋]
    B --> I[制定計畫與任務]
    E --> I
    F --> I
    G --> I
    H --> I
    I --> J[建立或確認測試]
    J --> K[小步實作]
    K --> L{完整回歸與驗收通過嗎？}
    L -->|否| M[追查規格、測試或實作的落差]
    M --> I
    L -->|是| N[同步文件、檢查差異並提交]
```

## 前三章的入門範例

前三章共用三個小題目，每章的實作篇各挑兩題，讓你看到同一題在不同方法下怎麼進行：

| 範例 | 題目 | 第 01 章 SDD | 第 02 章 TDD | 第 03 章 Spec Kit |
| :---: | :--- | :---: | :---: | :---: |
| 📝 | Markdown 短文：番茄鐘工作法入門 | **範例 1**（規格到驗收） | 自我挑戰 | **範例 2**（體會通用步驟） |
| 🔐 | Python：密碼規則檢查 | **範例 2**（規格與任務） | **範例 1**（帶你做） | 自我挑戰 |
| 🎓 | Python：分數轉成績等級 | 自我挑戰 | **範例 2**（自己跑） | **範例 1**（帶你做） |

文章題不用寫程式，讓你先專心理解「規格」本身；兩個程式題再把同樣的想法用在程式上。

---

## 課程目錄（5 章共 15 頁，建議依序點開閱讀）

前三章都分成**「觀念篇」**與**「實作篇」**。觀念篇約 5 分鐘讀完；實作篇各有 **2 個範例**，附預估時間、預期結果、驗收清單、卡關排解與自我挑戰，可以照著自學。

### [第 01 章：SDD 規格驅動開發](01-sdd/README.md)（入門 ★）
- [1-1　SDD：為什麼要先寫規格](01-sdd/01-concepts.md) — **觀念篇**：AI 得自己猜的事、四個階段與好的驗收案例
- [1-2　動手做：替一篇文章與一個程式寫規格](01-sdd/02-hands-on.md) — **實作篇**：① 番茄鐘文章從規格做到驗收 ② 密碼檢查寫出規格與任務
- [1-3　專案的持續開發與維護](01-sdd/03-project-maintenance.md) — 從空資料夾建立待辦清單，再依情境加入[優先順序](01-sdd/03-01-priority.md)與[截止日期](01-sdd/03-02-deadline.md)

### [第 02 章：TDD 測試驅動開發](02-tdd/README.md)（進階 ★★）
- [2-1　TDD：先寫測試，再寫程式](02-tdd/01-concepts.md) — **觀念篇**：Red → Green → Refactor、四種斷言與怎麼看測試結果
- [2-2　動手做：用 TDD 完成密碼檢查與成績等級](02-tdd/02-hands-on.md) — **實作篇**：① 密碼檢查一步一步帶你做 ② 成績等級自己跑並測試「應該出錯」

### [第 03 章：GitHub Spec Kit](03-spec-kit/README.md)（進階 ★★）
- [3-1　GitHub Spec Kit：把 SDD 與 TDD 做成固定流程](03-spec-kit/01-concepts.md) — **觀念篇**：六個步驟對照前兩章、專案原則與檔案位置
- [3-2　動手做：用 Spec Kit 重做成績等級與番茄鐘文章](03-spec-kit/02-hands-on.md) — **實作篇**：① 成績等級六步驟帶你做 ② 番茄鐘文章體會通用步驟

### [第 04 章　接手與維護既有專案](04-maintenance/README.md)

- [4-1　接手專案，從一筆資料追到輸出](04-maintenance/01-project-analysis.md)
- [4-2　新增全班成績功能](04-maintenance/02-add-feature.md)
- [4-3　修改評分規則，新增 A+](04-maintenance/03-change-feature.md)
- [4-4　空白成績不等於零分](04-maintenance/04-fix-bug.md)
- [4-5　只保留一份評分邏輯](04-maintenance/05-refactoring.md)

### [第 05 章　學生成績管理系統](05-real-project/README.md)

- [5-1　從需求建立第一個可交付版本](05-real-project/01-create-project.md)
- [5-2　讓成績系統逐版成長](05-real-project/02-evolution.md)
- [5-3　只改一行，為什麼四個測試失敗？](05-real-project/03-regression.md)
- [5-4　讓舊成績單仍能重印](05-real-project/04-release.md)

## 可複製的專案範本

| 工作時機 | 使用文件 |
| --- | --- |
| 訪談與規劃新功能 | [功能規格](templates/spec-template.md) |
| 調整原有規則 | [變更單](templates/change-request.md) |
| 重現與追蹤錯誤 | [錯誤回報](templates/bug-report.md) |
| 交付前核對 | [驗收清單](templates/acceptance-checklist.md) |
| 與 AI 分階段合作 | [七組提示詞與七種常見失誤](templates/ai-prompts.md) |

---

## 開始前的準備

- **一般終端機**：用來建立練習資料夾、查看檔案與跑測試。先執行 `python3 --version` 確認有 Python 3；範例使用標準函式庫的 `unittest`，不用另外安裝。
- **AI 工具**：選你已學過的 `agy` 或 `opencode` 即可，安裝與連線見 [Antigravity CLI 第 01 站](../agy/01-install.md)或 [OpenCode 第 01 站](../opencode/01-install.md)。
- **第 04、05 章**：另需 Git 與 macOS 或 Linux 終端機。從教材儲存庫根目錄建立暫存副本。
- **前三章練習資料夾**：每個範例都有自己的資料夾，放在 `~/terminal-ai-labs/` 底下。

> [!TIP]
> 想先看看完成後的樣子？[examples/](examples/README.md) 有三個入門範例的完成版與第 05 章的版本差異檔。從專案根目錄執行下面三條指令，可以跑完三個範例的測試：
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
| [Herdr 第 3 關：測試當裁判](../herdr/practice/03-test-loop/README.md) | 練習讓 AI 根據失敗的測試修正程式 |

---

[← 回到專案首頁](../README.md#教材總覽)　｜　[開始閱讀第 1 頁：1-1 SDD 觀念 →](01-sdd/01-concepts.md)

延伸實作｜[用 Rules 或自訂 Skill 讓 agy 指揮 OpenCode，切換上課資料夾並驗收 SDD 成果](../herdr/07-sdd-workflow/README.md)
