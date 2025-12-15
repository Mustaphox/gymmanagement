import customtkinter as ctk
from utils.theme import *
import sqlite3
from datetime import datetime, timedelta

class SubscriptionsFrame(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, fg_color=COLOR_BLACK, **kwargs)

        # Header
        self.header = ctk.CTkFrame(self, fg_color="transparent")
        self.header.pack(fill="x", pady=30, padx=30)
        
        self.title = ctk.CTkLabel(self.header, text="إدارة الاشتراكات", font=(FONT_FAMILY, 30, "bold"), text_color=COLOR_WHITE)
        self.title.pack(side="right")

        # Form Container
        self.form_frame = ctk.CTkFrame(self, fg_color=COLOR_DARK)
        self.form_frame.pack(fill="x", padx=30, pady=10)
        
        # Simple Form to add sub
        ctk.CTkLabel(self.form_frame, text="إضافة اشتراك جديد", font=(FONT_FAMILY, 16)).pack(pady=10)
        
        self.member_id_entry = ctk.CTkEntry(self.form_frame, placeholder_text="رقم العضو (ID)")
        self.member_id_entry.pack(pady=5)
        
        self.plan_menu = ctk.CTkOptionMenu(self.form_frame, values=["Daily", "Monthly", "3 Months", "6 Months", "Yearly"])
        self.plan_menu.pack(pady=5)
        
        self.btn_add = ctk.CTkButton(self.form_frame, text="تفعيل الاشتراك", fg_color=COLOR_RED, command=self.add_subscription)
        self.btn_add.pack(pady=10)

        # List
        self.list_frame = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.list_frame.pack(fill="both", expand=True, padx=30, pady=20)
        
        self.load_subscriptions()

    def add_subscription(self):
        mid = self.member_id_entry.get()
        plan = self.plan_menu.get()
        
        if not mid: return

        # Calculate dates
        start = datetime.now()
        days = 30
        price = 300
        if plan == "Daily": days=1; price=50
        if plan == "Yearly": days=365; price=2000
        
        end = start + timedelta(days=days)
        
        db = sqlite3.connect("database/gym.db")
        cur = db.cursor()
        try:
            cur.execute("""INSERT INTO subscriptions (member_id, plan_name, start_date, end_date, price, is_active)
                           VALUES (?, ?, ?, ?, ?, 1)""", 
                        (mid, plan, start.date(), end.date(), price))
            # Set Member Active
            cur.execute("UPDATE members SET status='ACTIVE' WHERE id=?", (mid,))
            db.commit()
            print("Sub added")
            self.load_subscriptions()
        except Exception as e:
            print(e)
        finally:
            db.close()

    def load_subscriptions(self):
        # Clear
        for w in self.list_frame.winfo_children(): w.destroy()
        
        db = sqlite3.connect("database/gym.db")
        db.row_factory = sqlite3.Row
        cur = db.cursor()
        rows = cur.execute("""
            SELECT s.*, m.full_name 
            FROM subscriptions s 
            JOIN members m ON s.member_id = m.id 
            ORDER BY s.id DESC
        """).fetchall()
        db.close()

        for row in rows:
            f = ctk.CTkFrame(self.list_frame, fg_color=COLOR_DARK)
            f.pack(fill="x", pady=2)
            
            ctk.CTkLabel(f, text=f"{row['price']} SAR", text_color=COLOR_RED).pack(side="left", padx=10)
            ctk.CTkLabel(f, text=f"{row['end_date']} :إلى", text_color="gray").pack(side="left", padx=5)
            ctk.CTkLabel(f, text=row['plan_name']).pack(side="left", padx=10)
            
            ctk.CTkLabel(f, text=row['full_name'], font=(FONT_FAMILY, 14, "bold")).pack(side="right", padx=10)
