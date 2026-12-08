# 1-1　Session、回合與記憶白板

> 📍 第 01 章：先看全貌（第 1 / 3 頁）

**這一頁你會學到**：分清楚「一場對話（Session）」、「一回合（Turn）」與「記憶白板（Context Window）」的差別，理解為什麼開新 Session 就會換一塊空白白板。

---

## 用「開會」比喻三個核心名詞

在看後面的擴充機制之前，先把 AI 對話裡的三個基本單位分開來看：

![Session、回合與 Context Window 關係圖：一個 Session 包含多個回合（Turn），同一個 Session 共用一塊 Context Window 白板；用 /clear 或重新啟動開新 Session 時，會換成一塊全新的空白 Context Window](../assets/session-context.svg)

| 英文術語 | 中文稱呼 | 開會比喻 | 什麼時候發生／看得到的對應操作 |
| :--- | :--- | :--- | :--- |
| **Session** | **一場對話** | **一場完整的會議** | 直接啟動工具或輸入 `/clear`（或 `/new`）會開新 Session；`/rename`、`/resume` 則是繼續管理舊會議 |
| **Turn** | **一回合** | **一次提問與回答** | 在同一個 Session 裡，你每按一次 `Enter` 送出一句話到 AI 回覆完，就是一回合 |
| **Context Window** | **記憶白板面積** | **會議室白板的總面積** | 上面寫了規則、對話紀錄與讀過的檔案；用 `/context` 看寫了幾 %，太滿用 `/compact` 濃縮重抄 |

---

## 開新 Session 與同一個 Session 差在哪？

> [!IMPORTANT]
> **開新 Session 最重要的意義，就是「換一塊全新的、空白的 Context Window（白板）」！**
> 直接啟動工具或輸入 `/clear` 開新 Session 時，上一場聊過的對話紀錄和讀過的檔案**不會**帶進來，只會重新貼上規則、Skill 目錄與 MCP 工具清單。換寫一份新章節講義時，用 `/clear` 開新 Session 能避免舊對話干擾 AI。

把這三個概念對照到工具的實際動作，記住這三件事就夠了：

1. **開新 Session（只做一次）**：系統為新對話配一塊全新的空白白板，把固定規則貼在最上方，並執行一次開場檢查（`SessionStart Hook`）。
2. **同一場 Session 內繼續聊（每回合重複）**：接下來你問第 2 句、第 3 句都共用同一塊白板。例如一場 **5 回合**的 Session 裡，`SessionStart` 只跑 **1 次**，而每回合結束時的 `Stop Hook` 會各觸發 **1 次（共 5 次）**，不是等離開工具才執行。
3. **三個指令一次分清**：
   - `/clear`：開一個**全新的 Session**，換一塊空白白板。
   - `/compact`：留在**同一個 Session**，把白板上的紀錄濃縮成摘要以清出空間。
   - `/resume`：切回**之前的舊 Session**，把當時的白板紀錄接回來繼續聊。

---

[📖 課程總目錄](../README.md)　｜　[下一頁：1-2 四大擴充機制與選擇指南 →](02-four-mechanisms.md)
