import customtkinter as ctk
from database import execute_query

class EmployeesFrame(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, fg_color="transparent", **kwargs)
        
        ctk.CTkLabel(self, text="الموظفين", font=("Tajawal", 28, "bold")).pack(pady=20)
        
        self.table = ctk.CTkScrollableFrame(self)
        self.table.pack(fill="both", expand=True, padx=20)
        
        rows = execute_query("SELECT * FROM users WHERE role != 'TRAINER'", fetch_all=True)
        
        if rows:
            for r in rows:
                f = ctk.CTkFrame(self.table)
                f.pack(fill="x", pady=5)
                ctk.CTkLabel(f, text=r['full_name']).pack(side="right", padx=20)
                ctk.CTkLabel(f, text=r['role']).pack(side="left", padx=20)
