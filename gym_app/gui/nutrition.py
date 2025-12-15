import customtkinter as ctk
from database import execute_query
from utils.helpers import setup_rtl_treeview, clear_tree
from tkinter import messagebox

class NutritionFrame(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, fg_color="transparent", **kwargs)
        
        top = ctk.CTkFrame(self, fg_color="transparent")
        top.pack(fill="x", padx=20, pady=20)
        ctk.CTkLabel(top, text="الأنظمة الغذائية", font=("Tajawal", 28, "bold")).pack(side="right")
        
        # Form
        form = ctk.CTkFrame(self, fg_color="#1A1A1A")
        form.pack(fill="x", padx=20)
        
        self.e_title = ctk.CTkEntry(form, placeholder_text="نوع النظام (كيتو، تضخيم...)", justify="right", width=200)
        self.e_title.pack(side="right", padx=10, pady=10)
        
        self.e_cals = ctk.CTkEntry(form, placeholder_text="السعرات اليومية", justify="right", width=120)
        self.e_cals.pack(side="right", padx=10)
        
        self.e_mid = ctk.CTkEntry(form, placeholder_text="رقم العضو (Member ID)", justify="right", width=120)
        self.e_mid.pack(side="right", padx=10)
        
        ctk.CTkButton(form, text="حفظ النظام", command=self.add_plan, fg_color="#E50914").pack(side="right", padx=10)

        # Table
        self.tree = setup_rtl_treeview(self, ["cals", "title", "member", "id"], ["السعرات", "النظام", "العضو", "ID"])
        self.tree.pack(fill="both", expand=True, padx=20, pady=10)
        
        ctk.CTkButton(self, text="حذف المحدد", fg_color="red", command=self.delete_plan).pack(pady=5)
        
        self.load_data()

    def add_plan(self):
        title = self.e_title.get()
        cals = self.e_cals.get()
        mid = self.e_mid.get()
        
        if not mid: return
        
        mem = execute_query("SELECT id FROM members WHERE id=?", (mid,), fetch_one=True)
        if not mem:
            messagebox.showerror("خطأ", "العضو غير موجود")
            return

        execute_query("INSERT INTO nutrition_plans (member_id, title, daily_calories) VALUES (?,?,?)",
                      (mid, title, cals), commit=True)
        self.load_data()

    def load_data(self):
        clear_tree(self.tree)
        rows = execute_query("""
            SELECT n.*, m.full_name 
            FROM nutrition_plans n JOIN members m ON n.member_id = m.id
        """, fetch_all=True)
        if rows:
            for r in rows:
                self.tree.insert("", "end", values=(r['daily_calories'], r['title'], r['full_name'], r['id']))

    def delete_plan(self):
        sel = self.tree.selection()
        if sel:
            pid = self.tree.item(sel[0])['values'][3]
            execute_query("DELETE FROM nutrition_plans WHERE id=?", (pid,), commit=True)
            self.load_data()
