import customtkinter as ctk
from database import execute_query
from utils.charts import create_bar_chart
import matplotlib.pyplot as plt

class DashboardFrame(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, fg_color="transparent", **kwargs)
        
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        # --- Top Stats Cards ---
        stats_box = ctk.CTkFrame(self, fg_color="transparent")
        stats_box.grid(row=0, column=0, sticky="ew", padx=20, pady=20)
        
        # Real Data Queries
        c_members = execute_query("SELECT count(*) FROM members", fetch_one=True)[0]
        c_active = execute_query("SELECT count(*) FROM members WHERE status='ACTIVE'", fetch_one=True)[0]
        # Today's Revenue
        c_rev_sales = execute_query("SELECT sum(total_amount) FROM sales WHERE date(created_at)=date('now')", fetch_one=True)[0] or 0
        c_rev_subs = execute_query("SELECT sum(price) FROM subscriptions WHERE date(start_date)=date('now')", fetch_one=True)[0] or 0
        total_rev = c_rev_sales + c_rev_subs
        
        c_attn = execute_query("SELECT count(*) FROM attendance WHERE date_only=date('now')", fetch_one=True)[0]

        # Cards (RTL: Rightmost first)
        self.make_card(stats_box, "الأعضاء", str(c_members), "#E50914")
        self.make_card(stats_box, "نشطين", str(c_active), "green")
        self.make_card(stats_box, "دخل اليوم", f"{total_rev:.0f}", "blue")
        self.make_card(stats_box, "حضور اليوم", str(c_attn), "orange")

        # --- Body ---
        body = ctk.CTkFrame(self, fg_color="transparent")
        body.grid(row=1, column=0, sticky="nsew", padx=20)
        body.grid_columnconfigure(0, weight=1)
        body.grid_columnconfigure(1, weight=1)

        # Chart 1: Sales last 5 days
        chart1 = ctk.CTkFrame(body, fg_color="#1A1A1A")
        chart1.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)
        self.draw_sales_chart(chart1)

        # Low Stock Alert
        alert_box = ctk.CTkScrollableFrame(body, label_text="تنبيهات المخزون", fg_color="#1A1A1A")
        alert_box.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
        self.show_low_stock(alert_box)

    def make_card(self, parent, title, value, color):
        f = ctk.CTkFrame(parent, height=100, fg_color="#1A1A1A")
        f.pack(side="right", fill="x", expand=True, padx=5)
        
        ctk.CTkLabel(f, text=title, font=("Tajawal", 14), text_color="gray").pack(pady=10)
        ctk.CTkLabel(f, text=value, font=("Arial", 24, "bold"), text_color=color).pack()

    def show_low_stock(self, parent):
        lows = execute_query("SELECT name, stock, low_stock_limit FROM products WHERE stock <= low_stock_limit", fetch_all=True)
        if not lows or lows is None:
            ctk.CTkLabel(parent, text="المخزون جيد ✅", font=("Tajawal", 16)).pack(pady=20)
            return
        for p in lows:
            msg = f"{p['name']} (باقي {p['stock']})"
            ctk.CTkLabel(parent, text=msg, text_color="orange", font=("Tajawal", 14)).pack(anchor="e", padx=10, pady=2)

    def draw_sales_chart(self, parent):
        # Last 5 days sales
        data = execute_query("""
            SELECT date(created_at) as d, sum(total_amount) 
            FROM sales 
            WHERE created_at >= date('now', '-5 days') 
            GROUP BY d ORDER BY d
        """, fetch_all=True)
        
        x = [r[0] for r in data]
        y = [r[1] for r in data]
        if not x: 
            x = ["Today"]
            y = [0]
            
        create_bar_chart(parent, x, y, "مبيعات آخر 5 أيام", "", "")
