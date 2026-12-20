# 03-B　B 區：專案規則與檢查

> ★ 入門　｜　[← A 區：連線與模型](a-models.md)　｜　[回到 03 斜線指令總覽](../03-slash-commands.md)　｜　下一區：[C 區：復原與對話管理 →](c-session.md)

**這一區解決的問題**：「怎麼讓 AI 自動產生這個資料夾的寫作規矩？AI 改完 Markdown 檔案後，怎麼檢查它改了哪幾行、有沒有遺漏？」

---

## 開始前：建立本節練習資料夾

先完成[課堂練習準備](../../practice/README.md)的工具確認與教材下載，再在**一般終端機**逐行執行：

```bash
python3 ~/terminal-ai-course/practice/prepare.py ~/terminal-ai-labs/opencode/03-b
cd ~/terminal-ai-labs/opencode/03-b
opencode
```

看到目的資料夾已存在時，直接 `cd` 進去接續；要重做則把路徑最後一段改成 `03-b-retry`。本節的程式、筆記與初始 Git commit 都已準備好。

---

## 1. 指令介紹

### `/init`：產生專案規則（`AGENTS.md`）

進到一個新的筆記或專案資料夾時，可以用 `/init` 請 AI 自動建立規則檔：

```text
/init 請用繁體中文撰寫，並規定所有 Markdown 筆記的大標題下都要有一段重點摘要
```

- **結果**：AI 會瀏覽目前的資料夾，建立或更新 `AGENTS.md` 規則檔。後面那句補充要求可以省略，有寫的話 AI 會照著寫進規則裡。完整用法見 [06 AGENTS.md 專案規則](../06-agents-md.md)。

> [!NOTE]
> 如果剛啟動時選單裡還沒看到 `/init`，稍等幾秒再打一次即可。

---

### `/diff`：看 AI 改了什麼

當 AI 幫你新增或修改了 `.md` 檔案後，輸入：

```text
/diff
```

- **結果**：開啟差異檢視器（Diff Viewer），綠色 `+` 代表新增的行，紅色 `-` 代表刪除的行。看完按 `Esc` 或 `q` 關閉。

> [!TIP]
> 養成好習慣：**AI 改完檔案後，先打 `/diff` 看一眼改了哪些地方！**

---

### `/review`：請 AI 幫忙檢查修改內容

想請 AI 用「審稿人」的角度，幫你檢查剛剛修改過的檔案有沒有錯字、語意不通或遺漏的地方：

```text
/review
```

- **結果**：AI 會檢查目前還沒 commit 的所有檔案變更，列出問題與改進建議。
- **進階用法**：後面也可以指定要檢查的分支或 commit（例如 `/review main`）。

---

## 完整小範例：確實產生可檢查的差異

本章素材已含 reading-notes.md 與初始 commit，無需先建立自己的筆記專案。

1. 執行前面的 `/init`，打開 `AGENTS.md` 確認寫入了摘要要求。
2. 送出 `請在 reading-notes.md 開頭新增三點摘要，原來的三句話完整保留。`，等 AI 完成。
3. `/diff` 中選 reading-notes.md，應看見摘要新增的綠色行；若看到原句被刪，按 Esc 返回，要求 AI 恢復原句再檢查。
4. 輸入 `/review`，請它核對原句保留、摘要數量、Markdown 格式。沒有問題時，回覆「未發現問題」也可以，不要求一定挑錯。

**驗收**：一般終端機執行 `git diff -- reading-notes.md` 顯示新增摘要，並用檔案總管或編輯器打開 `reading-notes.md` 確認仍包含「先列出三項重要任務」「一次專心做一件事」「睡前回顧完成進度」。本題尚未 commit，因此 `/review` 有明確可審查的改動。

**分支比較選做**：一般終端機執行 `git switch -c review-practice`，執行 `git add AGENTS.md reading-notes.md`，再執行 `git -c user.name=Classroom -c user.email=classroom@example.invalid -c commit.gpgsign=false commit -m "docs: practice note review"`，回 OpenCode 執行 `/review main`。**驗收**：比較內容含本次摘要與規則。完成後留在此練習分支即可。

## ✅ 動手練習：建立筆記規則並檢查 Markdown 修改差異

這個練習**完全不寫程式**，只透過 `.md` 檔案體驗「訂規矩 → 寫筆記 → 看差異 → 請 AI 審稿」的完整流程：

| 步驟 | 在對話框輸入 | 觀察重點 |
| :---: | :--- | :--- |
| **1** | `/init 請用繁體中文撰寫，規定這個資料夾專門用來放讀書筆記，每篇筆記開頭都要有日期與三點摘要` | 觀察 AI 自動產生的 `AGENTS.md` 規則檔內容 |
| **2** | `請幫我建立 reading-notes.md，寫一篇關於「時間管理」的簡短讀書筆記` | 看看 AI 是不是自動遵守剛才 `AGENTS.md` 規定的格式？ |
| **3** | `請在 reading-notes.md 最下面新增一個「本週行動清單」表格` | 讓 AI 修改剛剛建立的 Markdown 檔案 |
| **4** | `/diff` | 打開差異檢視器，觀察綠色 `+` 標示出的新增內容（看完按 `Esc` 關閉） |
| **5** | `/review` | 請 AI 當審稿人，檢查剛才寫好的筆記與規則有沒有可以改進的地方 |

---

[← A 區：連線與模型](a-models.md)　｜　[回到 03 斜線指令總覽](../03-slash-commands.md)　｜　下一區：[C 區：復原與對話管理 →](c-session.md)
