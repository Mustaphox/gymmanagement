import customtkinter as ctk
from database import execute_query

# Wrapper for POS Tabs
from gui.pos_products import POSProductsFrame
from gui.pos_sales import POSSalesFrame

class POSFrame(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, fg_color="transparent", **kwargs)
        
        self.tab = ctk.CTkTabview(self, anchor="e")
        self.tab.pack(fill="both", expand=True, padx=10, pady=5)
        
        t_sales = self.tab.add("نقطة البيع")
        t_prods = self.tab.add("المنتجات")
        self.tab.set("نقطة البيع")
        
        self.sales = POSSalesFrame(t_sales)
        self.sales.pack(fill="both", expand=True)
        
        self.prods = POSProductsFrame(t_prods)
        self.prods.pack(fill="both", expand=True)
