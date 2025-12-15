import customtkinter as ctk

class SettingsFrame(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, fg_color="transparent", **kwargs)
        ctk.CTkLabel(self, text="الإعدادات", font=("Tajawal", 30)).pack(pady=50)

class BackupFrame(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, fg_color="transparent", **kwargs)
        ctk.CTkLabel(self, text="النسخ الاحتياطي", font=("Tajawal", 30)).pack(pady=50)
        ctk.CTkButton(self, text="إنشاء نسخة احتياطية الآن", fg_color="green").pack(pady=20)
