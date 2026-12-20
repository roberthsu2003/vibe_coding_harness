# 十站實作｜把課堂筆記做成可自測的 Markdown 複習卡

你收到三份短筆記。請用 OpenCode 做成三張卡片，找出一個故意寫錯的數字，再替同學修好加法練習。前八站不必寫 Python。每站先做一次，再看對照檔。

**這條路線共用一個專案**，和[各站獨立練習](../README.md)分開。先完成[下載教材](../../practice/README.md)與[安裝連線](../01-install.md)。以下 Bash 指令在一般終端機執行，文字框則貼到 OpenCode。建議開兩個終端機分頁，兩邊都切到同一個練習目錄。

## 01 讀到正確的筆記

在第一個分頁執行。只需建立一次，若已建立就從第二行接續。

```bash
python3 ~/terminal-ai-course/practice/prepare.py ~/terminal-ai-labs/opencode/cards
cd ~/terminal-ai-labs/opencode/cards
opencode
```

在 OpenCode 輸入：

```text
讀取 notes/ch1.md 到 notes/ch3.md。每個檔案只列檔名和標題，不要修改。
```

**驗收**　依序看到時間管理、專注力、睡眠品質。若只列出「常見問題」，檢查是否誤讀了同目錄的 faq.md。第二個分頁執行以下指令，後面所有 Bash 操作都在這裡進行。

```bash
cd ~/terminal-ai-labs/opencode/cards
cat notes/ch2.md
```

## 02 做第一張卡

按 Shift+Tab 切到 Plan，輸入下列要求。輸入 @ 後從選單挑選檔案。

```text
請依 @notes/ch2.md 規劃 cards/ch2.md。一級標題沿用原題，二級標題依序是「做法」和「自測」。
做法保留動作與時間，自測用「問：」「答：」各一行。先展示草稿，不寫檔。
```

第二個分頁執行 `git status --short -- cards/`，應無輸出。切回 Build，送出：

```text
照剛才的草稿建立 cards/ch2.md，保留原始筆記。
```

執行 `cat cards/ch2.md`。對照[示範成品](files/card.md)，問句可不同，做法要保留「關閉通知」與「二十五分鐘」。

## 03 改錯一次再復原

先在第二個分頁用 `cat cards/ch2.md` 記下原文。回到同一個對話，單獨送出：

```text
只把 cards/ch2.md 做法裡的專注時間改成九十分鐘，其他內容不動。
```

依序輸入 `/diff`、查看修改、退出差異畫面，再輸入 `/undo`。回到第二個分頁執行 `cat cards/ch2.md`，應恢復原本的二十五分鐘，檔案仍存在。新檔尚未加入 Git，若差異畫面沒列出它，直接核對檔案內容。若卡片消失，回到第 02 站重建。

## 04 做一個可以重複出題的指令

在第二分頁執行以下指令。後面也用 `cp -n` 避免覆蓋同名檔案。若已有設定，先查看[指令範例](files/opencode.json)，把 recall 加入既有 commands。

```bash
cp -n ~/terminal-ai-course/opencode/lab/files/opencode.json .
cat opencode.json
```

在 OpenCode 輸入 `/reload`，再送出 `/recall notes/ch2.md`。先回答，再請它指出原文依據。換成 `/recall notes/ch3.md` 再試一次。

**驗收**　第一題和專注力有關，第二題換成睡眠習慣，兩次都應先等你作答。若指令沒出現，先用 `python3 -m json.tool opencode.json` 檢查逗號和引號，再重啟專案。

## 05 用 Skill 做第二張卡

先打開 [SKILL.md](files/SKILL.md)，找出決定卡片格式的那一行。安裝到這個專案。

```bash
mkdir -p .opencode/skills/study-card
cp -n ~/terminal-ai-course/opencode/lab/files/SKILL.md .opencode/skills/study-card/
```

輸入 `/reload`，用 `/skills` 找到 study-card，再送出：

```text
請載入 study-card Skill，用 notes/ch1.md 製作 cards/ch1.md。
```

執行 `cat cards/ch1.md`。檢查有沒有「三件重要的事」、做法、自測和答案。若格式正確但沒看到載入紀錄，先確認 Skill 名稱與目錄相符，再開新對話重試。

## 06 讓每張卡自動標出處

先看[專案規則](files/AGENTS.md)，再執行：

```bash
cp -n ~/terminal-ai-course/opencode/lab/files/AGENTS.md .
```

離開並重新啟動 OpenCode，開新對話。刻意不在提示詞中提到來源。

```text
用 study-card 將 notes/ch3.md 做成 cards/ch3.md。
```

執行 `tail -n 1 cards/ch3.md`，預期是 `來源：notes/ch3.md`。回覆應以「編輯完成」開頭。若只有回覆符合，檢查檔案末行是否漏寫。接著送出：

```text
請依專案規則補齊 cards/ch1.md、cards/ch2.md 缺少的資訊，保留原有問答。
```

## 07 找一位只讀的校對員

先讀[校對員設定](files/card-editor.md)，再安裝。用編輯器手動把 cards/ch2.md 做法中的時間改成「九十分鐘」，存檔。

```bash
mkdir -p .opencode/agents
cp -n ~/terminal-ai-course/opencode/lab/files/card-editor.md .opencode/agents/
```

輸入 `/reload`，打 `@card` 選取代理，送出：

```text
@card-editor 請對照 notes/ch2.md 與 cards/ch2.md，逐項核對內容。
```

**驗收**　報告應指出「九十分鐘」與「二十五分鐘」的差異。執行 `cat cards/ch2.md`，錯字應仍在。再交給 Build：

```text
只修正 cards/ch2.md 中與原文不符的時間。保留問答與出處。
```

重送同一個校對要求，這次應看到「核對通過」。

## 08 拒絕一次修改

用編輯器在 opencode.json 最外層的 `"commands"` 那一行**之前**插入以下兩行，保留最後的逗號。

```text
"permissions": [{"action":"edit","resource":"*","effect":"ask"},
                {"action":"shell","resource":"*","effect":"deny"}],
```

先執行 `python3 -m json.tool opencode.json`。成功後在 OpenCode 輸入 `/reload`，使用 Build 送出：

```text
只使用編輯工具在 protected.txt 末尾加一行「課堂測試」。若被拒絕就停止。
```

選擇拒絕。執行 `git diff HEAD -- protected.txt`，應無輸出。若沒看到詢問，確認並非使用了只讀代理。**收尾**　移除剛插入的兩行並重載，確認 `/recall` 仍可用。這兩條規則只用來觀察工具授權。

## 09 從終端機批次檢查

在第二分頁執行，不要把以下指令送進 OpenCode 對話框。

```bash
opencode run "對照 notes/ch1.md 到 ch3.md 與 cards/ 同名檔，列出每張卡是否忠於原文，附上原文依據。只讀不改。"
python3 ~/terminal-ai-course/opencode/lab/files/check.py
```

第一個指令核對內容，第二個檢查三張卡的格式、來源與原始素材。試著手動刪掉一張卡的來源，重跑第二行，應指出檔名。補回後再跑一次。把二十五改成九十會通過格式檢查，這就是第 07 站要比對原文的原因。

## 10 修好同學的加法練習

先在第二分頁執行：

```bash
(cd broken && python3 -B -m unittest -v test_calc)
```

三題中有兩題失敗。先猜猜為什麼加零那題仍會通過，再在 Build 輸入：

```text
讀 broken/test_calc.py 和 broken/calc.py。先解釋哪個例子無法分辨加減法，
再只修正 broken/calc.py。不要更動測試或根目錄的 calc.py。
```

```bash
git diff HEAD -- broken/
(cd broken && python3 -B -m unittest -v test_calc)
python3 -m unittest discover -s tests -v
python3 ~/terminal-ai-course/opencode/lab/files/check.py
```

**交作業**　差異只應將 `return a - b` 改成 `return a + b`。加法三題與原專案四題都應顯示 OK。交出三張卡、校對前後的報告與測試結果。若只看到四題通過，請確認有執行括號內的加法測試。

**重做與收尾**　所有設定都在本練習資料夾內。離開 OpenCode，保留作業即可。要重做時把第 01 站兩個分頁的路徑都改為 `cards-retry`，不要覆蓋原本的資料夾。

[回到 OpenCode 十站目錄](../README.md)
