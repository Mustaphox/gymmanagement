import customtkinter as ctk
from utils.theme import *

class Sidebar(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, fg_color=COLOR_DARK, **kwargs)
        self.master = master

        # Logo / Title
        self.logo = ctk.CTkLabel(self, text="GYM MASTER", font=(FONT_FAMILY, 28, "bold"), text_color=COLOR_RED)
        self.logo.pack(pady=40, padx=20)

        # Navigation Buttons
        self.create_nav_button("لوحة التحكم", "Dashboard")
        self.create_nav_button("إدارة الأعضاء", "Members")
        self.create_nav_button("الاشتراكات", "Subscriptions")
        self.create_nav_button("الحضور", "Attendance")
        self.create_nav_button("المبيعات", "POS")
        self.create_nav_button("المالية", "Finance")
        self.create_nav_button("الإعدادات", "Settings")

        # Logout at bottom
        self.logout_btn = ctk.CTkButton(self, text="تسجيل خروج", fg_color="transparent", 
                                        text_color="red", hover_color="#330000",
                                        font=(FONT_FAMILY, 14),
                                        command=lambda: print("Logout"))
        self.logout_btn.pack(side="bottom", pady=20)

    def create_nav_button(self, text, command_name):
        btn = ctk.CTkButton(self, text=text, 
                            font=(FONT_FAMILY, 16),
                            fg_color="transparent",
                            text_color=COLOR_WHITE,
                            hover_color=COLOR_RED,
                            height=50,
                            anchor="e", # Right align text for RTL
                            command=lambda: self.master.show_frame(command_name))
        btn.pack(fill="x", padx=10, pady=5)
