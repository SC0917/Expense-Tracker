"""Tkinter dashboard for recording and reviewing expenses."""

import tkinter as tk
from datetime import date
from tkinter import messagebox, ttk

from .expense_manager import ExpenseManager, ExpenseNotFoundError, ValidationError
from .storage import StorageError


CATEGORIES = ("Food", "Transport", "Housing", "Utilities", "Entertainment", "Other")
NAVY = "#0f172a"
BLUE = "#1d4ed8"
BLUE_HOVER = "#1e40af"
SURFACE = "#ffffff"
BACKGROUND = "#f1f5f9"
MUTED = "#475569"
LINE = "#94a3b8"


class ExpenseApp:
    def __init__(self, root: tk.Tk, manager: ExpenseManager):
        self.root = root
        self.manager = manager
        root.title("Personal Expense Tracker")
        root.geometry("1100x700")
        root.minsize(800, 560)
        self._configure_styles()

        self.name_var = tk.StringVar()
        self.amount_var = tk.StringVar()
        self.category_var = tk.StringVar()
        self.date_var = tk.StringVar(value=date.today().isoformat())
        self.total_var = tk.StringVar()
        self.count_var = tk.StringVar()
        self.empty_var = tk.StringVar()
        self.search_var = tk.StringVar()

        shell = ttk.Frame(root, style="Page.TFrame")
        shell.pack(fill="both", expand=True)
        sidebar = ttk.Frame(shell, style="Sidebar.TFrame", padding=(20, 28))
        sidebar.pack(side="left", fill="y")
        ttk.Label(sidebar, text="EXPENSE TRACKER", style="SidebarBrand.TLabel").pack(
            anchor="w", pady=(0, 7)
        )
        ttk.Label(sidebar, text="Your spending, at a glance.", style="SidebarText.TLabel").pack(
            anchor="w", pady=(0, 32)
        )

        self.nav_buttons = {}
        for key, label in (
            ("dashboard", "Dashboard"),
            ("add", "Add Expense"),
            ("history", "Expense History"),
        ):
            button = ttk.Button(
                sidebar, text=label, style="Nav.TButton",
                command=lambda selected=key: self.show_view(selected),
            )
            button.pack(fill="x", pady=3)
            self.nav_buttons[key] = button
        ttk.Label(sidebar, text="LOCAL STORAGE", style="SidebarBrand.TLabel").pack(
            side="bottom", anchor="w", pady=(20, 0)
        )

        content = ttk.Frame(shell, style="Page.TFrame", padding=(30, 26))
        content.pack(side="left", fill="both", expand=True)
        self.views = {
            key: ttk.Frame(content, style="Page.TFrame")
            for key in ("dashboard", "add", "history")
        }
        self._build_dashboard(self.views["dashboard"])
        self._build_form(self.views["add"])
        self._build_history(self.views["history"])
        self.search_var.trace_add("write", lambda *_: self._refresh_history())
        self.refresh()
        self.show_view("dashboard")

    def _configure_styles(self) -> None:
        style = ttk.Style(self.root)
        style.theme_use("clam")
        self.root.configure(background=BACKGROUND)
        style.configure("Page.TFrame", background=BACKGROUND)
        style.configure("Sidebar.TFrame", background=NAVY)
        style.configure("Card.TFrame", background=SURFACE)
        style.configure("Page.TLabel", background=BACKGROUND, foreground=NAVY, font=("Segoe UI", 10))
        style.configure("Title.TLabel", background=BACKGROUND, foreground=NAVY, font=("Segoe UI", 22, "bold"))
        style.configure("Subtitle.TLabel", background=BACKGROUND, foreground=MUTED, font=("Segoe UI", 10))
        style.configure("SidebarBrand.TLabel", background=NAVY, foreground=SURFACE, font=("Segoe UI", 10, "bold"))
        style.configure("SidebarText.TLabel", background=NAVY, foreground=SURFACE, font=("Segoe UI", 9))
        style.configure("CardLabel.TLabel", background=SURFACE, foreground=MUTED, font=("Segoe UI", 10, "bold"))
        style.configure("CardValue.TLabel", background=SURFACE, foreground=NAVY, font=("Segoe UI", 26, "bold"))
        style.configure("CardText.TLabel", background=SURFACE, foreground=NAVY, font=("Segoe UI", 10))
        style.configure("FieldLabel.TLabel", background=SURFACE, foreground=NAVY, font=("Segoe UI", 10, "bold"))
        style.configure("Nav.TButton", background=NAVY, foreground=SURFACE, borderwidth=2,
                        bordercolor=NAVY, padding=(12, 10), anchor="w", font=("Segoe UI", 10, "bold"))
        style.map("Nav.TButton", background=[("selected", BLUE), ("active", BLUE_HOVER)],
                  foreground=[("disabled", SURFACE)],
                  bordercolor=[("focus", SURFACE), ("selected", BLUE), ("active", BLUE_HOVER)])
        style.configure("Action.TButton", background=BLUE, foreground=SURFACE, bordercolor=BLUE,
                        borderwidth=2, padding=(16, 9), font=("Segoe UI", 10, "bold"))
        style.map("Action.TButton", background=[("active", BLUE_HOVER)],
                  foreground=[("disabled", SURFACE)], bordercolor=[("focus", NAVY)])
        style.configure("Field.TEntry", fieldbackground=SURFACE, foreground=NAVY, bordercolor=LINE,
                        insertcolor=NAVY, padding=8)
        style.map("Field.TEntry", bordercolor=[("focus", BLUE)])
        style.configure("Field.TCombobox", fieldbackground=SURFACE, foreground=NAVY,
                        background=SURFACE, bordercolor=LINE, padding=8)
        style.map("Field.TCombobox", bordercolor=[("focus", BLUE)], foreground=[("readonly", NAVY)])
        style.configure("Expenses.Treeview", background=SURFACE, fieldbackground=SURFACE,
                        foreground=NAVY, bordercolor=LINE, borderwidth=2,
                        rowheight=32, font=("Segoe UI", 10))
        style.map("Expenses.Treeview", background=[("selected", BLUE)], foreground=[("selected", SURFACE)],
                  bordercolor=[("focus", BLUE)])
        style.configure("Expenses.Treeview.Heading", background="#e2e8f0", foreground=NAVY,
                        padding=(8, 8), font=("Segoe UI", 10, "bold"))
        self.root.option_add("*TCombobox*Listbox.background", SURFACE)
        self.root.option_add("*TCombobox*Listbox.foreground", NAVY)
        self.root.option_add("*TCombobox*Listbox.selectBackground", BLUE)
        self.root.option_add("*TCombobox*Listbox.selectForeground", SURFACE)

    def _heading(self, parent: ttk.Frame, title: str, subtitle: str) -> None:
        ttk.Label(parent, text=title, style="Title.TLabel").pack(anchor="w")
        ttk.Label(parent, text=subtitle, style="Subtitle.TLabel").pack(anchor="w", pady=(5, 24))

    def _build_dashboard(self, parent: ttk.Frame) -> None:
        self._heading(parent, "Dashboard", "A clear overview of your recorded spending.")
        cards = ttk.Frame(parent, style="Page.TFrame")
        cards.pack(fill="x")
        cards.columnconfigure(0, weight=1, uniform="cards")
        cards.columnconfigure(1, weight=1, uniform="cards")
        for column, (title, variable, description) in enumerate((
            ("TOTAL SPENDING", self.total_var, "Total of all recorded expenses"),
            ("EXPENSES", self.count_var, "Number of recorded expenses"),
        )):
            card = ttk.Frame(cards, style="Card.TFrame", padding=24)
            card.grid(row=0, column=column, sticky="nsew", padx=(0, 8) if column == 0 else (8, 0))
            ttk.Label(card, text=title, style="CardLabel.TLabel").pack(anchor="w")
            ttk.Label(card, textvariable=variable, style="CardValue.TLabel").pack(anchor="w", pady=(12, 8))
            ttk.Label(card, text=description, style="CardText.TLabel").pack(anchor="w")
        ttk.Label(
            parent, text="Use the sidebar to add an expense or review your history.",
            style="Subtitle.TLabel",
        ).pack(anchor="w", pady=(24, 0))

    def _build_form(self, parent: ttk.Frame) -> None:
        self._heading(parent, "Add Expense", "Record a new expense with its category and date.")
        form = ttk.Frame(parent, style="Card.TFrame", padding=24)
        form.pack(fill="x")
        form.columnconfigure(1, weight=1)
        self.category_input = ttk.Combobox(
            form, textvariable=self.category_var, values=CATEGORIES, style="Field.TCombobox"
        )
        fields = (
            ("Expense name", ttk.Entry(form, textvariable=self.name_var, style="Field.TEntry")),
            ("Amount", ttk.Entry(form, textvariable=self.amount_var, style="Field.TEntry")),
            ("Category", self.category_input),
            ("Date (YYYY-MM-DD)", ttk.Entry(form, textvariable=self.date_var, style="Field.TEntry")),
        )
        for row, (label, widget) in enumerate(fields):
            ttk.Label(form, text=label, style="FieldLabel.TLabel").grid(
                row=row, column=0, sticky="w", padx=(0, 20), pady=8
            )
            widget.grid(row=row, column=1, sticky="ew", pady=8)
        ttk.Label(form, text="Choose a category or type your own.", style="CardText.TLabel").grid(
            row=4, column=1, sticky="w"
        )
        ttk.Button(form, text="Add expense", command=self.add_expense, style="Action.TButton").grid(
            row=5, column=1, sticky="e", pady=(18, 0)
        )

    def _build_history(self, parent: ttk.Frame) -> None:
        self._heading(parent, "Expense History", "Review your records and remove an expense if needed.")
        search = ttk.Frame(parent, style="Page.TFrame")
        search.pack(fill="x", pady=(0, 12))
        ttk.Label(search, text="Search by name", style="Page.TLabel").pack(side="left", padx=(0, 12))
        ttk.Entry(search, textvariable=self.search_var, style="Field.TEntry").pack(side="left", fill="x", expand=True)
        table_frame = ttk.Frame(parent, style="Card.TFrame", padding=12)
        table_frame.pack(fill="both", expand=True)
        columns = ("id", "name", "amount", "category", "date")
        self.tree = ttk.Treeview(
            table_frame, columns=columns, show="headings", selectmode="browse", style="Expenses.Treeview"
        )
        for column, width in (("id", 260), ("name", 160), ("amount", 90), ("category", 120), ("date", 105)):
            self.tree.heading(column, text=column.title())
            self.tree.column(column, width=width, minwidth=70, stretch=True)
        vertical = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        horizontal = ttk.Scrollbar(table_frame, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=vertical.set, xscrollcommand=horizontal.set)
        table_frame.columnconfigure(0, weight=1)
        table_frame.rowconfigure(0, weight=1)
        self.tree.grid(row=0, column=0, sticky="nsew")
        vertical.grid(row=0, column=1, sticky="ns")
        horizontal.grid(row=1, column=0, sticky="ew")
        ttk.Label(parent, textvariable=self.empty_var, style="Page.TLabel").pack(anchor="w", pady=(8, 0))
        ttk.Button(
            parent, text="Delete selected expense", command=self.delete_expense, style="Action.TButton"
        ).pack(anchor="e", pady=(10, 0))

    def show_view(self, selected: str) -> None:
        for key, view in self.views.items():
            view.pack_forget()
            self.nav_buttons[key].state(["selected"] if key == selected else ["!selected"])
        self.views[selected].pack(fill="both", expand=True)

    def refresh(self) -> None:
        self._refresh_history()
        self.total_var.set(self.manager.total())
        self.count_var.set(str(self.manager.count()))

    def _refresh_history(self) -> None:
        selected = self.tree.selection()
        self.tree.delete(*self.tree.get_children())
        expenses = self.manager.list_expenses()
        term = self.search_var.get().strip().casefold()
        for expense in expenses:
            if term in expense.name.casefold():
                self.tree.insert("", "end", iid=expense.id, values=(
                    expense.id, expense.name, expense.amount, expense.category, expense.date,
                ))
        if selected and self.tree.exists(selected[0]):
            self.tree.selection_set(selected[0])
        if not expenses:
            self.empty_var.set("No expenses recorded.")
        elif not self.tree.get_children():
            self.empty_var.set("No expenses match your search.")
        else:
            self.empty_var.set("")

    def add_expense(self) -> None:
        try:
            self.manager.add(
                self.name_var.get(), self.amount_var.get(),
                self.category_var.get(), self.date_var.get(),
            )
        except ValidationError as error:
            messagebox.showerror("Invalid expense", str(error), parent=self.root)
            return
        except StorageError as error:
            messagebox.showerror(
                "Could not save expense",
                f"{error}\nCheck the data file location and permissions, then try again.",
                parent=self.root,
            )
            return
        self.refresh()
        self.name_var.set("")
        self.amount_var.set("")

    def delete_expense(self) -> None:
        selected = self.tree.selection()
        if not selected:
            messagebox.showerror("No expense selected", "Select an expense to delete.", parent=self.root)
            return
        if not messagebox.askyesno(
            "Confirm deletion", "Delete the selected expense? This cannot be undone.", parent=self.root
        ):
            return
        try:
            self.manager.delete(selected[0])
        except ExpenseNotFoundError as error:
            messagebox.showerror("Expense not found", f"{error} Refresh the list and try again.", parent=self.root)
            self.refresh()
            return
        except StorageError as error:
            messagebox.showerror(
                "Could not delete expense",
                f"{error}\nCheck the data file location and permissions, then try again.",
                parent=self.root,
            )
            return
        self.refresh()
