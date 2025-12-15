import customtkinter as ctk
from database import execute_query
from utils.helpers import setup_rtl_treeview, clear_tree

class TrainersFrame(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, fg_color="transparent", **kwargs)
        
        # Header
        top = ctk.CTkFrame(self, fg_color="transparent")
        top.pack(fill="x", padx=20, pady=20)
        ctk.CTkLabel(top, text="المدربين", font=("Tajawal", 28, "bold")).pack(side="right")
        
        # Add Form
        form = ctk.CTkFrame(self, fg_color="#1A1A1A")
        form.pack(fill="x", padx=20)
        
        self.e_name = ctk.CTkEntry(form, placeholder_text="اسم المدرب", justify="right")
        self.e_name.pack(side="right", padx=10, pady=10)
        
        ctk.CTkButton(form, text="إضافة مدرب", command=self.add_trainer, fg_color="#E50914").pack(side="right", padx=10)

        # List
        self.tree = setup_rtl_treeview(self, ["salary", "phone", "name", "id"], ["الراتب", "الهاتف", "الاسم", "ID"])
        self.tree.pack(fill="both", expand=True, padx=20, pady=10)
        
        self.load_trainers()

    def add_trainer(self):
        name = self.e_name.get()
        if name:
            # Create user first with role TRAINER
            uid = execute_query("INSERT INTO users (username, full_name, role, password_hash) VALUES (?, ?, 'TRAINER', '123')",
                                (name, name), commit=True)
            # Add to trainer data
            execute_query("INSERT INTO trainer_data (user_id) VALUES (?)", (uid,), commit=True)
            self.load_trainers()

    def load_trainers(self):
        clear_tree(self.tree)
        rows = execute_query("""
            SELECT u.id, u.full_name, u.phone, u.salary 
            FROM users u 
            WHERE role='TRAINER'
        """, fetch_all=True)
        for r in rows:
            self.tree.insert("", "end", values=(r['salary'], r['phone'], r['full_name'], r['id']))
