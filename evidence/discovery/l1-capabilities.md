# Locked L1 capabilities

## BC-001: Expense Management
- Cohesion: HIGH
- Coupling: LOW
- Boundary: CLEAR
- Confidence: MEDIUM (S1 and S4 corroboration inherited from C-01 through C-04)
- Source action: NEW(from coverage), CONFIRM C-06; MERGE C-01 through C-04
- Description: Manage a local collection of expense records through creation,
  deletion, history and spending summaries. The shared manager owns validation,
  record lifecycle and derived totals; JSON storage supports it.
- Evidence: `src/expense_manager.py:73-142`; `src/dashboard.py:124-253`;
  `evidence/discovery/analysis.md`.
- security_context: financial data; application authentication not required;
  internal/local desktop; HIGH criticality by BrownKit's financial-data rule.
  See `evidence/security/security-context.json#BC-001` for derivation.
- qa_context: documented manual plan, no measured coverage; proxy and
  uncollected values are in `evidence/qa/qa-context.json#BC-001`.

## De-scoped
- C-05: `src/storage.py` — persistence infrastructure supporting BC-001.
- Tkinter dashboard and `main.py` — desktop delivery channel and composition
  entry point, not separate business capabilities.

## Flagged
- None. This lock reflects current code and does not approve additional features.
