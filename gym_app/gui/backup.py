import customtkinter as ctk
import shutil
import datetime
import os

class BackupFrame(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, fg_color="transparent", **kwargs)
        
        ctk.CTkLabel(self, text="النسخ الاحتياطي لقاعدة البيانات", font=("Tajawal", 28, "bold")).pack(pady=40)
        
        self.btn = ctk.CTkButton(self, text="Backup Now (gym.db)", font=("Tajawal", 18), 
                                 fg_color="green", width=200, height=50,
                                 command=self.do_backup)
        self.btn.pack(pady=20)

        self.lbl_status = ctk.CTkLabel(self, text="")
        self.lbl_status.pack(pady=20)

    def do_backup(self):
        try:
            ts = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            dst = f"backup_gym_{ts}.db"
            if os.path.exists("gym.db"):
                shutil.copy("gym.db", dst)
                self.lbl_status.configure(text=f"تم النسخ بنجاح: {dst}", text_color="green")
            else:
                self.lbl_status.configure(text="لم يتم العثور على قاعدة البيانات", text_color="red")
        except Exception as e:
            self.lbl_status.configure(text=str(e), text_color="red")
