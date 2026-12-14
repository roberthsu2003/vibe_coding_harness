# 6-1　Hook 事件掛鉤：什麼時候執行？怎麼確認？

上章用權限決定能不能改課綱。這次想多做兩件事：開始工作時統計講義，跑完指令後提醒 AI 哪幾行還要補。Hook 讓你在指定事件發生時執行自己的程式。

## 用三句話設計 Hook

1. **何時觸發？** 每次終端機工具成功執行後。
2. **要做什麼？** 掃描講義第一層的 Markdown 檔，找出含「待補充」的行。
3. **結果交給誰？** 在紀錄檔留下時間與位置，並把摘要附到工具結果給 AI。

試著把三句話貼給 AI，再加一句「先說明會讀寫哪些檔案、失敗時會怎樣，先不要裝外掛」。對照下表，檢查它選對事件了嗎？

## 四個練習，三種用途

| 用途與範例 | agy CLI | OpenCode 2.5.1 外掛 | 可以看到的證據 |
|---|---|---|---|
| 旁觀 session-summary | SessionStart | 外掛 setup | START 與統計 |
| 回饋 check-todo | PostToolUse，配對 run_command | execute.after，篩選成功的 shell 或 bash | TODO 與行號 |
| 攔截 chapters-only | PreToolUse，配對 write_file 或 edit_file | execute.before，檢查寫檔工具 | PASS 或 DENY |
| 旁觀 done-bell | Stop，略過尚有背景工作的事件 | experimental.idle | DONE 與選用提示音 |

**一場對話問五次，會留下幾筆紀錄？** 先看事件。純文字往返沒有呼叫終端機就不會新增 TODO。一回合跑兩次指令可能留下兩筆 TODO。OpenCode 的 setup 跟著外掛載入，開新對話未必重新載入。閒置、取消、背景工作或重試都可能影響 DONE 次數。

## 注意事項

- **給使用者看的資料**放在 `hook.log`。**給 AI 的內容**依介面回傳。agy 的標準輸出必須符合 JSON 協定，印一般文字可能被忽略。AI 收到回饋後也可能沒有在回答中引用。
- **agy 的事件結構不同**。SessionStart 和 Stop 直接列處理器，工具事件才用 matcher 與 hooks。腳本從標準輸入讀取 JSON，使用腳本本身的位置找講義，避免猜測工作目錄。
- **錯誤可能放行**。agy 的使用者或工作區 PreToolUse 必須正常結束並輸出有效的拒絕決定。若腳本找不到、逾時或回傳無效 JSON，操作可能繼續。先用假資料驗證，重要限制搭配第 05 章權限與系統隔離。
- **外掛可以執行本機程式**。啟用前先看原始碼。這次只記錄時間、事件、工具名稱、檔名與行號等摘要。避免記錄整段指令、對話、憑證或檔案全文。

官方參考：[Antigravity Hooks](https://antigravity.google/docs/hooks/) · [OpenCode 外掛位置](https://opencode.ai/docs/plugins/) · [OpenCode Server 外掛](https://opencode.ai/docs/build/plugins/server)

[← 5-2 權限實作](../05-permissions/02-hands-on.md) ｜ [課程總目錄](../README.md) ｜ [下一頁：6-2 動手做 →](02-hands-on.md)
