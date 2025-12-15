import customtkinter as ctk
from PIL import Image
import os
import sys

# Add path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from database import init_db
from gui.login import LoginFrame
from gui.dashboard import DashboardFrame
from gui.members import MembersFrame
from gui.subscriptions import SubscriptionFrame
from gui.attendance import AttendanceFrame
from gui.pos import POSFrame
from gui.finance import FinanceFrame
from gui.trainers import TrainersFrame
from gui.workout import WorkoutFrame
from gui.nutrition import NutritionFrame
from gui.equipment import EquipmentFrame
from gui.employees import EmployeesFrame
from gui.settings import SettingsFrame
from gui.backup import BackupFrame

# Theme
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("dark-blue") 

APP_NAME = "نظام إدارة الجيم - Gym Master"
COLOR_BG = "#0D0D0D"
COLOR_MENU = "#1A1A1A"
COLOR_ACCENT = "#E50914"

class GymApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Init DB first
        init_db()

        self.title(APP_NAME)
        self.geometry("1600x900")
        
        # Grid Layout: RTL -> Sidebar on Right (Col 1), Content on Left (Col 0)
        self.grid_columnconfigure(0, weight=1) # Content
        self.grid_columnconfigure(1, weight=0, minsize=280) # Sidebar
        self.grid_rowconfigure(0, weight=1)

        # Container
        self.main_container = ctk.CTkFrame(self, fg_color=COLOR_BG, corner_radius=0)
        self.main_container.grid(row=0, column=0, sticky="nsew")
        self.main_container.grid_rowconfigure(0, weight=1)
        self.main_container.grid_columnconfigure(0, weight=1)

        # Sidebar
        self.sidebar = ctk.CTkFrame(self, fg_color=COLOR_MENU, width=280, corner_radius=0)
        self.sidebar.grid(row=0, column=1, sticky="nsew")
        
        self.current_frame = None
        self.build_sidebar()
        
        # Start
        self.show_frame("Login")

    def build_sidebar(self):
        # Logo
        lbl = ctk.CTkLabel(self.sidebar, text="GYM MASTER", font=("Tajawal", 32, "bold"), text_color=COLOR_ACCENT)
        lbl.pack(pady=40)

        # Buttons
        btns = [
            ("لوحة التحكم", "Dashboard"),
            ("إدارة الأعضاء", "Members"),
            ("الاشتراكات", "Subscriptions"),
            ("سجل الحضور", "Attendance"),
            ("نقطة البيع (POS)", "POS"),
            ("التقارير المالية", "Finance"),
            ("التمارين", "Workout"),
            ("الأنظمة الغذائية", "Nutrition"),
            ("المعدات", "Equipment"),
            ("الموظفين & المدربين", "Employees"), # Merged access or separate? Let's keep simpler
            ("الإعدادات", "Settings"),
            ("النسخ الاحتياطي", "Backup"),
            ("تسجيل الخروج", "Login")
        ]
        
        for text, key in btns:
            color = "transparent"
            hover = COLOR_ACCENT
            text_color = "white"
            
            if key == "Login":
                text_color = COLOR_ACCENT
            
            b = ctk.CTkButton(self.sidebar, text=text, fg_color=color, hover_color=hover, text_color=text_color,
                              anchor="e", font=("Tajawal", 18), height=50,
                              command=lambda k=key: self.show_frame(k))
            b.pack(fill="x", pady=5, padx=20)

    def show_frame(self, name):
        if self.current_frame:
            self.current_frame.destroy()

        if name == "Login":
            self.sidebar.grid_forget() # Hide sidebar
            self.current_frame = LoginFrame(self.main_container, self)
        else:
            self.sidebar.grid(row=0, column=1, sticky="nsew") # Show sidebar
            
            if name == "Dashboard": self.current_frame = DashboardFrame(self.main_container)
            elif name == "Members": self.current_frame = MembersFrame(self.main_container)
            elif name == "Subscriptions": self.current_frame = SubscriptionFrame(self.main_container)
            elif name == "Attendance": self.current_frame = AttendanceFrame(self.main_container)
            elif name == "POS": self.current_frame = POSFrame(self.main_container)
            elif name == "Finance": self.current_frame = FinanceFrame(self.main_container)
            elif name == "Workout": self.current_frame = WorkoutFrame(self.main_container)
            elif name == "Nutrition": self.current_frame = NutritionFrame(self.main_container)
            elif name == "Equipment": self.current_frame = EquipmentFrame(self.main_container)
            elif name == "Employees": self.current_frame = EmployeesFrame(self.main_container)
            elif name == "Settings": self.current_frame = SettingsFrame(self.main_container)
            elif name == "Backup": self.current_frame = BackupFrame(self.main_container)
        
        self.current_frame.grid(row=0, column=0, sticky="nsew")

if __name__ == "__main__":
    app = GymApp()
    app.mainloop()
