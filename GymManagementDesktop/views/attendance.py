import customtkinter as ctk
from utils.theme import *
import sqlite3
import qrcode
from PIL import Image

class AttendanceFrame(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, fg_color=COLOR_BLACK, **kwargs)

        self.title = ctk.CTkLabel(self, text="تسجيل الحضور (QR)", font=(FONT_FAMILY, 30, "bold"), text_color=COLOR_WHITE)
        self.title.pack(pady=30)

        # Simulation of QR Scan
        self.scan_frame = ctk.CTkFrame(self, fg_color=COLOR_DARK)
        self.scan_frame.pack(pady=20, padx=50, fill="x")

        self.entry_id = ctk.CTkEntry(self.scan_frame, placeholder_text="أدخل رقم العضو / امسح الكود", width=300)
        self.entry_id.pack(pady=20)

        self.btn_checkin = ctk.CTkButton(self.scan_frame, text="✅ تسجيل دخول", fg_color="green", command=self.check_in)
        self.btn_checkin.pack(pady=10)

        # Recent Logs
        self.lbl_recent = ctk.CTkLabel(self, text="آخر الحضور", font=(FONT_FAMILY, 18, "bold"))
        self.lbl_recent.pack(pady=(30, 10))
        
        self.logs_frame = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.logs_frame.pack(fill="both", expand=True, padx=50)

        self.load_logs()

    def check_in(self):
        mid = self.entry_id.get()
        if not mid: return

        db = sqlite3.connect("database/gym.db")
        cur = db.cursor()
        
        # Verify Member
        m = cur.execute("SELECT id, full_name, status FROM members WHERE id=?", (mid,)).fetchone()
        if not m:
            print("Member not found") 
            db.close()
            return
            
        cur.execute("INSERT INTO attendance (member_id, date_only) VALUES (?, datetime('now'))", (mid,))
        db.commit()
        db.close()
        
        self.entry_id.delete(0, 'end')
        self.load_logs()

    def load_logs(self):
        for w in self.logs_frame.winfo_children(): w.destroy()

        db = sqlite3.connect("database/gym.db")
        db.row_factory = sqlite3.Row
        cur = db.cursor()
        rows = cur.execute("""
            SELECT a.*, m.full_name 
            FROM attendance a 
            JOIN members m ON a.member_id = m.id 
            ORDER BY a.check_in DESC LIMIT 20
        """).fetchall()
        db.close()

        for row in rows:
            f = ctk.CTkFrame(self.logs_frame, fg_color=COLOR_DARK)
            f.pack(fill="x", pady=2)
            
            ctk.CTkLabel(f, text=row['check_in'], text_color="gray").pack(side="left", padx=20)
            ctk.CTkLabel(f, text=row['full_name'], font=(FONT_FAMILY, 14, "bold")).pack(side="right", padx=20)
