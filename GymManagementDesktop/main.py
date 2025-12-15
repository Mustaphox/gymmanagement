import customtkinter as ctk
from PIL import Image
import os
import sys

# Add current dir to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from utils.theme import *
from views.sidebar import Sidebar
from views.dashboard import DashboardFrame
from views.members import MembersFrame
from views.subscriptions import SubscriptionsFrame
from views.attendance import AttendanceFrame
from views.pos import POSFrame
from views.finance import FinanceFrame

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("dark-blue") 

class GymApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title(APP_TITLE)
        self.geometry("1400x900") # Larger default
        
        self.grid_columnconfigure(0, weight=1) 
        self.grid_columnconfigure(1, weight=0, minsize=260) 
        self.grid_rowconfigure(0, weight=1)

        self.current_frame = None

        # 1. Sidebar (Right)
        self.sidebar = Sidebar(self, width=260, corner_radius=0)
        self.sidebar.grid(row=0, column=1, sticky="nsew")

        # 2. Main Content (Left)
        self.main_container = ctk.CTkFrame(self, corner_radius=0, fg_color=COLOR_BLACK)
        self.main_container.grid(row=0, column=0, sticky="nsew")
        self.main_container.grid_rowconfigure(0, weight=1)
        self.main_container.grid_columnconfigure(0, weight=1)

        self.show_frame("Dashboard")

    def show_frame(self, name):
        if self.current_frame:
            self.current_frame.destroy()

        if name == "Dashboard":
            self.current_frame = DashboardFrame(self.main_container)
        elif name == "Members":
            self.current_frame = MembersFrame(self.main_container)
        elif name == "Subscriptions":
            self.current_frame = SubscriptionsFrame(self.main_container)
        elif name == "Attendance":
            self.current_frame = AttendanceFrame(self.main_container)
        elif name == "POS":
            self.current_frame = POSFrame(self.main_container)
        elif name == "Finance":
            self.current_frame = FinanceFrame(self.main_container)
        else:
            self.current_frame = ctk.CTkLabel(self.main_container, text=f"Page {name} Coming Soon")
        
        self.current_frame.grid(row=0, column=0, sticky="nsew")

if __name__ == "__main__":
    app = GymApp()
    app.mainloop()
