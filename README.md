# Command-Line Expense Tracker

## What it does

The Command-Line Expense Tracker is a Python-based application that helps users record and manage their daily expenses. It allows users to add expenses, view saved records and generate monthly spending summaries, including category-wise totals and the largest expense.

## Features

- Add daily expenses with date, category, amount and note.
- Validate dates and expense amounts.
- Reject empty, invalid, zero and negative amounts.
- Save expenses in CSV format.
- View all recorded expenses.
- Generate monthly expense summaries.
- Display category-wise spending and the largest expense.

## Install

**Requirements:** Python 3.10 or newer.

Install the required package:

```bash
python -m pip install -r requirements.txt
```

Install pytest for testing:

```bash
python -m pip install pytest
```

## Run

### 1. Add an expense

```bash
python tracker.py add --date 2026-12-08 --category Food --amount 120 --note "Lunch"
```

### 2. View all expenses

```bash
python tracker.py list
```

### 3. Generate a monthly summary

```bash
python tracker.py summary --month 2026-12
```

### 4. Read the supplied sample dataset

```bash
python tracker.py --file sample_data/expenses_sample.csv summary --month 2026-11
```

## Sample Output

```text
Saved: 2026-12-08  Food  Rs 120.00
Saved: 2026-12-08  Travel  Rs 50.00

Expense Summary for 2026-12
-----------------------------------
Total spending: Rs 170.00
Number of expenses: 2

Category-wise spending:
Food         Rs 120.00
Travel       Rs 50.00

Largest expense:
Food - Rs 120.00 (2026-12-08)
```

## Tests

The project includes automated tests using pytest.

Run the tests using:

```bash
python -m pytest -q
```

**Test Result:**

11 tests passed successfully.

## Technologies Used

- Python
- CSV module
- Argparse
- Datetime
- Pytest

## Notes

- CSV is used for storing expense records.
- Existing expense records are preserved when new expenses are added.
- The program handles invalid inputs with clear error messages.
- Monthly summaries include only expenses belonging to the selected month.

## Future Improvements

- Add expense editing and deletion.
- Generate graphical spending reports.
- Export monthly summaries.
- Add budget tracking and spending alerts.
