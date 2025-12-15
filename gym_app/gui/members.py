import customtkinter as ctk
from database import execute_query
from tkinter import messagebox

class MembersFrame(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, fg_color="transparent", **kwargs)
        
        # --- Top Header ---
        top = ctk.CTkFrame(self, fg_color="transparent")
        top.pack(fill="x", padx=20, pady=20)
        
        ctk.CTkLabel(top, text="إدارة الأعضاء", font=("Tajawal", 28, "bold"), text_color="white").pack(side="right")
        
        # Add Button
        self.btn_add = ctk.CTkButton(top, text="+ إضافة عضو", font=("Tajawal", 15, "bold"), 
                                     fg_color="#E50914", width=150, height=40,
                                     command=self.open_add_dialog)
        self.btn_add.pack(side="left")

        # --- Filter & Search Bar ---
        bar = ctk.CTkFrame(self, fg_color="#1A1A1A")
        bar.pack(fill="x", padx=20, pady=10)
        
        self.search_var = ctk.StringVar()
        self.search_var.trace("w", self.load_data)
        
        # Search Entry (Right aligned)
        lbl_search = ctk.CTkLabel(bar, text=":بحث", font=("Tajawal", 14))
        lbl_search.pack(side="right", padx=10, pady=10)
        
        entry_search = ctk.CTkEntry(bar, textvariable=self.search_var, width=250, justify="right", font=("Tajawal", 14))
        entry_search.pack(side="right", padx=10, pady=10)

        # --- Table Area ---
        self.table = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.table.pack(fill="both", expand=True, padx=20, pady=10)
        
        # Table Header
        header = ctk.CTkFrame(self.table, height=50, fg_color="#333")
        header.pack(fill="x", pady=2)
        cols = ["تحكم", "الحالة", "الهاتف", "الاسم", "المعرّف"]
        for col in cols:
            ctk.CTkLabel(header, text=col, font=("Tajawal", 14, "bold"), text_color="white").pack(side="right", expand=True, fill="x")

        self.load_data()

    def load_data(self, *args):
        # Clear existing
        for widget in self.table.winfo_children():
            if isinstance(widget, ctk.CTkFrame) and widget.winfo_height() != 50: # Skip header rough check (better to store header ref)
                 pass # Actually let's just clear everything except header or rebuild header
        
        # Rebuild all for simplicity
        for w in self.table.winfo_children(): w.destroy()
        
        # Header Again
        header = ctk.CTkFrame(self.table, height=50, fg_color="#333")
        header.pack(fill="x", pady=2)
        cols = ["تحكم", "الحالة", "الهاتف", "الاسم", "المعرّف"]
        for col in cols:
            ctk.CTkLabel(header, text=col, font=("Tajawal", 14, "bold"), text_color="white").pack(side="right", expand=True, fill="x")

        # Query
        s = f"%{self.search_var.get()}%"
        rows = execute_query("SELECT * FROM members WHERE full_name LIKE ? OR phone LIKE ? ORDER BY id DESC", (s, s), fetch_all=True)

        if not rows:
            return
            
        for row in rows:
            self.create_row(row)

    def create_row(self, row):
        card = ctk.CTkFrame(self.table, height=50, fg_color="#1A1A1A")
        card.pack(fill="x", pady=2)
        
        # ID
        ctk.CTkLabel(card, text=str(row['id'])).pack(side="right", expand=True, fill="x")
        # Name
        ctk.CTkLabel(card, text=row['full_name']).pack(side="right", expand=True, fill="x")
        # Phone
        ctk.CTkLabel(card, text=row['phone']).pack(side="right", expand=True, fill="x")
        # Status
        color = "green" if row['status'] == 'ACTIVE' else "red"
        ctk.CTkLabel(card, text=row['status'], text_color=color).pack(side="right", expand=True, fill="x")
        
        # Actions
        actions = ctk.CTkFrame(card, fg_color="transparent")
        actions.pack(side="right", expand=True, fill="x")
        
        btn_edit = ctk.CTkButton(actions, text="تعديل", width=60, fg_color="blue", font=("Tajawal", 12),
                                 command=lambda r=row: self.open_edit_dialog(r))
        btn_edit.pack(side="right", padx=2)
        
        btn_del = ctk.CTkButton(actions, text="حذف", width=60, fg_color="red", font=("Tajawal", 12),
                                command=lambda r=row: self.delete_member(r))
        btn_del.pack(side="right", padx=2)

    def delete_member(self, row):
        if messagebox.askyesno("تأكيد", f"هل أنت متأكد من حذف العضو {row['full_name']}؟"):
            execute_query("DELETE FROM members WHERE id=?", (row['id'],), commit=True)
            self.load_data()

    def open_add_dialog(self):
        self.open_dialog()

    def open_edit_dialog(self, row):
        self.open_dialog(row)

    def open_dialog(self, row=None):
        win = ctk.CTkToplevel(self)
        win.title("بيانات العضو")
        win.geometry("400x600")
        
        is_edit = row is not None
        
        ctk.CTkLabel(win, text="الاسم الكامل", font=("Tajawal", 14)).pack(pady=5)
        e_name = ctk.CTkEntry(win, justify="right")
        e_name.pack(pady=5)
        if is_edit: e_name.insert(0, row['full_name'])
        
        ctk.CTkLabel(win, text="رقم الهاتف", font=("Tajawal", 14)).pack(pady=5)
        e_phone = ctk.CTkEntry(win, justify="right")
        e_phone.pack(pady=5)
        if is_edit: e_phone.insert(0, row['phone'])
        
        ctk.CTkLabel(win, text="الجنس", font=("Tajawal", 14)).pack(pady=5)
        e_gender = ctk.CTkOptionMenu(win, values=["M", "F"])
        e_gender.pack(pady=5)
        if is_edit and row['gender']: e_gender.set(row['gender'])

        def save():
            if is_edit:
                execute_query("UPDATE members SET full_name=?, phone=?, gender=? WHERE id=?",
                              (e_name.get(), e_phone.get(), e_gender.get(), row['id']), commit=True)
            else:
                execute_query("INSERT INTO members (full_name, phone, gender, status) VALUES (?, ?, ?, 'ACTIVE')",
                              (e_name.get(), e_phone.get(), e_gender.get()), commit=True)
            win.destroy()
            self.load_data()

        ctk.CTkButton(win, text="حفظ", fg_color="#E50914", command=save).pack(pady=20)
