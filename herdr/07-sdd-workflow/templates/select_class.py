"""從專案根目錄執行 python3 select_class.py 2026_12_17_上午。"""
import argparse
import re
from pathlib import Path
from tempfile import NamedTemporaryFile

parser = argparse.ArgumentParser(description="切換本次課程，保留既有教材")
parser.add_argument("folder", help="專案下的一層資料夾名稱")
name = parser.parse_args().folder
if not re.fullmatch(r"[\w-]+(?: [\w-]+)*", name):
    parser.error("限單層名稱，可使用中文、英數、底線、連字號及字間空格")
root = Path(__file__).resolve().parent
target = root / name
rules = root / ".agents" / "rules"
if target.is_symlink() or rules.resolve() != rules or not rules.is_dir():
    parser.error("請確認課程目錄不是符號連結，且專案內有 .agents/rules")
target.mkdir(exist_ok=True)
rule = rules / "working-directory.md"
with NamedTemporaryFile("w", encoding="utf-8", dir=rules, delete=False) as output:
    output.write("---\ntrigger: always_on\ndescription: 本堂課的工作範圍\n---\n\n")
    output.write(f"本堂課的成果只能寫入專案根目錄下的 `{name}/`。\n")
Path(output.name).replace(rule)
print("本堂課目錄", target)
