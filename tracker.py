"""Expense tracker (EdVyro Python Task 1).

    python tracker.py add --date 2026-12-07 --category Food --amount 120 --note "Lunch"
    python tracker.py list
    python tracker.py summary --month 2026-12
    python tracker.py --file sample_data/expenses_sample.csv summary --month 2026-11

Replace every NotImplementedError. The command-line part (main) is done for you, except the summary printout.
"""
import argparse
import csv
import datetime
import sys

FIELDS = ["date", "category", "amount", "note"]
CATEGORIES = ["Food", "Travel", "Books", "Mobile", "Rent", "Fun", "Other"]
DEFAULT_FILE = "expenses.csv"



def parse_amount(text):
    """Return a positive float."""

    text = text.strip()

    if text == "":
        raise ValueError("Amount cannot be empty.")

    try:
        amount = float(text)
    except ValueError:
        raise ValueError("Please enter a valid number.")

    if amount <= 0 or amount == float("inf") or amount != amount:
        raise ValueError("Amount must be greater than zero.")

    return amount


def parse_date(text):
    """Accept YYYY-MM-DD and return a date."""

    try:
        date = datetime.date.fromisoformat(text)
    except ValueError:
        raise ValueError("Invalid date. Use YYYY-MM-DD format.")

    if date.isoformat() != text:
        raise ValueError("Date must be in YYYY-MM-DD format.")

    return date




def load_expenses(path):
    """Load expenses from a CSV file."""

    expenses = []

    try:
        with open(path, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                expense = {
                    "date": row["date"],
                    "category": row["category"],
                    "amount": float(row["amount"]),
                    "note": row["note"]
                }

                expenses.append(expense)

    except FileNotFoundError:
        return []

    return expenses




def save_expense(path, expense):
    """Save one expense to a CSV file."""

    try:
        with open(path, "r", encoding="utf-8") as file:
            file_has_data = bool(file.read(1))

    except FileNotFoundError:
        file_has_data = False

    with open(path, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)

        if not file_has_data:
            writer.writeheader()

        writer.writerow(expense)




def month_summary(expenses, month):
    """Calculate the monthly expense summary."""

    try:
        datetime.datetime.strptime(month, "%Y-%m")
    except ValueError:
        raise ValueError("Invalid month. Use YYYY-MM format.")

    monthly_expenses = []

    for expense in expenses:
        if expense["date"].startswith(month):
            monthly_expenses.append(expense)

    total = 0.0
    by_category = {}
    largest = None

    for expense in monthly_expenses:
        amount = expense["amount"]
        total += amount

        category = expense["category"]

        if category not in by_category:
            by_category[category] = 0.0

        by_category[category] += amount

        if largest is None or amount > largest["amount"]:
            largest = expense

    return {
        "total": total,
        "by_category": by_category,
        "largest": largest,
        "count": len(monthly_expenses)
    }



def main(argv=None):
    parser = argparse.ArgumentParser(description="Track daily expenses.")
    parser.add_argument("--file", default=DEFAULT_FILE, help="CSV file to use (default: expenses.csv)")
    sub = parser.add_subparsers(dest="command", required=True)
    add = sub.add_parser("add", help="add an expense")
    add.add_argument("--date", default=datetime.date.today().isoformat(), help="YYYY-MM-DD (default: today)")
    add.add_argument("--category", required=True, choices=CATEGORIES)
    add.add_argument("--amount", required=True)
    add.add_argument("--note", default="")
    sub.add_parser("list", help="list all expenses")
    summary = sub.add_parser("summary", help="summary for one month")
    summary.add_argument("--month", required=True, help="YYYY-MM")
    args = parser.parse_args(argv)
    try:
        if args.command == "add":
            expense = {"date": parse_date(args.date).isoformat(), "category": args.category,
                       "amount": parse_amount(args.amount), "note": args.note}
            save_expense(args.file, expense)
            print(f"Saved: {expense['date']}  {expense['category']}  Rs {expense['amount']:.2f}")
        elif args.command == "list":
            for e in load_expenses(args.file):
                print(f"{e['date']}  {e['category']:<8} Rs {e['amount']:>9.2f}  {e['note']}")
        else:
            result = month_summary(load_expenses(args.file), args.month)
            
            print(f"\nExpense Summary for {args.month}")
            print("-" * 35)

            print(f"Total spending: Rs {result['total']:.2f}")
            print(f"Number of expenses: {result['count']}")

            print("\nCategory-wise spending:")

            for category, amount in sorted(
                result["by_category"].items(),
                key=lambda item: item[1],
                reverse=True
            ):
                print(f"{category:<12} Rs {amount:.2f}")

            if result["largest"] is not None:
                largest = result["largest"]
                print("\nLargest expense:")
                print(
                    f"{largest['category']} - "
                    f"Rs {largest['amount']:.2f} "
                    f"({largest['date']})"
                )
            else:
                print("\nNo expenses found for this month.")

    except ValueError as err:
        print(f"Error: {err}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
