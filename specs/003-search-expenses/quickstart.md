# Manual Quickstart: History Search

This guide is for the implementation phase. It does not claim that the
unimplemented feature currently passes. Use only a disposable copy; do not
modify the project's real `data/expenses.json`.

## Prepare a disposable copy

From the project root in PowerShell, create a new uniquely named directory and
copy only the application files. The copy starts without expense data:

```powershell
$copy = Join-Path $env:TEMP ("expense-search-manual-" + [guid]::NewGuid().ToString())
New-Item -ItemType Directory -Path $copy | Out-Null
Copy-Item -LiteralPath .\main.py -Destination $copy
Copy-Item -LiteralPath .\src -Destination $copy -Recurse
Set-Location $copy
python main.py
```

Requires Python 3.10+ and a working Tkinter desktop. Keep the PowerShell window
and `$copy` value available; all subsequent commands apply only to this copy.
Do not create a test suite or a `tests` folder.

## Prepare the 100-record fixture

Using the copy's Add Expense form, create the following in the stated order,
each with amount `1.00`, category `Food`, and a valid date:

1. `Coffee 01` through `Coffee 10` (10 distinct records).
2. `Coffee beans 01` through `Coffee beans 10` (10).
3. `Lunch 01` through `Lunch 10` (10).
4. `Tea+cake 01` through `Tea+cake 10` (10).
5. `Item 01` through `Item 60` (60).

Confirm the dashboard count is 100 and total is `100.00`, and note the IDs
and original order. Close the copy and record its data-file hash:

```powershell
$before = (Get-FileHash -LiteralPath (Join-Path $copy 'data\expenses.json') -Algorithm SHA256).Hash
python main.py
```

## Verify 20 live changes

In Expense History, replace the search field with each value below. Without
pressing a submit button, check that the updated rows match the described names
in fixture order, with unchanged IDs and fields. Measure time from completing
each edit until the correct rows or empty message appear, using a stopwatch or
timestamped screen recording on the target desktop. Record each result; every
change must complete within one second.

| # | Search text | Expected rows |
|---|---|---|
| 1 | `coffee` | 20: both Coffee groups |
| 2 | `COFFEE` | 20: both Coffee groups |
| 3 | `beans` | 10: Coffee beans group |
| 4 | `  beans  ` | 10: Coffee beans group |
| 5 | `coffee beans` | 10: Coffee beans group |
| 6 | `lunch` | 10: Lunch group |
| 7 | `unch` | 10: Lunch group |
| 8 | `tea+` | 10: Tea+cake group |
| 9 | `+` | 10: Tea+cake group |
| 10 | `tea.*` | 0: no-matches message |
| 11 | `lunch+` | 0: no-matches message |
| 12 | `item` | 60: Item group |
| 13 | `ITEM` | 60: Item group |
| 14 | `coffee 01` | 1: Coffee 01 |
| 15 | `beans 01` | 1: Coffee beans 01 |
| 16 | `item 60` | 1: Item 60 |
| 17 | `notfound` | 0: no-matches message |
| 18 | three spaces | 100: all records |
| 19 | empty field | 100: all records |
| 20 | `tea+cake 05` | 1: Tea+cake 05 |

Also verify that paste and backspace update results, the field has a visible
label and focus indicator, and Tab navigation works. Navigate away and back
with a nonempty search: the term and matching results remain. The dashboard
still shows count 100 and total `100.00`.

Close the app without adding or deleting expenses, then compare the exact
file bytes using the saved hash:

```powershell
$after = (Get-FileHash -LiteralPath (Join-Path $copy 'data\expenses.json') -Algorithm SHA256).Hash
if ($before -ne $after) { Write-Error 'Search changed the saved data file.' } else { Write-Output 'Search preserved the saved data file.' }
python main.py
```

After restart, verify the search is empty, all 100 records and IDs remain in
order, and the total and count are unchanged.

## Verify existing actions

Continue only in the disposable copy:

1. Search for `coffee`, select a row, narrow the term so it is hidden, then
   request deletion. Confirm the existing no-selection message and no deletion.
2. Search `coffee`, select one visible record, cancel deletion, and verify
   the record and total remain unchanged. Confirm deletion and verify only that
   ID is removed, matching rows update, count becomes 99 and total `99.00`;
   restart to verify persistence.
3. With a search active, add one matching and one nonmatching valid expense.
   Return to history: the term remains, only matching records appear, and cards
   include both new records.
4. In the copy, exercise invalid input and a deliberately unwritable data
   location; verify existing actionable errors, no false success, and no lost
   records. Do not change permissions or files outside the disposable copy.
5. With a fresh empty copy, search any term and confirm the no-expenses
   message; with records and a nonmatching term, confirm the distinct
   no-matches message. Check duplicate names remain distinct by ID.

For the usability criterion, ask five first-time users to find a named expense
and restore full history without assistance; record whether at least four
finish within one minute. If participants are unavailable, explicitly report
the criterion as not verified. Report any failed or unperformed check; never
imply a manual review occurred when it did not.
