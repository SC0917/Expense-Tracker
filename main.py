"""Start the Personal Expense Tracker desktop application."""

import sys
import tkinter as tk
from pathlib import Path
from tkinter import messagebox

from src.dashboard import ExpenseApp
from src.expense_manager import ExpenseManager
from src.storage import JsonStorage, StorageError


def main() -> int:
    root = tk.Tk()
    root.withdraw()
    path = Path(__file__).resolve().parent / "data" / "expenses.json"
    try:
        manager = ExpenseManager(JsonStorage(path))
    except StorageError as error:
        messagebox.showerror(
            "Could not load expenses",
            f"{error}\nYour data has not been overwritten. Check or restore the data file and restart.",
            parent=root,
        )
        root.destroy()
        return 1
    ExpenseApp(root, manager)
    root.deiconify()
    root.mainloop()
    return 0


if __name__ == "__main__":
    sys.exit(main())
