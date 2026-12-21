"""待辦清單。將資料保存在目前工作目錄。"""
import argparse
import json
from datetime import date, datetime
from pathlib import Path

DATA = Path("todos.json")
LEVELS = ("最低", "低", "中", "高", "最高")


def deadline(value):
    try:
        if date.fromisoformat(value).isoformat() == value:
            return value
    except ValueError:
        pass
    raise argparse.ArgumentTypeError("請輸入有效日期，例如 2027-06-01")


def parse_args():
    parser = argparse.ArgumentParser(description="管理待辦事項")
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("list", help="顯示所有事項")
    add = commands.add_parser("add", help="新增事項")
    add.add_argument("title", help="事項名稱")
    add.add_argument("--priority", choices=LEVELS, default="中")
    add.add_argument("--due", type=deadline)
    done = commands.add_parser("done", help="標記完成")
    done.add_argument("number", type=int, help="事項編號")
    edit = commands.add_parser("edit", help="修改優先順序或截止日期")
    edit.add_argument("number", type=int, help="事項編號")
    edit.add_argument("--priority", choices=LEVELS)
    dates = edit.add_mutually_exclusive_group()
    dates.add_argument("--due", type=deadline)
    dates.add_argument("--clear-due", action="store_true")
    return parser.parse_args()


def main():
    args = parse_args()
    items = json.loads(DATA.read_text(encoding="utf-8")) if DATA.exists() else []
    if args.action == "add":
        if not args.title.strip():
            raise SystemExit("請輸入事項名稱")
        items.append({
            "title": args.title.strip(),
            "created": datetime.now().isoformat(),
            "done": False,
            "priority": args.priority,
            "due": args.due,
        })
    elif args.action in ("done", "edit"):
        if not 1 <= args.number <= len(items):
            raise SystemExit("找不到這個事項編號")
        item = items[args.number - 1]
        if args.action == "done":
            item["done"] = True
        else:
            if args.priority:
                item["priority"] = args.priority
            if args.due or args.clear_due:
                item["due"] = args.due
            if not (args.priority or args.due or args.clear_due):
                raise SystemExit("請指定要修改的等級或日期")

    if args.action != "list":
        DATA.write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")

    if not items:
        print("目前沒有待辦事項")
    for number, item in enumerate(items, 1):
        status = "已完成" if item["done"] else "未完成"
        label = f"{number}. [{status}] {item['title']}"
        level = item.get("priority", "中")
        due = item.get("due") or "未設定"
        print(f"{label}｜優先順序：{level}｜截止日期：{due}")


if __name__ == "__main__":
    main()
