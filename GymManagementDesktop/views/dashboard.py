import customtkinter as ctk
from utils.theme import *
import sqlite3

class DashboardFrame(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, fg_color=COLOR_BLACK, **kwargs)

        # Title
        self.title = ctk.CTkLabel(self, text="لوحة التحكم", font=(FONT_FAMILY, 30, "bold"), text_color=COLOR_WHITE)
        self.title.pack(pady=30, padx=30, anchor="ne")

        # Stats Container
        self.stats_container = ctk.CTkFrame(self, fg_color="transparent")
        self.stats_container.pack(fill="x", padx=30)
        
        # Fetch Data
        db = sqlite3.connect("database/gym.db")
        cur = db.cursor()
        
        members_count = cur.execute("SELECT COUNT(*) FROM members").fetchone()[0]
        income = cur.execute("SELECT SUM(total_amount) FROM sales").fetchone()[0] or 0.0
        subs_revenue = cur.execute("SELECT SUM(price) FROM subscriptions").fetchone()[0] or 0.0
        total_income = income + subs_revenue

        db.close()

        # Cards
        self.create_stat_card("إجمالي الأعضاء", str(members_count), COLOR_RED, 0)
        self.create_stat_card("إيرادات اليوم", f"{total_income} SAR", "#00C851", 1)
        self.create_stat_card("حضور اليوم", "12", "#FFBB33", 2)
        self.create_stat_card("اشتراكات منتهية", "5", "#ff4444", 3)

    def create_stat_card(self, title, value, color, col_idx):
        card = ctk.CTkFrame(self.stats_container, fg_color=COLOR_DARK, corner_radius=15, border_width=1, border_color=COLOR_DARK_GRAY)
        card.pack(side="right", expand=True, fill="both", padx=10) # Right side pack for RTL feel
        
        lbl_title = ctk.CTkLabel(card, text=title, font=(FONT_FAMILY, 14), text_color=COLOR_GRAY)
        lbl_title.pack(pady=(20, 5))
        
        lbl_val = ctk.CTkLabel(card, text=value, font=(FONT_FAMILY, 28, "bold"), text_color=color)
        lbl_val.pack(pady=(0, 20))
