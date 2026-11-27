# Quickstart and Validation

Use these commands and scenarios to validate the application.

## Prerequisites and setup

- Python 3.10 or later with Tkinter available on a Windows desktop.
- Run commands from the project root. No third-party installation is planned.
- Use a disposable working copy or back up `data/expenses.json` before manual
  testing. Expense data is readable JSON, with no application-level protection.

## Run automated tests

```powershell
python -m unittest discover -s tests -v
```

Expected: all tests pass, including headless validation, exact totals, persistence
across reload, invalid JSON, and simulated read/write failure cases. Tests must use
temporary files and leave real expense data untouched.

## Run and validate the desktop application

```powershell
python main.py
```

1. With no existing data file, confirm the empty state and `0.00` total.
2. Add ten valid expenses, including one predefined and one custom category;
   verify all fields and distinct IDs. Close and reopen; verify all ten remain.
3. Check that expenses of `12.50` and `7.25` contribute exactly `19.75` to
   the total. Try blank fields, invalid dates, zero, negative, non-numeric, and
   more-than-two-decimal amounts; verify messages and no added records.
4. Select an expense and cancel deletion; verify nothing changes. Then confirm
   deletion and verify only that expense disappears, the total changes, and the
   result persists after restart.
5. In a disposable copy, replace the data file with malformed JSON. Restart and
   verify an actionable error, no empty-data success, and no overwrite of that file.
   Restore the backup afterward.
6. With five first-time users, measure the add, locate, and delete flow: at least
   four must complete it without assistance within three minutes.

See [desktop and storage contract](contracts/desktop-and-storage.md) and
[data model](data-model.md) for expected behavior and stored values.
