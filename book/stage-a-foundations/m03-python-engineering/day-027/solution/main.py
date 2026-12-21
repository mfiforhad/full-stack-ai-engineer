# This file is the package entry point. The reusable functions live in
# ledger.py and reporting.py so callers can import only what they need.
from ledger import add_transaction, total_for_account
from reporting import format_report


def main():
    rows = [
        ("Food", 450, "A1"),
        ("Rent", 95000, "A2"),
    ]
    rows = add_transaction(rows, ("Food", 300, "A1"))
    print(format_report(rows))
    print(f"A1 total: {total_for_account(rows, 'A1')}")


if __name__ == "__main__":
    main()
