# Raw capability candidates

These are provisional, overlapping observations, not a final capability model.
Five candidates reflect the small application; padding to 15 would fabricate
capabilities. Confidence counts distinct S1-S4 source categories, not the
number of references.

### C-01: Record an expense — confidence: MEDIUM

- S1: S1-expense-manager — `src/expense_manager.py:127-135`
- S4: S4-add — `src/dashboard.py:144-168`, `src/dashboard.py:211-229`
- Ambiguity: overlaps C-02 and C-03 as part of expense management.

### C-02: Review expense history — confidence: MEDIUM

- S1: S1-expense-manager — `src/expense_manager.py:118-119`
- S4: S4-history — `src/dashboard.py:170-189`, `src/dashboard.py:200-209`
- Ambiguity: overlaps C-01 and C-03 as part of expense management.

### C-03: Delete an expense — confidence: MEDIUM

- S1: S1-expense-manager — `src/expense_manager.py:137-142`
- S4: S4-delete — `src/dashboard.py:190-192`, `src/dashboard.py:231-253`
- Ambiguity: deletion is initiated from C-02; merge or retain separately.

### C-04: Review spending summary — confidence: MEDIUM

- S1: S1-expense-manager — `src/expense_manager.py:121-125`
- S4: S4-summary — `src/dashboard.py:124-142`, `src/dashboard.py:200-209`
- Ambiguity: derived from the same collection shown in C-02.

### C-05: Load and persist local expenses — confidence: MEDIUM

- S1: S1-storage — `src/storage.py:13-46`
- S3: S3-startup — `main.py:13-26`
- Ambiguity: technical support for C-01 and C-03, not necessarily a standalone
  business capability; startup directly corroborates loading, not every save path.
