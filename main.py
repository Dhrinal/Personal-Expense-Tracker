from database import connect_db
from ui import ExpenseTrackerApp
import tkinter as tk


connect_db()
root = tk.Tk()
root.iconphoto(False, tk.PhotoImage(file="assets/icon.png"))
app = ExpenseTrackerApp(root)

try:
    root.mainloop()
except KeyboardInterrupt:
    print("App closed manually.")
