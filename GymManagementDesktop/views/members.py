import customtkinter as ctk
from utils.theme import *
import sqlite3

class MembersFrame(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, fg_color=COLOR_BLACK, **kwargs)

        # Header
        self.header = ctk.CTkFrame(self, fg_color="transparent")
        self.header.pack(fill="x", pady=30, padx=30)
        
        self.title = ctk.CTkLabel(self.header, text="قائمة الأعضاء", font=(FONT_FAMILY, 30, "bold"), text_color=COLOR_WHITE)
        self.title.pack(side="right") # RTL

        self.add_btn = ctk.CTkButton(self.header, text="+ إضافة عضو", fg_color=COLOR_RED, font=(FONT_FAMILY, 14, "bold"))
        self.add_btn.pack(side="left")

        # Filters
        self.filters = ctk.CTkFrame(self, fg_color=COLOR_DARK, height=60)
        self.filters.pack(fill="x", padx=30, pady=10)
        
        self.search = ctk.CTkEntry(self.filters, placeholder_text="بحث بالاسم...", width=300, justify="right")
        self.search.pack(side="right", padx=20, pady=10)

        # Table Header
        self.table_header = ctk.CTkFrame(self, fg_color=COLOR_DARK_GRAY, height=40)
        self.table_header.pack(fill="x", padx=30, pady=(10, 0))
        
        header_cols = ["الإجراءات", "الحالة", "رقم الهاتف", "الاسم", "#"]
        for col in header_cols:
            lbl = ctk.CTkLabel(self.table_header, text=col, font=(FONT_FAMILY, 14, "bold"))
            lbl.pack(side="left", expand=True, fill="x")

        # Table Rows Container
        self.rows_frame = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.rows_frame.pack(fill="both", expand=True, padx=30, pady=5)

        self.load_members()

    def load_members(self):
        db = sqlite3.connect("database/gym.db")
        db.row_factory = sqlite3.Row
        cur = db.cursor()
        rows = cur.execute("SELECT * FROM members ORDER BY id DESC").fetchall()
        db.close()

        for row in rows:
            self.create_row(row)

    def create_row(self, row):
        row_frame = ctk.CTkFrame(self.rows_frame, fg_color=COLOR_DARK, height=50)
        row_frame.pack(fill="x", pady=2)
        
        # Columns (Matched with Header, Reverse Order because of pack side left?)
        # Header was: Actions, Status, Phone, Name, ID
        # We pack left to right, so we need: Actions, Status, Phone, Name, ID to match header?
        # Actually in Header I packed left.
        
        vals = ["...", row['status'], row['phone'], row['full_name'], str(row['id'])]
        
        for v in vals:
            lbl = ctk.CTkLabel(row_frame, text=v, font=(FONT_FAMILY, 14))
            lbl.pack(side="left", expand=True, fill="x")
