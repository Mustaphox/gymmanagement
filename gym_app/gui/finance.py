import customtkinter as ctk
from database import execute_query

class FinanceFrame(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, fg_color="transparent", **kwargs)
        
        ctk.CTkLabel(self, text="التقارير المالية", font=("Tajawal", 28, "bold")).pack(pady=20)
        
        # Grid 3 Cards
        cards = ctk.CTkFrame(self, fg_color="transparent")
        cards.pack(fill="x", padx=20)
        
        self.card(cards, "المصروفات", "EXP", "red")
        self.card(cards, "الدخل", "INC", "green")
        self.card(cards, "صافي الربح", "NET", "white")

        # Expense Form
        form = ctk.CTkFrame(self, fg_color="#1A1A1A")
        form.pack(fill="x", padx=20, pady=20)
        
        ctk.CTkLabel(form, text="تسجيل مصروف جديد", font=("Tajawal", 18)).pack(side="right", padx=20, pady=20)
        
        self.e_title = ctk.CTkEntry(form, placeholder_text="البند", justify="right")
        self.e_title.pack(side="right", padx=10)
        
        self.e_amt = ctk.CTkEntry(form, placeholder_text="المبلغ", justify="right")
        self.e_amt.pack(side="right", padx=10)
        
        ctk.CTkButton(form, text="حفظ", command=self.add_exp, fg_color="red").pack(side="right", padx=20)

    def card(self, parent, title, key, color):
        f = ctk.CTkFrame(parent, height=100, fg_color="#1A1A1A")
        f.pack(side="right", expand=True, fill="both", padx=10)
        
        val = 0
        if key == "EXP":
            val = execute_query("SELECT sum(amount) FROM expenses", fetch_one=True)[0] or 0
        elif key == "INC":
            s = execute_query("SELECT sum(total_amount) FROM sales", fetch_one=True)[0] or 0
            sub = execute_query("SELECT sum(price) FROM subscriptions", fetch_one=True)[0] or 0
            val = s + sub
        else:
            # Recalc logic or simple placeholders for now
            pass
            
        ctk.CTkLabel(f, text=title, font=("Tajawal", 16)).pack(pady=10)
        ctk.CTkLabel(f, text=f"{val:.2f}", font=("Arial", 22, "bold"), text_color=color).pack()

    def add_exp(self):
        t = self.e_title.get()
        a = self.e_amt.get()
        if t and a:
            execute_query("INSERT INTO expenses (title, amount) VALUES (?,?)", (t, a), commit=True)
            # Refresh UI logic (full rebuild or clear)
            # self.refresh() - simplified
