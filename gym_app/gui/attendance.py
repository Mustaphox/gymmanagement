import customtkinter as ctk
from database import execute_query
from utils.helpers import setup_rtl_treeview, clear_tree, generate_qr_image, get_tk_image
import datetime

class AttendanceFrame(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, fg_color="transparent", **kwargs)
        
        # Tabs: 1. Live Checkin/Out 2. History
        self.tab = ctk.CTkTabview(self, anchor="e")
        self.tab.pack(fill="both", expand=True, padx=20, pady=10)
        
        self.t_live = self.tab.add("تسجيل مباشر")
        self.t_hist = self.tab.add("السجل الكامل")
        self.tab.set("تسجيل مباشر")

        self.setup_live()
        self.setup_history()

    def setup_live(self):
        # Split: Scanner (Left), Status/QR (Right)
        self.t_live.grid_columnconfigure(0, weight=1)
        self.t_live.grid_columnconfigure(1, weight=1)
        
        # --- Right: Member QR Gen ---
        fr_qr = ctk.CTkFrame(self.t_live, fg_color="#1A1A1A")
        fr_qr.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)
        
        ctk.CTkLabel(fr_qr, text="توليد QR للعضو", font=("Tajawal", 18)).pack(pady=10)
        self.e_mid = ctk.CTkEntry(fr_qr, placeholder_text="ID", justify="right")
        self.e_mid.pack(pady=5)
        ctk.CTkButton(fr_qr, text="عرض", command=self.gen_qr, fg_color="#E50914").pack(pady=5)
        self.lbl_qr = ctk.CTkLabel(fr_qr, text="")
        self.lbl_qr.pack(pady=10)

        # --- Left: Action ---
        fr_ac = ctk.CTkFrame(self.t_live, fg_color="#1A1A1A")
        fr_ac.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
        
        ctk.CTkLabel(fr_ac, text="تسجيل دخول / خروج", font=("Tajawal", 20, "bold")).pack(pady=20)
        
        self.e_scan = ctk.CTkEntry(fr_ac, placeholder_text="ID / Phone / Scan...", justify="right", width=250, height=40, font=("Arial", 16))
        self.e_scan.pack(pady=20)
        self.e_scan.bind("<Return>", self.do_scan)
        
        ctk.CTkButton(fr_ac, text="تنفيذ", command=self.do_scan, fg_color="green", width=200, height=50).pack(pady=10)
        
        self.lbl_status = ctk.CTkLabel(fr_ac, text="...", font=("Tajawal", 16))
        self.lbl_status.pack(pady=20)

    def gen_qr(self):
        mid = self.e_mid.get()
        if mid:
            img = generate_qr_image(mid)
            tk_img = get_tk_image(img, (150, 150))
            self.lbl_qr.configure(image=tk_img, text="")
            self.lbl_qr.image = tk_img

    def do_scan(self, event=None):
        val = self.e_scan.get().strip()
        if not val: return
        
        mem = execute_query("SELECT id, full_name, trainer_id FROM members WHERE id=? OR phone=?", (val, val), fetch_one=True)
        if not mem:
            self.lbl_status.configure(text="عضو غير موجود ❌", text_color="red")
            return
            
        mid = mem['id']
        name = mem['full_name']
        today = datetime.date.today()
        
        # Check active session
        sess = execute_query("SELECT id, check_in FROM attendance WHERE member_id=? AND date_only=? AND check_out IS NULL", 
                             (mid, today), fetch_one=True)
        
        if sess:
            # Check Out
            cin = datetime.datetime.strptime(sess['check_in'], "%Y-%m-%d %H:%M:%S")
            now = datetime.datetime.now()
            dur = (now - cin).total_seconds() / 60
            
            execute_query("UPDATE attendance SET check_out=?, duration_minutes=? WHERE id=?", (now, int(dur), sess['id']), commit=True)
            self.lbl_status.configure(text=f"تم الخروج: {name} (مدة: {int(dur)}د) ✅", text_color="green")
        else:
            # Check In
            execute_query("INSERT INTO attendance (member_id, date_only, trainer_id, source) VALUES (?,?,?, 'MANUAL')",
                          (mid, today, mem['trainer_id']), commit=True)
            self.lbl_status.configure(text=f"تم الدخول: {name} ✅", text_color="green")

        self.e_scan.delete(0, 'end')
        self.load_hist()

    def setup_history(self):
        # Filter
        fr = ctk.CTkFrame(self.t_hist)
        fr.pack(fill="x", padx=10, pady=5)
        
        self.chk_var = ctk.StringVar()
        self.chk_var.trace("w", self.load_hist)
        ctk.CTkEntry(fr, textvariable=self.chk_var, placeholder_text="بحث...", justify="right").pack(side="right", padx=5)

        # Table
        cols = ["dur", "out", "in", "date", "name"]
        heads = ["المدة", "خروج", "دخول", "تاريخ", "عضو"]
        self.tree = setup_rtl_treeview(self.t_hist, cols, heads)
        self.tree.pack(fill="both", expand=True, padx=10, pady=5)
        self.load_hist()

    def load_hist(self, *args):
        clear_tree(self.tree)
        s = f"%{self.chk_var.get()}%"
        rows = execute_query("""
            SELECT a.date_only, time(a.check_in) as cin, time(a.check_out) as cout, 
                   a.duration_minutes, m.full_name
            FROM attendance a JOIN members m ON a.member_id=m.id
            WHERE m.full_name LIKE ?
            ORDER BY a.check_in DESC LIMIT 50
        """, (s,), fetch_all=True)
        
        if not rows:
            return
            
        for r in rows:
            dur = f"{r['duration_minutes']} min" if r['duration_minutes'] else "--"
            cout = r['cout'] if r['cout'] else "Active"
            self.tree.insert("", "end", values=(dur, cout, r['cin'], r['date_only'], r['full_name']))
