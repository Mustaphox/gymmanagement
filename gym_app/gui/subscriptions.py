import customtkinter as ctk
from database import execute_query
from tkinter import messagebox
import datetime

class SubscriptionFrame(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, fg_color="transparent", **kwargs)
        
        top = ctk.CTkFrame(self, fg_color="transparent")
        top.pack(fill="x", padx=20, pady=20)
        ctk.CTkLabel(top, text="الاشتراكات", font=("Tajawal", 28, "bold")).pack(side="right")
        
        ctk.CTkButton(top, text="+ اشتراك جديد", font=("Tajawal", 15), fg_color="#E50914",
                      command=self.open_add).pack(side="left")

        # Table
        self.table = ctk.CTkScrollableFrame(self)
        self.table.pack(fill="both", expand=True, padx=20)
        
        self.load_data()

    def load_data(self):
        for w in self.table.winfo_children(): w.destroy()
        
        rows = execute_query("""
            SELECT s.*, m.full_name 
            FROM subscriptions s 
            JOIN members m ON s.member_id = m.id 
            ORDER BY s.id DESC
        """, fetch_all=True)

        if not rows:
            return
            
        for r in rows:
            card = ctk.CTkFrame(self.table, fg_color="#1A1A1A", height=50)
            card.pack(fill="x", pady=2)
            
            # RTL Order: Name (Right), Plan, End Date, Status, Actions (Left)
            ctk.CTkLabel(card, text=r['full_name'], width=150, anchor="e").pack(side="right", padx=10)
            ctk.CTkLabel(card, text=r['plan_name'], width=100).pack(side="right")
            
            end_date = r['end_date']
            ctk.CTkLabel(card, text=f"ينتهي: {end_date}").pack(side="right", padx=20)
            
            active = "نشط" if r['is_active'] else "منتهي"
            col = "green" if r['is_active'] else "red"
            ctk.CTkLabel(card, text=active, text_color=col).pack(side="right", padx=10)

            # Actions
            ctk.CTkButton(card, text="تجديد", width=60, fg_color="blue", command=lambda x=r: self.renew(x)).pack(side="left", padx=5)
            ctk.CTkButton(card, text="حذف", width=60, fg_color="red", command=lambda x=r: self.delete_sub(x)).pack(side="left", padx=5)

    def open_add(self):
        # Dialog for adding sub
        win = ctk.CTkToplevel(self)
        win.geometry("400x400")
        win.title("اشتراك جديد")
        
        ctk.CTkLabel(win, text="رقم العضو (ID)").pack(pady=10)
        e_id = ctk.CTkEntry(win)
        e_id.pack(pady=5)
        
        ctk.CTkLabel(win, text="الخطة").pack(pady=10)
        e_plan = ctk.CTkOptionMenu(win, values=["شهر", "3 أشهر", "سنة"])
        e_plan.pack(pady=5)

        def save():
            mid = e_id.get()
            if not mid: return
            
            days = 30
            price = 300
            if e_plan.get() == "3 أشهر": days=90; price=800
            if e_plan.get() == "سنة": days=365; price=2500
            
            start = datetime.date.today()
            end = start + datetime.timedelta(days=days)
            
            execute_query("INSERT INTO subscriptions (member_id, plan_name, start_date, end_date, price, is_active) VALUES (?,?,?,?,?,1)",
                          (mid, e_plan.get(), start, end, price), commit=True)
            win.destroy()
            self.load_data()

        ctk.CTkButton(win, text="حفظ", command=save, fg_color="#E50914").pack(pady=20)

    def delete_sub(self, row):
        if messagebox.askyesno("حذف", "حذف الاشتراك؟"):
            execute_query("DELETE FROM subscriptions WHERE id=?", (row['id'],), commit=True)
            self.load_data()

    def renew(self, row):
        # Extend end_date by 30 days logic (simplified)
        new_end = datetime.datetime.strptime(row['end_date'], "%Y-%m-%d").date() + datetime.timedelta(days=30)
        execute_query("UPDATE subscriptions SET end_date=?, is_active=1 WHERE id=?", (new_end, row['id']), commit=True)
        self.load_data()
