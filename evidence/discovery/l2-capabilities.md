# L2 capabilities

## BC-001-01: Maintain expense records
- Code: `src/expense_manager.py:21-48`, `73-115`, `127-142`;
  `src/dashboard.py:144-168`, `211-253`.
- Entities: OWNS Expense (create and delete lifecycle).
- Operations: Tkinter Add expense and confirmed Delete selected expense;
  validation and local persistence through `JsonStorage`.
- External dependencies: none observed; local JSON filesystem is infrastructure.
- security_context: financial; no application authentication; internal/local;
  HIGH criticality. See `evidence/security/security-context.json#BC-001-01`.
- qa_context: manual plan; coverage by level not collected, file proxy LOW;
  testability impeded (3 signals). See `evidence/qa/qa-context.json#BC-001-01`.

## BC-001-02: Review expense history
- Code: `src/expense_manager.py:118-119`; `src/dashboard.py:170-189`, `200-209`.
- Entities: READS Expense.
- Operations: Expense History sidebar view and table refresh.
- External dependencies: none observed.
- security_context: financial; no application authentication; internal/local;
  HIGH criticality. See `evidence/security/security-context.json#BC-001-02`.
- qa_context: manual plan; coverage by level not collected, file proxy LOW;
  no attached testability signal. See `evidence/qa/qa-context.json#BC-001-02`.

## BC-001-03: Review spending summary
- Code: `src/expense_manager.py:51-71`, `121-125`;
  `src/dashboard.py:124-142`, `200-209`.
- Entities: READS Expense; total and count are derived, not stored entities.
- Operations: Dashboard total-spending and expense-count cards.
- External dependencies: none observed.
- security_context: financial; no application authentication; internal/local;
  HIGH criticality. See `evidence/security/security-context.json#BC-001-03`.
- qa_context: manual plan; coverage by level not collected, file proxy LOW;
  no attached testability signal. See `evidence/qa/qa-context.json#BC-001-03`.
