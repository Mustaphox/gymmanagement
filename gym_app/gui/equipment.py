import customtkinter as ctk
from database import execute_query
from utils.helpers import setup_rtl_treeview, clear_tree
from tkinter import messagebox

class EquipmentFrame(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, fg_color="transparent", **kwargs)
        
        top = ctk.CTkFrame(self, fg_color="transparent")
        top.pack(fill="x", padx=20, pady=20)
        ctk.CTkLabel(top, text="إدارة المعدات", font=("Tajawal", 28, "bold")).pack(side="right")
        
        # Form
        form = ctk.CTkFrame(self, fg_color="#1A1A1A")
        form.pack(fill="x", padx=20)
        
        self.e_name = ctk.CTkEntry(form, placeholder_text="اسم الجهاز", justify="right")
        self.e_name.pack(side="right", padx=10, pady=10)
        
        self.e_status = ctk.CTkOptionMenu(form, values=["WORKING", "MAINTENANCE", "BROKEN"])
        self.e_status.pack(side="right", padx=10)
        
        ctk.CTkButton(form, text="إضافة", command=self.add_eq, fg_color="#E50914").pack(side="right", padx=10)

        # Table
        self.tree = setup_rtl_treeview(self, ["status", "name", "id"], ["الحالة", "الاسم", "ID"])
        self.tree.pack(fill="both", expand=True, padx=20, pady=10)
        
        ctk.CTkButton(self, text="حذف المحدد", fg_color="red", command=self.delete_eq).pack(pady=5)
        
        self.load_data()

    def add_eq(self):
        name = self.e_name.get()
        stat = self.e_status.get()
        if name:
            execute_query("INSERT INTO equipment (name, status) VALUES (?,?)", (name, stat), commit=True)
            self.load_data()

    def load_data(self):
        clear_tree(self.tree)
        rows = execute_query("SELECT * FROM equipment", fetch_all=True)
        if rows:
            for r in rows:
                self.tree.insert("", "end", values=(r['status'], r['name'], r['id']))

    def delete_eq(self):
        sel = self.tree.selection()
        if sel:
            pid = self.tree.item(sel[0])['values'][2]
            execute_query("DELETE FROM equipment WHERE id=?", (pid,), commit=True)
            self.load_data()
