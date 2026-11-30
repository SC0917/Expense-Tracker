# Domain model: Personal Expense Tracker

This model describes the current code, not additional approved features.

## BC-001: Expense Management — 3 L2 capabilities

The application maintains a local collection of expenses and presents its
history, total spending and expense count. `ExpenseManager` owns the lifecycle;
the desktop interface and JSON storage deliver and support it.
Sources: [manager](../../src/expense_manager.py),
[dashboard](../../src/dashboard.py), [storage](../../src/storage.py),
[candidate analysis](analysis.md).

### BC-001-01: Maintain expense records

- Code: `Expense.create`, `ExpenseManager.add/delete` and
  `ExpenseApp.add_expense/delete_expense` in
  [manager](../../src/expense_manager.py) and [dashboard](../../src/dashboard.py).
- Entities: OWNS Expense; creates and deletes it.
- Operations: add an expense; confirm or cancel deletion of a selected expense.
- External services: none observed. Local JSON filesystem is infrastructure.
- security_context: financial data; no application authentication; internal
  local desktop; HIGH criticality under BrownKit's financial-data rule.
  Input and loaded-record validation are observed; persistence crosses the local
  filesystem boundary. See [security context](../security/security-context.json)
  and [security signals](../security/security-signals.json).
- qa_context: unit, integration and e2e coverage not measured; LOW-confidence
  file proxy 0% is not execution coverage. Manual checks are documented, not
  confirmed executed; smoke status not-collected, contract tests absent.
  Testability impeded (3 signals: clock, UUID, dialogs); defect and flaky counts
  not-collected; velocity medium; dev declared, environment coverage
  not-collected. See [QA context](../qa/qa-context.json).
- Dependencies: JSON infrastructure; no other business capability.

### BC-001-02: Review expense history

- Code: `ExpenseManager.list_expenses`, `ExpenseApp._build_history/refresh` in
  [manager](../../src/expense_manager.py) and [dashboard](../../src/dashboard.py).
- Entities: READS Expense.
- Operations: open the Expense History view and display existing records.
- External services: none observed.
- security_context: financial data; no application authentication; internal
  local desktop; HIGH criticality under the financial-data rule. The collection
  is loaded across the local filesystem boundary on startup.
  See [security context](../security/security-context.json).
- qa_context: unit, integration and e2e coverage not measured; LOW-confidence
  file proxy 0%. Manual checks documented, execution not-collected; smoke
  not-collected, contract tests absent. No scan testability signal attached;
  defect and flaky counts not-collected; velocity medium; dev declared,
  environment coverage not-collected. See [QA context](../qa/qa-context.json).
- Dependencies: BC-001-01 owns the records read by this operation.

### BC-001-03: Review spending summary

- Code: `ExpenseManager.total/count`, `ExpenseApp._build_dashboard/refresh` in
  [manager](../../src/expense_manager.py) and [dashboard](../../src/dashboard.py).
- Entities: READS Expense; total and count are derived values.
- Operations: view total spending and expense count on the dashboard.
- External services: none observed.
- security_context: financial data; no application authentication; internal
  local desktop; HIGH criticality under the financial-data rule. The collection
  is loaded across the local filesystem boundary on startup.
  See [security context](../security/security-context.json).
- qa_context: unit, integration and e2e coverage not measured; LOW-confidence
  file proxy 0%. Manual checks documented, execution not-collected; smoke
  not-collected, contract tests absent. No scan testability signal attached;
  defect and flaky counts not-collected; velocity medium; dev declared,
  environment coverage not-collected. See [QA context](../qa/qa-context.json).
- Dependencies: BC-001-01 owns the records used for the summary.

### L1 security_context and qa_context

- Security: financial data; no application password or encryption; internal
  local desktop; HIGH criticality by rule, not a vulnerability rating. OS file
  permissions were not assessed. See [security context](../security/security-context.json).
- QA: manual plan only, results not-collected; coverage by level unknown and
  file proxy 0% LOW. Three testability signals, unknown defect/flaky counts,
  medium Git velocity, and declared dev environment with execution coverage
  unknown. No automated test suite is required or proposed.
  See [QA context](../qa/qa-context.json) and
  [manual plan](../../specs/002-expense-dashboard/plan.md).
- Velocity evidence: six-month Git window since 2026-06-03 has three repository
  commits and median one change per file; each mapped application source file
  has one commit, giving medium tier. This is Git history, not defect history.

## Entity catalog

| Entity | Fields | Owner | Readers | Writers |
|---|---|---|---|---|
| Expense | id, name, amount, category, date | BC-001-01 (within BC-001) | BC-001-02, BC-001-03 | BC-001-01 |

Source: [Expense and ExpenseManager](../../src/expense_manager.py). JSON holds
an array of expense records; totals and counts are not separate stored entities.

## Ownership matrix

| Entity | BC-001-01 | BC-001-02 | BC-001-03 |
|---|---|---|---|
| Expense | O (create/delete) | R | R |

## Dependency graph

- BC-001-02 -> BC-001-01: reads the managed Expense collection.
- BC-001-03 -> BC-001-01: reads the collection for derived totals and count.
- BC-001-01 -> JSON filesystem infrastructure: persists record changes.

These are L2 data dependencies within one L1, not separate services.

## Bounded context candidates

- Expense Management: one cohesive local context around Expense. A team
  ownership assignment is not collected and is unnecessary to infer from code.

## Infrastructure classification

- Persistence: [JSON storage](../../src/storage.py), local file replacement.
- Delivery channel: [Tkinter/ttk desktop dashboard](../../src/dashboard.py).
- Entry point / composition: [main.py](../../main.py).
- Deployment, logging and middleware configurations: not-collected.

No ownership conflicts or unresolved capability flags were identified.
