import tkinter as tk
from tkinter import ttk, messagebox
from expense_manager import add_expense, get_expenses, remove_expense, export_expenses, show_category_chart

class ExpenseTrackerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Personal Expense Tracker")
        self.root.geometry("700x500")
        self.root.config(bg="#f7f7f7")

        # --- Input Fields ---
        self.date_var = tk.StringVar()  # empty on start
        self.category_var = tk.StringVar()
        self.description_var = tk.StringVar()
        self.amount_var = tk.StringVar()

        # Labels & Entries
        tk.Label(root, text="Date (YYYY-MM-DD):", bg="#f7f7f7").grid(row=0, column=0, padx=10, pady=5)
        date_entry = tk.Entry(root, textvariable=self.date_var)
        date_entry.grid(row=0, column=1, padx=10, pady=5)
        date_entry.bind("<KeyRelease>", self.format_date_input)  # auto dash formatting

        tk.Label(root, text="Category:", bg="#f7f7f7").grid(row=1, column=0, padx=10, pady=5)
        tk.Entry(root, textvariable=self.category_var).grid(row=1, column=1, padx=10, pady=5)

        tk.Label(root, text="Description:", bg="#f7f7f7").grid(row=2, column=0, padx=10, pady=5)
        tk.Entry(root, textvariable=self.description_var).grid(row=2, column=1, padx=10, pady=5)

        tk.Label(root, text="Amount:", bg="#f7f7f7").grid(row=3, column=0, padx=10, pady=5)
        tk.Entry(root, textvariable=self.amount_var).grid(row=3, column=1, padx=10, pady=5)

        # Add Expense Button
        tk.Button(root, text="Add Expense", command=self.add_expense, bg="#4CAF50", fg="white").grid(row=4, column=1, pady=10)

        # --- Expense Table ---
        self.tree = ttk.Treeview(root, columns=("ID", "Date", "Category", "Description", "Amount"), show='headings')
        for col in ("ID", "Date", "Category", "Description", "Amount"):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100)
        self.tree.grid(row=5, column=0, columnspan=4, padx=10, pady=10)
        self.load_expenses()

        # --- Buttons ---
        tk.Button(root, text="Delete Selected", command=self.delete_selected, bg="#f44336", fg="white").grid(row=6, column=0, pady=10)
        tk.Button(root, text="Show Chart", command=show_category_chart, bg="#2196F3", fg="white").grid(row=6, column=1, pady=10)
        tk.Button(root, text="Export CSV", command=self.export_csv, bg="#9C27B0", fg="white").grid(row=6, column=2, pady=10)
        tk.Button(root, text="Refresh", command=self.load_expenses, bg="#FF9800", fg="white").grid(row=6, column=3, pady=10)

    # --- Add Expense ---
    def add_expense(self):
        try:
            add_expense(
                self.date_var.get(),
                self.category_var.get(),
                self.description_var.get(),
                float(self.amount_var.get())
            )
            messagebox.showinfo("Success", "Expense Added Successfully!")
            self.clear_fields()
            self.load_expenses()
        except ValueError:
            messagebox.showerror("Error", "Invalid amount entered!")

    # --- Load All Expenses ---
    def load_expenses(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        for expense in get_expenses():
            self.tree.insert("", tk.END, values=expense)

    # --- Delete Selected ---
    def delete_selected(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showerror("Error", "No item selected!")
            return
        item = self.tree.item(selected[0])
        expense_id = item['values'][0]
        remove_expense(expense_id)
        messagebox.showinfo("Deleted", "Expense removed!")
        self.load_expenses()

    # --- Export CSV ---
    def export_csv(self):
        filename = export_expenses()
        messagebox.showinfo("Exported", f"Data exported to {filename}")

    # --- Clear Input Fields ---
    def clear_fields(self):
        self.date_var.set("")
        self.category_var.set("")
        self.description_var.set("")
        self.amount_var.set("")

    # --- Auto-format Date as YYYY-MM-DD ---
    def format_date_input(self, event):
        # Keep only digits
        value = ''.join(filter(str.isdigit, self.date_var.get()))
        value = value[:8]


        formatted = ""
        if len(value) >= 4:
            formatted += value[:4] + "-"
            if len(value) >= 6:
                formatted += value[4:6] + "-"
                formatted += value[6:]
            else:
                formatted += value[4:]
        else:
            formatted = value

        self.date_var.set(formatted)
