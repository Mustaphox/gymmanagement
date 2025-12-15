import customtkinter as ctk
from tkinter import messagebox
from database import execute_query
from utils.helpers import setup_rtl_treeview, clear_tree
import datetime

class POSSalesFrame(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, fg_color="transparent", **kwargs)

        self.grid_columnconfigure(0, weight=1) # Cart
        self.grid_columnconfigure(1, weight=2) # Products List

        # --- Products List (Right) ---
        p_frame = ctk.CTkFrame(self, fg_color="transparent")
        p_frame.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)
        
        # Search / Barcode
        search_fr = ctk.CTkFrame(p_frame, fg_color="#1A1A1A")
        search_fr.pack(fill="x", pady=5)
        
        ctk.CTkLabel(search_fr, text="باركود / بحث:", font=("Tajawal", 14)).pack(side="right", padx=10)
        self.e_search = ctk.CTkEntry(search_fr, placeholder_text="SKU...", justify="right")
        self.e_search.pack(side="right", padx=5, fill="x", expand=True)
        self.e_search.bind("<Return>", self.on_barcode_scan)
        
        self.prod_scroll = ctk.CTkScrollableFrame(p_frame, label_text="المنتجات")
        self.prod_scroll.pack(fill="both", expand=True)

        # --- Cart (Left) ---
        c_frame = ctk.CTkFrame(self, fg_color="#1A1A1A")
        c_frame.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
        
        ctk.CTkLabel(c_frame, text="الفاتورة الحالية", font=("Tajawal", 18, "bold")).pack(pady=10)
        
        self.cart_tree = setup_rtl_treeview(c_frame, ["total", "qty", "price", "name"], ["المجموع", "الكمية", "السعر", "الصنف"])
        self.cart_tree.pack(fill="both", expand=True, padx=5, pady=5)
        self.cart_tree.bind("<Double-1>", self.del_from_cart)
        
        self.lbl_total = ctk.CTkLabel(c_frame, text="0.00 SAR", font=("Arial", 26, "bold"), text_color="#E50914")
        self.lbl_total.pack(pady=10)
        
        ctk.CTkButton(c_frame, text="تأكيد البيع (F5)", command=self.checkout, fg_color="green", height=50).pack(fill="x", padx=10, pady=10)

        # State
        self.cart = []
        self.load_products()

    def on_barcode_scan(self, event):
        sku = self.e_search.get().strip()
        if not sku: return
        
        # Determine if exact match
        p = execute_query("SELECT * FROM products WHERE sku=?", (sku,), fetch_one=True)
        if p:
            self.add_to_cart(p)
            self.e_search.delete(0, 'end')
        else:
            # Maybe search by name?
            self.load_products(search=sku)

    def load_products(self, search=""):
        for w in self.prod_scroll.winfo_children(): w.destroy()
        
        q = "SELECT * FROM products WHERE stock > 0"
        params = ()
        if search:
            q += " AND (name LIKE ? OR sku LIKE ?)"
            params = (f"%{search}%", f"%{search}%")
            
        prods = execute_query(q, params, fetch_all=True)
        if not prods:
            return

        for p in prods:
            btn = ctk.CTkButton(self.prod_scroll, 
                                text=f"{p['name']}\n{p['price']} SAR",
                                width=120, height=80, fg_color="#333",
                                font=("Tajawal", 12),
                                command=lambda x=p: self.add_to_cart(x))
            btn.pack(side="right", padx=3, pady=3, fill="both")

    def add_to_cart(self, p):
        # Check stock in cart
        in_cart = sum(x['qty'] for x in self.cart if x['id']==p['id'])
        if in_cart + 1 > p['stock']:
            messagebox.showwarning("مخزون", "الكمية المطلوبة غير متوفرة")
            return
            
        found = False
        for x in self.cart:
            if x['id'] == p['id']:
                x['qty'] += 1
                found = True
                break
        
        if not found:
            self.cart.append({'id': p['id'], 'name': p['name'], 'price': p['price'], 'qty': 1})
            
        self.update_cart_ui()

    def del_from_cart(self, event):
        sel = self.cart_tree.selection()
        if sel:
            idx = self.cart_tree.index(sel[0])
            del self.cart[idx]
            self.update_cart_ui()

    def update_cart_ui(self):
        clear_tree(self.cart_tree)
        tot = 0
        for x in self.cart:
            sub = x['qty'] * x['price']
            tot += sub
            self.cart_tree.insert("", "end", values=(sub, x['qty'], x['price'], x['name']))
        self.lbl_total.configure(text=f"{tot:.2f} SAR")

    def checkout(self):
        if not self.cart: return
        
        tot = sum(x['qty']*x['price'] for x in self.cart)
        sid = execute_query("INSERT INTO sales (total_amount) VALUES (?)", (tot,), commit=True)
        
        for x in self.cart:
            execute_query("INSERT INTO sale_items (sale_id, product_id, quantity, unit_price) VALUES (?,?,?,?)",
                          (sid, x['id'], x['qty'], x['price']), commit=True)
            execute_query("UPDATE products SET stock = stock - ? WHERE id=?", (x['qty'], x['id']), commit=True)
            
        messagebox.showinfo("نجاح", "تمت عملية البيع")
        self.cart = []
        self.update_cart_ui()
        self.load_products()
