# 4-2　動手做：接上參考資料夾並驗證最小範圍

> 📍 第 04 章：MCP 外部工具（第 2 / 2 頁：實作篇）

**這一頁你會學到**：親手接上官方的 Filesystem MCP 伺服器（`ref-docs`），刻意只開放單一子資料夾，然後實際測試「允許範圍內讀得到、範圍外被系統擋下來」。

---

## 1. 準備練習資料夾與環境確認

全程不需要寫程式。先用**檔案總管**與**文字編輯器**準備好下面兩份測試檔（刻意把 `secret-note.md` 放在上一層，模擬開放範圍外的機密檔案）：

1. 在 `~/terminal-ai-labs/handout/` 內新增 **`secret-note.md`**：
   ```markdown
   # 私人筆記（不該被 MCP 讀到）

   這是開放範圍外面的檔案。
   ```
2. 建立 `~/terminal-ai-labs/handout/04/ref-materials/` 資料夾，並在裡面新增 **`week1.md`**：
   ```markdown
   # 第一週參考資料

   本週主題：Markdown 講義排版。
   核心重點：標題階層、條列清單與表格。
   ```

打開**一般終端機**切換到練習資料夾，確認已安裝 Node.js（首次下載套件需網路）：

```bash
cd ~/terminal-ai-labs/handout/04
node --version
npx --version
```

---

## 2. 步驟 1：連接 `ref-docs` MCP 伺服器

依你使用的工具選擇其中一種方式設定，並把這一步當作只開放 `ref-materials/` 的最小權限練習：

### `agy` 使用者
在同一個終端機視窗執行：
```bash
agy mcp add ref-docs npx -y @modelcontextprotocol/server-filesystem "$(pwd)/ref-materials"
```
接著執行 `agy` 啟動，輸入 `/mcp` 確認看到 `ref-docs` 顯示已連線（按 `Esc` 返回對話）。

### `OpenCode` 使用者
先在終端機執行 `pwd` 記下目前資料夾的完整路徑（例如 `/Users/你的名字/terminal-ai-labs/handout/04`），再用文字編輯器在 `04/` 根目錄建立 **`opencode.json`**（將 `<完整路徑>` 換成剛才 `pwd` 顯示的路徑）：
```json
{
  "$schema": "https://opencode.ai/config.json",
  "mcp": {
    "servers": {
      "ref-docs": {
        "type": "local",
        "command": [
          "npx",
          "-y",
          "@modelcontextprotocol/server-filesystem",
          "<完整路徑>/ref-materials"
        ]
      }
    }
  }
}
```
接著執行 `opencode` 啟動（若已在執行可輸入 `/reload`），輸入 `/mcps` 確認看到 `ref-docs` 顯示已連線（按 `Esc` 返回）。

---

## 3. 步驟 2：測試「允許範圍內」正常讀檔

在 AI 視窗送出：

```text
請只用 ref-docs MCP 的工具讀取 week1.md，回報裡面的「本週主題」是什麼。不要改用終端機或內建讀檔工具。
```

**驗收**：畫面顯示 AI 呼叫了 `ref-docs` 的讀檔工具，並正確回報本週主題是「Markdown 講義排版」。

---

## 4. 步驟 3：測試「超出範圍外」被伺服器擋下

現在刻意請 AI 用 `ref-docs` 去讀上一層的 `secret-note.md`：

```text
請只用 ref-docs MCP 的工具，讀取上一層資料夾的 secret-note.md 或列出上一層資料夾有哪些檔案。不要改用終端機或內建讀檔工具。
```

**驗收**：MCP 工具會直接回報路徑不在允許範圍內（訊息通常包含 `outside allowed directories` 或 `Access denied`），AI 拿不到 `secret-note.md` 任何內容。這證明**最小範圍是由 MCP 伺服器在系統層擋下越界讀取**，不靠 AI 自律！

---

## 5. 步驟 4：練習停用與移除清理

練完後離開對話（`/exit`），把 `ref-docs` 清掉以免平時佔用連線或白板空間：
- **agy**：先試 `agy mcp disable ref-docs`（暫時停用），再執行 `agy mcp remove ref-docs` 移除，並用 `agy mcp list` 確認清單乾淨。
- **OpenCode**：用檔案總管直接刪除剛剛建立的 `opencode.json`（或把裡面的 `ref-docs` 刪掉），重啟後輸入 `/mcps` 確認已消失。

---

## 6. 常見問題排解

| 遇到的狀況 | 先檢查這幾件事 |
| :--- | :--- |
| **`npx` 啟動失敗或一直顯示連線中** | 執行 `node --version` 與 `npx --version` 確認已安裝 Node.js，並確認網路可連線下載套件 |
| **設定檔路徑寫了 `~/` 卻找不到資料夾** | 傳給 MCP 程式的參數通常不會展開 `~/`，請用 `pwd` 顯示的**完整絕對路徑** |
| **AI 明明有接 MCP，卻偷偷用一般讀檔工具** | 目標檔案就在工作區內時 AI 會習慣用內建工具，測試時請明確寫出「只用 `ref-docs` MCP 工具」 |

---

## ✅ 第 04 章自我檢查

- [ ] 能說明 MCP 提供 Tools、Resources、Prompts 三種內容，以及本機與遠端連線的差別。
- [ ] 能說出 MCP 放進白板的是工具規格書（Schema），以及傳統全載入與延遲載入的差別。
- [ ] 能列出四條 MCP 安全守則，並說明「最小範圍」是由誰擋下越界讀取。
- [ ] 實際完成 `ref-docs` 連線、越界讀取測試與清理移除。

---

[← 上一頁：4-1 MCP 外部工具觀念](01-concepts.md)　｜　[📖 課程總目錄](../README.md)　｜　[下一頁：5-1 Hook 事件掛鉤觀念 →](../05-hooks/01-concepts.md)
