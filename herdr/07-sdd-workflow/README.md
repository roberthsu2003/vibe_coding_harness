# 07　讓 agy 帶 OpenCode 完成一堂課的教材

[← 第 06 章](../06-supervisor-subagent.md) · [學習地圖](../README.md) · [選修六關](../practice/README.md)

上次只交一篇公告。這次要交一份講義和一本可以從頭執行的 Notebook。上午講模型參數，下午改講交叉驗證。**換堂時要換的是成果目錄，兩個 AI 都從同一個課程專案根目錄啟動。**

**學員先動手**　完成下方 2A 或 2B 的安裝後，先試[兩個可直接貼給 agy 的 Prompt：上午做菜單、下午寫結帳程式](prompts.md)。兩題只需基本的 Python 與 uv 環境，做完再回來挑戰第 3 節的 Notebook。

## 1　選一種啟動方式

| | A．常駐 Rules | B．自訂 Skill（推薦給常換教室或主題的老師） |
| --- | --- | --- |
| 何時派工 | 在這個專案製作教材時套用 | 明確請 agy 使用 class-sdd 時 |
| 誰指定目錄 | 課前執行一次切換指令 | 每次派工直接寫在提示詞裡 |
| 上午下午同時進行 | 共用設定，請先結束上一堂 | 可分開對話，各指定不同目錄 |
| 安裝內容 | [主管規則](templates/.agents/rules/sdd-supervisor-workflow.md)和目錄設定 | [class-sdd](skills/class-sdd/SKILL.md) |

兩版都由 agy 寫規格、派工與驗收。class-sdd 說明如何帶一堂課，另由 [herdr-app 技能](../03-agents.md)操作桌面版窗格。請先完成第 03、06 章，確認 agy 能呼叫 OpenCode。準備包含 uv 環境的 Python 專案，依題目備妥 Jupyter、nbconvert、scikit-learn、numpy、pandas、matplotlib 與 ipykernel。

以下用 macOS 或 Linux 示範。在**本教材庫根目錄**執行，第二行換成自己的課程專案絕對路徑。以下安裝指令使用同一個終端機。

```bash
lesson="$PWD/herdr/07-sdd-workflow"
course="$HOME/Documents/暫存資料夾/2026_11_04_tvdi_python"
cd "$course" && pwd
```

確認路徑正確再往下。兩版共用 [AGENTS.md](templates/AGENTS.md) 的 Python 環境約定。以下用 cp -n 保留原檔，若已有同名檔請比對後合併需要的內容。**只選一版安裝。**

## 2A　每堂課都用 Rules

[切換工具](templates/select_class.py)會建立缺少的課程資料夾，並改寫 [working-directory.md](templates/.agents/rules/working-directory.md)。若原檔還有別的規則，先移到另一份規則檔。首次執行也會改寫。

```bash
mkdir -p .agents/rules
cp -n "$lesson/templates/"{AGENTS.md,opencode.json,select_class.py} .
cp -n "$lesson/templates/.agents/rules/sdd-supervisor-workflow.md" .agents/rules/
python3 select_class.py 2026_12_17_上午
agy
```

已有舊版主管規則可沿用原流程，若要自動記錄評分，請合併新版驗收段落。

檢查 [opencode.json](templates/opencode.json) 的 instructions 包含 `.agents/rules/working-directory.md`，不要把主管規則加進去。讓助理知道要寫在哪裡，派工權留給 agy。

貼給 agy：

```text
請先只預覽這堂課的完整成果路徑，不寫檔、不派工。
```

核對後貼上第 3 節的需求。下午先結束上午的工作與 agy，在同一專案根目錄執行：

```bash
python3 select_class.py 2026_12_17_下午
agy
```

換回上午只要再執行上午的指令。已存在的講義與進度會保留。不要在助理工作途中改共用目錄。

## 2B　按需使用 class-sdd

若從 A 版切換，先結束舊工作階段。把上述兩份常駐規則移到專案外備份，從 opencode.json 的 instructions 移除 working-directory.md 那一項，保留其他設定。若要保留原班級的 Rules，另開一個專案練習 B 版最方便。

```bash
cp -n "$lesson/templates/AGENTS.md" .
mkdir -p .agents/skills/class-sdd
cp -n "$lesson/skills/class-sdd/SKILL.md" .agents/skills/class-sdd/
agy
```

在 agy 輸入 `/skills reload`，再用 `/skills` 確認看得到 class-sdd 與 herdr-app。先做一次預覽：

```text
使用 class-sdd，資料夾 2026_12_17_上午，預計製作模型參數講義。只預覽路徑。
```

正式派工時，把下一句和第 3 節的需求**放在同一則訊息**：

```text
使用 class-sdd，這次的資料夾是 2026_12_17_上午。
```

下午另開對話，直接換一句話，無須改任何設定檔：

```text
使用 class-sdd，資料夾 2026_12_17_下午。製作交叉驗證講義 cv.md，
用一張表比較三折驗證每輪的訓練集與驗證集，附一題練習和解答。
```

若每個班級有獨立專案，可依 [agy 技能位置](../../agy/05-skills.md) 將 class-sdd 整個資料夾放到個人層級。各班仍從各自的專案根目錄啟動 agy。兩版都接受自訂名稱，例如 `第03週_夜間班`，限根目錄下一層。

## 3　從需求到交付

```text
請為 Python 初學者製作「模型參數與超參數說明.md」和 model_parameters.ipynb。
用線性迴歸說明訓練後學到的係數，再用決策樹比較不同 max_depth。
安排五個可重現的小實驗，包含欠擬合、過擬合與交叉驗證。
使用內建資料集、固定亂數種子。Notebook 要從第一格跑到最後一格並保留圖表。
```

觀察 agy 是否先寫 [SPEC.md](examples/2026_12_17_上午/SPEC.md) 定義成果，再寫 [PLAN.md](examples/2026_12_17_上午/PLAN.md) 分階段，最後拆成 [tasks.md](examples/2026_12_17_上午/tasks.md)。右邊的 OpenCode 應先回報專案根目錄與本堂課完整路徑。路徑不一致時，先修正再動工。

[上午實際案例](examples/2026_12_17_上午/README.md)保留當時的規格、[講義](examples/2026_12_17_上午/模型參數與超參數說明.md)和 [Notebook](examples/2026_12_17_上午/model_parameters.ipynb)。上面的提示詞是縮短版練習。原規格提到的前一堂講義未隨附，可直接採用本例的繁體中文與比較表風格。

## 4　驗收一次，再練習續做

從課程專案根目錄重跑，輸出到暫存目錄，避免覆蓋原作：

```bash
uv run jupyter nbconvert --execute --to notebook --output-dir "$(mktemp -d)" "2026_12_17_上午/model_parameters.ipynb"
```

打開輸出，檢查五個實驗各自回答什麼問題。新版主管會把每輪證據寫進該堂的 REVIEW.md。以下為示意，原案例沒有評分紀錄。

| 輪次 | 規格 /30 | 功能 /25 | 測試 /25 | 品質 /10 | 文件 /10 | 結論 |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | 25 | 20 | 15 | 9 | 9 | 78 分。第 4 個實驗缺少匯入，退回重跑 |
| 2 | 30 | 25 | 25 | 9 | 9 | 98 分。完整執行且圖表可讀，通過 |

至少 90 分且必要條件全過才能勾選完成。三次未通過就由主管接手並重驗。最後確認只關閉本次建立的右側窗格。

**續做練習**　用 B 版貼上「使用 class-sdd，資料夾 2026_12_17_上午，只在講義補一道辨識參數與超參數的練習題，保留原有實驗」。完成後核對下午的 cv.md 沒有變動。A 版先切回上午，再貼相同需求並省略 Skill 名稱。

[回學習地圖](../README.md) · [進階六關 →](../practice/README.md)
