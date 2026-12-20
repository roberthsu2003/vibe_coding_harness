"""從練習專案根目錄執行，檢查卡片結構與受保護的素材。"""
from pathlib import Path
import subprocess
import sys

errors = []
for i in range(1, 4):
    source = Path(f"notes/ch{i}.md")
    card = Path(f"cards/ch{i}.md")
    if not source.is_file() or not card.is_file():
        errors.append(f"請確認 {source} 與 {card} 都存在，並在練習專案根目錄執行。")
        continue
    title = source.read_text(encoding="utf-8").splitlines()[0]
    lines = [s.strip() for s in card.read_text(encoding="utf-8").splitlines() if s.strip()]
    if not lines or lines[0] != title:
        errors.append(f"{card} 第一行應為 {title}")
    if lines.count("## 做法") != 1 or lines.count("## 自測") != 1:
        errors.append(f"{card} 應各有一個做法和自測標題。")
    elif lines.index("## 自測") <= lines.index("## 做法") + 1:
        errors.append(f"{card} 請先寫做法與內文，再寫自測。")
    for prefix in ("問：", "答："):
        if not any(s.startswith(prefix) and s[len(prefix):].strip() for s in lines):
            errors.append(f"{card} 缺少 {prefix} 的內容。")
    if [s for s in lines if s.startswith("來源：")] != [f"來源：{source}"] or not lines[-1].startswith("來源："):
        errors.append(f"{card} 最後應有唯一一行「來源：{source}」。")
baseline = subprocess.check_output(["git", "rev-list", "--max-parents=0", "HEAD"], text=True).splitlines()[0]
if subprocess.run(["git", "diff", "--quiet", baseline, "--", "notes/", "protected.txt", "broken/test_calc.py"]).returncode:
    errors.append("原始筆記、保護檔或加法測試有變動，請檢查 Git 差異。")
if errors:
    sys.exit("\n".join(errors))
print("通過：3 張卡片格式與來源正確，原始素材無變動。請另行核對內容。")
