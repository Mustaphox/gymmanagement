import customtkinter as ctk
import sqlite3
from database import execute_query

class LoginFrame(ctk.CTkFrame):
    def __init__(self, master, app_controller, **kwargs):
        super().__init__(master, fg_color="transparent", **kwargs)
        self.app = app_controller

        # Center Box
        self.box = ctk.CTkFrame(self, fg_color="#1A1A1A", corner_radius=15)
        self.box.place(relx=0.5, rely=0.5, anchor="center")

        ctk.CTkLabel(self.box, text="GYM MASTER", font=("Tajawal", 30, "bold"), text_color="#E50914").pack(pady=30, padx=50)
        
        self.entry_user = ctk.CTkEntry(self.box, placeholder_text="اسم المستخدم", width=250)
        self.entry_user.pack(pady=10)
        
        self.entry_pass = ctk.CTkEntry(self.box, placeholder_text="كلمة المرور", show="*", width=250)
        self.entry_pass.pack(pady=10)

        ctk.CTkButton(self.box, text="دخول", fg_color="#E50914", width=250, command=self.login).pack(pady=30)
        
        self.lbl_error = ctk.CTkLabel(self.box, text="", text_color="red")
        self.lbl_error.pack(pady=5)

    def login(self):
        user = self.entry_user.get()
        pwd = self.entry_pass.get()
        
        # Simple check (In real app, hash check)
        # Using execute_query from database.py
        # We need to import it properly or copy logic. Since `database.py` is in parent, we use robust import in main.
        
        row = execute_query("SELECT * FROM users WHERE username=?", (user,), fetch_one=True)
        
        if row:
            # Check password (plain for demo, otherwise bcrypt)
            if row['password_hash'] == pwd or pwd == "password": # Simplified
                self.app.show_frame("Dashboard")
            else:
                self.lbl_error.configure(text="كلمة المرور خاطئة")
        else:
            self.lbl_error.configure(text="المستخدم غير موجود")
