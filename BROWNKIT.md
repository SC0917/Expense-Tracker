# BrownKit & Spec Kit Commands and Copilot Prompts

A reference Markdown file covering BrownKit CLI commands, BrownKit hooks, Spec Kit commands, and ready-to-paste Copilot Chat prompts for a beginner-friendly **Personal Expense Tracker** in **Python** using **Tkinter / ttk** and **JSON** file storage (no SQL/database, no automated test suite).

### Install BrownKit
```bash
specify extension add brownkit --from [https://github.com/MaksimShevtsov/BrownKit/archive/refs/tags/v1.2.0.zip](https://github.com/MaksimShevtsov/BrownKit/archive/refs/tags/v1.2.0.zip)
```

### Update BrownKit
```bash
specify extension remove brownkit && specify extension add brownkit --from [https://github.com/MaksimShevtsov/BrownKit/archive/refs/tags/v](https://github.com/MaksimShevtsov/BrownKit/archive/refs/tags/v)<NEW_VERSION>.zip
```

### Configuration File
Copy `config-template.yml` to `brownkit-config.yml` in the project root if you want to customize scope. Keep coverage targets at zero if you do not use automated tests.

---

## BrownKit Pipeline & Copilot Prompts (Paste One at a Time)

### 1. Initialize Scope (`init`)
```text
/speckit.brownkit.init Scope this existing Python Tkinter/ttk and JSON Personal Expense Tracker. Keep JSON storage, no database, and no automated tests.
```
*If asked to confirm scope:* Confirm zero coverage targets across all three levels, no automated test requirement, and leave optional paths or commands blank if unavailable.

### 2. Scan Codebase (`scan`)
```text
/speckit.brownkit.scan
```

### 3. Discover Capabilities & Domain Model (`discover`)
```text
/speckit.brownkit.discover Lock capabilities and domain model from the existing codebase without modifying app code.
```

### 4. Optional BrownKit Commands (Use Only When Needed)

- **Stakeholder / Technical Reports (`report`):**
```text
/speckit.brownkit.report Generate concise capability and architecture reports for this existing Tkinter/ttk and JSON app.
```

- **Security & QA Risk Assessment (`assess`):**
```text
/speckit.brownkit.assess Assess risks for this local Tkinter/ttk and JSON app without requiring automated tests or non-zero coverage targets.
```

- **Generate Capability Contexts & Spec Seeds (`generate`):**
```text
/speckit.brownkit.generate Generate capability-scoped contexts and spec seeds under evidence/ for the target feature.
```

- **Scaffold Skills, Agents, Prompts, Hooks, or Instructions (`scaffold`):**
```text
/speckit.brownkit.scaffold Scaffold only needed prompts, instructions, or hooks for this workspace without adding automated test suites.
```

- **Validate Acceptance & Package Handoff (`finish`):**
```text
/speckit.brownkit.finish Validate acceptance criteria for the completed feature and summarize changes without requiring automated tests.
```

---

## BrownKit Hooks (Optional Workflow Hooks)

| Command | Fires | Purpose |
| :--- | :--- | :--- |
| `/speckit.brownkit.enrich` | Before `specify` or `clarify` | Surfaces matching L1/L2 capabilities and spec seeds for the feature in scope. |
| `/speckit.brownkit.gate` | Before `implement` | Runs the deterministic `gate-verdict` script (`PASS` / `WARN` / `BLOCK` / `NOT-ASSESSED`) from `/assess` evidence. |
| `/speckit.brownkit.validate` | After `implement` | Verifies the delivered implementation against spec seed commitments and constraints. |
| `/speckit.brownkit.generate` | Before `constitution` | Prepares capability-scoped contexts and spec seeds before updating the constitution. |

*Tip:* Pass `--strict` to `gate` or `validate` only if you want unresolved findings to act as a hard stop.

---

## Spec Kit Feature Prompts (Adding a Feature to an Existing App)

### 1. Specify Feature (No Code Yet)
```text
/speckit.specify Add a live search bar by expense name above the expense history table in this existing Tkinter/ttk and JSON expense tracker. Filter displayed rows without modifying saved JSON data. Keep existing features, no database, and no automated tests. Do not write code yet.
```

### 2. Clarify Ambiguities (Optional)
```text
/speckit.clarify Review the feature specification for edge cases, UI interactions, and JSON safety rules without writing code.
```

### 3. Plan Implementation
```text
/speckit.plan Plan how to add the live search bar above the expense history table cleanly across the existing Tkinter/ttk and JSON modules without modifying saved JSON data, adding a database, or creating automated tests.
```

### 4. Generate Ordered Tasks (`tasks.md`)
```text
/speckit.tasks Break the approved plan into small ordered tasks for adding the search feature to this Tkinter/ttk and JSON expense tracker. Keep existing features, JSON persistence, no database, and no automated tests.
```

### 5. Check Consistency Across Artifacts (Optional)
```text
/speckit.analyze Check consistency between the constitution, specification, implementation plan, and tasks for this feature without writing code.
```

### 6. Implement Feature (`tasks.md` Required First)
```text
/speckit.implement Implement all approved tasks in tasks.md cleanly without altering saved JSON data, adding a database, or creating automated tests.
```

---

## Where to Check Output After Each Step

- **After `/speckit.brownkit.init` / `scan` / `discover`:** Check `evidence/context.json` and `evidence/discovery/`.
- **After `/speckit.specify` or `/speckit.clarify`:** Check `specs/<feature>/spec.md`.
- **After `/speckit.plan`:** Check `specs/<feature>/plan.md`.
- **After `/speckit.tasks`:** Check `specs/<feature>/tasks.md`.
- **After `/speckit.implement`:** Check modified Python files (such as `dashboard.py` or `main.py`) and run `python main.py` to test.