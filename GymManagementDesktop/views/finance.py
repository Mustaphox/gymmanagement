import customtkinter as ctk
from utils.theme import *
import sqlite3

class FinanceFrame(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, fg_color=COLOR_BLACK, **kwargs)

        self.title = ctk.CTkLabel(self, text="التقارير المالية", font=(FONT_FAMILY, 30, "bold"), text_color=COLOR_WHITE)
        self.title.pack(pady=20)
        
        # Summary
        self.summary_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.summary_frame.pack(fill="x", padx=30)
        
        self.lbl_income = ctk.CTkLabel(self.summary_frame, text="الدخل: ...", font=(FONT_FAMILY, 20), text_color="green")
        self.lbl_income.pack(side="right", padx=20)
        
        self.lbl_expense = ctk.CTkLabel(self.summary_frame, text="المصروفات: ...", font=(FONT_FAMILY, 20), text_color="red")
        self.lbl_expense.pack(side="right", padx=20)

        # Add Expense Form
        self.form = ctk.CTkFrame(self, fg_color=COLOR_DARK)
        self.form.pack(fill="x", padx=30, pady=20)
        
        ctk.CTkLabel(self.form, text="تسجيل مصروف جديد").pack(pady=5)
        self.entry_desc = ctk.CTkEntry(self.form, placeholder_text="الوصف (إيجار، رواتب...)")
        self.entry_desc.pack(pady=5)
        self.entry_amount = ctk.CTkEntry(self.form, placeholder_text="المبلغ")
        self.entry_amount.pack(pady=5)
        ctk.CTkButton(self.form, text="حفظ", fg_color=COLOR_RED, command=self.add_expense).pack(pady=10)

        self.load_data()

    def add_expense(self):
        title = self.entry_desc.get()
        amt = self.entry_amount.get()
        if not title or not amt: return
        
        db = sqlite3.connect("database/gym.db")
        db.execute("INSERT INTO expenses (title, amount) VALUES (?, ?)", (title, float(amt)))
        db.commit()
        db.close()
        self.load_data()

    def load_data(self):
        db = sqlite3.connect("database/gym.db")
        
        income_sales = db.execute("SELECT SUM(total_amount) FROM sales").fetchone()[0] or 0
        income_subs = db.execute("SELECT SUM(price) FROM subscriptions").fetchone()[0] or 0
        total_income = income_sales + income_subs
        
        total_expense = db.execute("SELECT SUM(amount) FROM expenses").fetchone()[0] or 0
        
        self.lbl_income.configure(text=f"الدخل: {total_income} SAR")
        self.lbl_expense.configure(text=f"المصروفات: {total_expense} SAR")
        
        db.close()
