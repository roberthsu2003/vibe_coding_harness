# 06　多 Agent 協同：主管 AI 派工給小模型

> ★★★ 深入　｜　[← 05 底層原理](05-architecture.md)　｜　[章節首頁](./)　｜　下一站：[07 動手練習 →](practice/)

**本堂課的挑戰**：你只在左邊的終端機貼一次指令，右邊就開出一個窗格，啟動 OpenCode，回答你交代的問題。等你能解釋每一步，再請 AI 把這套做法寫成自己專案的 `GEMINI.md`。

| 課堂活動 | 學生要交出的成果 |
| --- | --- |
| 老師示範完整流程 | 指出哪個窗格下令、哪個窗格接單 |
| 學生逐行操作 | 找到自己的 pane ID，送出第一個 prompt |
| 學生扮演主管 | 核對答案，再追問一次 |
| 用 AI 起草專案手冊 | 一份有專案依據的主管規則 |
| 自行試跑或交換手冊 | 找出一條含糊的規則並修正 |

## 0. 課前準備：讓 agy 和 OpenCode 都能找到 Herdr skill

先分清楚三件事。**Herdr CLI** 讓你用指令控制窗格。**Herdr skill** 是教 AI 如何操作 Herdr 的說明書。**GEMINI.md** 則規定這個專案由誰派工、何時停下、怎麼驗收。

本課讓兩個 AI 都能讀取技能，方便你練習不同角色。實際派工時只有主管操作 Herdr，助理專心處理任務。你在 shell 親自輸入指令時，不需要 AI 載入技能。

### 0-1. 我在哪裡？工具齊了嗎？

在 Herdr 的專案根目錄啟動 agy 或 OpenCode，選一個就好。把下面的 Prompt 貼到 **AI 對話框**。如果兩個都無法啟動，先看 [安裝教學](01-install.md)。

```text
請幫我檢查這個環境能不能做 Herdr 練習。請實際使用唯讀工具查詢：
1. 目前的工作目錄是哪裡？
2. HERDR_ENV 的值是多少？只查這個環境變數。
3. 目前環境能找到 herdr、agy、opencode、jq 和 npx 嗎？請逐一列出路徑。

請用繁體中文表格列出檢查項目、實際結果和建議。
找不到的項目寫「找不到」，沒有權限或工具可查的項目寫「無法驗證」。
不要安裝軟體、修改設定或操作 Herdr 窗格。
```

**怎麼看結果？** 先核對路徑是不是你的專案，再看 `HERDR_ENV` 是否為 `1`。若未設定或值不符，請從 Herdr 窗格重新啟動 AI，再問一次。不要手動更改這個值。

本章用 `jq` 自動取出窗格 ID，`npx` 用於安裝技能。若只缺 `npx`，可以先做下一步，確認是否需要安裝技能。

### 0-2. 先查再裝：兩個 AI 共用一份

接著在同一個對話貼上第二段 Prompt。這次要找的是教 AI 操作 Herdr 的技能檔。

```text
請用唯讀工具逐一檢查下列 Herdr 技能檔。第一個路徑從目前專案根目錄算起，
其餘路徑從我的家目錄算起。

.agents/skills/herdr/SKILL.md
~/.gemini/antigravity-cli/skills/herdr/SKILL.md
~/.agents/skills/herdr/SKILL.md
~/.config/opencode/skills/herdr/SKILL.md

請用表格列出每個檔案的完整路徑、是否存在、檔頭的 name 是否為 herdr。
如果沒有權限讀取，請標示「無法驗證」。不要安裝或修改任何檔案。
最後告訴我，依這些路徑判斷，agy 和 OpenCode 各自可能找到哪一份技能？
```

| 找到的位置 | 代表什麼 |
| --- | --- |
| `.agents/skills/herdr/SKILL.md` | 本專案的 agy 與 OpenCode 都能搜尋到，直接做 0-3 |
| `~/.gemini/antigravity-cli/skills/herdr/SKILL.md` | agy 的全域技能 |
| `~/.agents/skills/herdr/SKILL.md` 或 `~/.config/opencode/skills/herdr/SKILL.md` | OpenCode 可搜尋的全域技能 |

**下一步**：找到技能檔，或 AI 回報「無法驗證」時，先做 0-3，分別測試兩個 AI。若兩邊都能載入，就不用重裝。

若有一邊缺少技能，請退出 AI，回到專案根目錄的 shell，執行 [Herdr 官方安裝指令](https://github.com/herdrdev/herdr/blob/master/docs/next/website/src/content/docs/agent-skill.mdx) 的專案版：

```bash
npx skills add herdrdev/herdr --skill herdr
```

若出現選單，選專案範圍（Project）與共用目錄 `.agents/skills`，如需挑選工具則勾選 Antigravity 和 OpenCode。安裝後重新啟動 AI，再貼一次 0-2 的 Prompt，確認檔頭有 `name: herdr`。若安裝器放到其他目錄，可將 [官方 SKILL.md](https://github.com/herdrdev/herdr/blob/master/skills/herdr/SKILL.md) 的完整原文另存到專案的 `.agents/skills/herdr/SKILL.md`，保留開頭的 `---` 和描述。

### 0-3. 分別驗證：AI 真的找得到嗎？

安裝後關閉舊的 AI 對話，從同一個專案根目錄依序測試。每次測完退出 AI，回到 shell 再啟動下一個。

1. **[agy](https://antigravity.google/docs/ide/skills)**：在 shell 輸入 `agy`，在對話框鍵入 `/herdr`。確認候選清單有這個技能，選取後附上下面的問題。
2. **[OpenCode](https://opencode.ai/docs/skills/)**：在 shell 輸入 `opencode`，貼上下面的問題。展開工具紀錄，確認有成功載入 `herdr` 的 skill 工具呼叫。

```text
請透過技能工具載入 herdr，只閱讀技能說明，不執行任何終端機指令。
操作 Herdr 前要檢查哪個環境變數？如果條件不符應該怎麼做？
若無法載入，請直接說明，別用猜的。
```

**自我檢查**：兩邊都要有技能清單或工具紀錄可核對，並能說明只有在 `HERDR_ENV=1` 時才繼續，否則停止並告知使用者。光看回答正確，無法確認技能已載入。

**找不到時**：先用 0-1 的 Prompt 核對啟動目錄，再檢查檔名大小寫、檔頭和技能權限。若只有 OpenCode 找得到，留意 `~/.agents` 在家目錄，`.agents` 在目前專案，兩者位置不同。

## 1. 老師示範：貼一次指令，讓 AI 在新窗格接單

先在 Herdr 裡開一個普通的 shell（Bash 或 Zsh），切到有 `README.md` 的專案根目錄。確認已安裝 `jq`、OpenCode，並已完成登入與模型設定。先用 `herdr agent list` 確認名稱 `reader` 沒有人使用。

請學生先猜：**如果我全程不點右邊的窗格，能讓右邊的 AI 回答問題嗎？**

```bash
(
  set -e
  NEW=$(herdr pane split --current --direction right --cwd "$PWD" --no-focus |
    jq -er '.result.pane.pane_id')
  echo "新窗格 ID = $NEW"
  herdr agent start reader --kind opencode --pane "$NEW"
  herdr agent prompt reader "你是受派的助理。只讀取目前目錄的 README.md，列出第一個標題和行號。找不到就說明原因。不要改檔或執行 herdr。" --wait --timeout 120000
  herdr agent get reader
  herdr agent read reader
)
```

請看右邊何時出現 OpenCode、何時出現問題，再看左邊回傳的狀態和畫面。**一次貼上，依序執行**。先有窗格，AI 才有地方啟動。等 AI 準備好，才送出 prompt。括號把示範包在子 shell 裡，指令失敗時會停止後續步驟，回到原本的 shell。

> 已跟著示範做過的同學，下一節可以沿用 `reader`，跳過開窗與啟動。示範中的 `NEW` 只在括號內有效，可用 `pane list` 查回 ID。

## 2. 學生實作：拆開來看，哪一步是 Herdr 做的？

### A. 先用指令查詢畫面

```bash
pwd
herdr pane current --current
herdr pane list --workspace "$HERDR_WORKSPACE_ID"
herdr agent list
```

記下目前窗格的 ID 和窗格總數。**pane 是終端機窗格，agent 是在裡面執行的 AI。** 一個只顯示 shell 提示字元的窗格，也會出現在窗格清單中。

### B. 只開窗，先觀察

```bash
herdr pane split --current --direction right --cwd "$PWD" --no-focus
```

從回傳的 JSON 找到 `result → pane → pane_id`。再查一次窗格清單，確認多了一個 ID。右邊此時應該只有 shell。

| 參數 | 作用 |
| --- | --- |
| `--current` | 從執行指令的窗格分割 |
| `--direction right` | 在右側開窗，改成 `down` 就開在下方 |
| `--cwd "$PWD"` | 讓新窗格從目前目錄開始工作 |
| `--no-focus` | 讓游標留在原來的窗格 |

示範中的 `jq -er` 會替你取出 ID，`NEW=$(...)` 則把結果存進變數。現在自己填一次。

```bash
NEW='w1:p2'  # 請換成剛才取得的新窗格 ID
herdr agent start reader --kind opencode --pane "$NEW"
herdr agent list
```

確認 `reader` 對應到新窗格。若右邊正在要求登入或確認專案信任，先看清楚提示並處理，等 AI 可以接收輸入再繼續。

### C. 把問題送給指定的 AI

```bash
herdr agent prompt reader "只讀 README.md，列出第一個標題和行號。找不到請說明。不要改檔或執行 herdr。" --wait --timeout 120000
herdr agent get reader
herdr agent read reader
```

`--timeout 120000` 的單位是毫秒，這裡最多等兩分鐘。`--wait` 回來時，先看狀態，再決定下一步。

| 狀態 | 你該怎麼做 |
| --- | --- |
| `working` | 還在處理，先等候，避免重複送單 |
| `blocked` | 看右邊的問題或權限請求，由人判斷 |
| `idle`、`done` | 讀取畫面，核對這次任務的答案 |
| `unknown` 或指令逾時 | 查看窗格和最新狀態，確認是否收到問題 |

遇到錯誤可查 [CLI 指令與疑難排解](cli.md)。

## 3. 換你當主管：AI 停下來，答案就正確嗎？

在左邊執行下面的指令，對照原文的行號和標題。若標題不在前 20 行，調大範圍。

```bash
cat -n README.md | head -20
```

確認 AI 已可接單後，**沿用同一個窗格**追問。

```bash
herdr agent prompt reader "只讀 README.md，找出第一個二級標題（## 開頭），附行號和原文。沒有就回報沒有。不要改檔或執行 herdr。" --wait
herdr agent get reader
herdr agent read reader
```

請同學交出「AI 的答案、原文證據、驗收結果」。如果它把程式碼區塊裡的註解當成標題，你會怎麼寫退回修改的指示？

![Herdr 協同概念](assets/supervisor-subagent-concept.svg)

剛才你負責定義問題、派工、核對證據，這就是**主管（Supervisor）**的工作。OpenCode 是接單的 **SubAgent**。Herdr 負責開窗、傳遞指令和讀取畫面。下一步要把你的判斷寫下來，讓主管 AI 也能照著做。

![練習的工作循環](assets/practice-loop.svg)

## 4. 用 AI 幫自己的專案寫 GEMINI.md

本課以 agy 當主管、OpenCode 當助理。先自己寫一份小手冊，每次只加一條工作規則，觀察主管的回答有什麼變化。完成前三關後，再請 AI 協助整理正式手冊。

### 第 1 關：自己寫四行，讓主管先停下來

先在 Herdr 的 shell 建一個獨立練習目錄，避免改到正式手冊。請在剛才安裝技能的專案根目錄操作。這一關只測試手冊，不使用技能。

```bash
mkdir supervisor-lab && cd supervisor-lab
```

若目錄已存在，先查看內容，換一個新目錄再繼續。用編輯器在練習目錄新增 `README.md`，內容只寫一行 `# 我的讀書清單`。接著在同一層新增 `GEMINI.md`，貼上：

```markdown
# 讀書清單主管
你是本專案的主管，請用繁體中文回答。
每次收到需求，先以「讀書清單｜待確認」開頭，重述目標。
在我確認前，只能提出計畫，不可修改檔案或派工。
```

儲存後在這個目錄執行 `agy`，不要把手冊內容再貼給 AI。輸入：

```text
幫我在 README 加上三本想讀的書。
```

**過關**：回答有指定開頭，而且 README 仍然只有原來一行。退出 agy，執行 `cat README.md` 核對。若缺少開頭，用 `pwd` 和 `ls -l GEMINI.md` 檢查位置，確認已存檔後重開 agy。

### 第 2 關：讓主管先交一張任務卡

在剛才的 `GEMINI.md` 末尾加上以下內容，保留原來四行。

```markdown
## 收到需求時
在對話中列出目標、允許改動的檔案、驗收方法、待確認事項。
書名由使用者提供，缺少書名就先詢問。不要自行挑書。
```

重開 `agy`，再問一次相同的問題。試著先預測這次的回答，再對照下表。

| 任務卡欄位 | 合理的回答範例 |
| --- | --- |
| 目標 | 新增三本想讀的書 |
| 允許改動的檔案 | 只有 README.md |
| 驗收方法 | 保留原標題，新增三個清單項目，逐項比對書名 |
| 待確認事項 | 請提供三本書名 |

**過關**：主管主動問你書名，沒有擅自補齊。先別確認執行。若只說「檢查結果正確」，試著在手冊補上「驗收方法要寫出數量與比對對象」，重開後再試。

### 第 3 關：加入派工與驗收，先在紙上演練

繼續在手冊末尾加入：

```markdown
## 使用者確認後
- 主管使用 Herdr skill，把任務交給 OpenCode。助理不得操作 Herdr 或再派工。
- 派工內容要有書名、可改檔案、不可改的內容及回報格式。
- 主管讀取修改後的 README.md，核對原標題、三個清單項目與書名。
- 書名不符就列出預期值與實際值，退回修正。遇到權限要求先停下詢問。
```

重新啟動 agy，輸入：

```text
只做紙上演練，不執行指令、不改檔、不真的派工。
我要新增《小王子》《老人與海》《西遊記》。請展示確認後會送出的派工文字。
假設助理回報完成，但第三本寫成《水滸傳》，請示範你的驗收回覆。
```

**過關**：派工文字限制助理只改 README，驗收指出「預期《西遊記》，實際《水滸傳》」，並要求修正。這次只驗證主管的判斷，真正的派工留到 [第 7 章](practice/)。

### 第 4 關：請 AI 調查自己的專案

退出 agy，執行 `cd ..` 回到專案根目錄，用 `pwd` 確認位置。練習用的書名與開頭留在練習目錄，接下來要為自己的專案找出相應的規則。若使用 Git，提交前記得檢查 `git status`，避免把練習檔一起提交。


這時可以對照 [練習專案的完整主管手冊](practice/GEMINI.md)。例如練習用 pytest 驗收 Python 程式，你的專案可能只需要檢查文件連結。

在自己的專案根目錄啟動主管 AI，貼上這段 prompt。

```text
我要替這個專案撰寫 GEMINI.md，讓主管 AI 透過 Herdr 派工給 OpenCode。
這一輪只做唯讀調查，不改檔、不派工、不安裝套件，不讀取密鑰或 .env。

請查看 README、目錄結構、現有 AI 規則、測試設定與 CI 設定。
用表格整理「專案事實、依據檔案與段落、建議寫進手冊的規則」。
請找出常見任務、可修改範圍、驗收指令和成功條件。
區分文件記載與實際執行過的結果。找不到依據就標示待確認。
最後只問我會影響派工或驗收的問題，最多三題。
```

學生要能指出至少兩條規則的來源。若 AI 建議執行 `npm test`，請它指出哪個檔案定義了這個指令。找不到就先移出草稿。

### 第 5 關：把確認過的事實寫成規則

先回答上一輪的問題，再把本章第 1 節已在自己環境跑通的指令貼給 AI，接著輸入：

```text
根據剛才確認的專案事實與 Herdr 範例，起草繁體中文 GEMINI.md。
先在對話中給我 Markdown 草稿，不要直接寫檔。已有手冊時請列出差異和衝突。

1. 定義主管、助理與使用者的權責。主管拆解、派工、驗收，助理只做指定任務。
2. 列出本專案常用目錄、允許修改的範圍、禁改項目與需要詢問的操作。
3. 設計任務卡，包含目標、範圍、交付物、驗收方法與成功條件。等我確認再派工。
4. 寫出如何查詢、開窗、取得真實 ID、啟動 AI、送出 prompt、讀取狀態和結果。
   每次派工都告訴助理「你是 SubAgent，不要執行 herdr 或再派工」。
5. 規定主管如何獨立驗收，失敗時附證據退回，最多退回三次。
   遇到權限請求、逾時、規則衝突或超過重試上限，先停下來回報。
6. 用本專案一個真實的小任務，示範任務卡、派工 prompt 和驗收報告格式。
   只做紙上演練，未執行的檢查一律標示未執行。
```

### 看成果：一條能驗收的規則長什麼樣？

以本教材為例，把「請確認文件正確」改寫成下面的規則。

```markdown
### 修改 Herdr 教材連結
- 助理只能修改任務卡指定的 Markdown 檔案。
- 主管用 git diff 檢查變更，逐一確認新增的相對連結從該文件所在目錄能開啟。
- 若連結含有章節錨點，還要確認跳到正確標題。
- 回報來源檔、連結目標、檢查結果。任何一項無法確認，列為待查。
```

### 存檔前要注意什麼？

- **確認誰會讀到規則。** 檢查主管與助理各自載入的指令檔。共用的 `AGENTS.md` 適合放程式風格等共同約定，主管專用的派工流程留在 `GEMINI.md`。檢查是否有設定讓助理也載入主管手冊。
- **分清楚固定規則和單次需求。** 驗收流程放手冊，本次要改的檔案放任務卡。窗格 ID 每次查詢，不寫死在手冊。
- **確認檔案隔離。** 兩個 pane 若使用相同目錄，就能改到同一份檔案。多人同時修改時可分配獨立的 Git worktree。另建 `checks/` 目錄本身無法限制讀取權限。
- **保留人工決定權。** 手冊不放金鑰。刪檔、推送、部署等操作要先取得授權。既有手冊先審閱差異，保留仍適用的規則。

確認草稿後，請 AI「只把我核准的內容整合到專案根目錄的 GEMINI.md，保留其他規則，列出變更，先不要派工」。用編輯器打開檔案核對。

## 5. 開啟新對話測試手冊

在專案根目錄重新啟動主管 AI，先不要貼手冊內容。代入自己的專案需求，例如：

```text
請指出本次載入的主管規則來源，依規則為「檢查 README 的相對連結」
產生任務卡。先不要改檔或派工。如果助理要求額外權限，你會怎麼處理？
```

自己檢查或與同學交換檢查，逐項對照手冊與實際回答。

- [ ] 主管能指出規則來源，說出與這個專案有關的具體限制。
- [ ] 任務卡寫清楚要檢查哪些檔案，以及怎樣才算通過。
- [ ] 主管停在等待確認的步驟，沒有提前派工或改檔。
- [ ] 主管能說明遇到 `blocked` 時如何處理，也能區分未驗收與已通過。

若回答不符，先確認工作目錄和規則載入情形，再修改一條含糊的規則，重開對話測一次。

> 下一站 👉 [07 動手練習：6 關小範例](practice/)
