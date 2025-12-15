import customtkinter as ctk
from utils.theme import *
import sqlite3

class POSFrame(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, fg_color=COLOR_BLACK, **kwargs)

        self.cart = [] # (id, name, price, qty)

        # Layout: Left = Cart, Right = Products (Since RTL)
        self.grid_columnconfigure(0, weight=1) # Products
        self.grid_columnconfigure(1, weight=1) # Cart
        
        # Products Area (Left on screen, but col 0)
        self.products_frame = ctk.CTkScrollableFrame(self, label_text="المنتجات", label_font=(FONT_FAMILY, 20))
        self.products_frame.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
        
        # Cart Area (Right on screen, but col 1... wait, RTL usually means flow is right to left, but grid cols are 0->1 left->right)
        # So for RTL visually: Products on Right (col 1), Cart on Left (col 0)?
        # Let's put Products on Right (col 1) and Cart on Left (col 0)
        
        self.cart_frame = ctk.CTkFrame(self, fg_color=COLOR_DARK)
        self.cart_frame.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
        
        self.products_frame.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)

        # Cart UI
        ctk.CTkLabel(self.cart_frame, text="سلة المشتريات", font=(FONT_FAMILY, 22, "bold")).pack(pady=10)
        
        self.cart_list = ctk.CTkScrollableFrame(self.cart_frame, fg_color="transparent")
        self.cart_list.pack(fill="both", expand=True)
        
        self.lbl_total = ctk.CTkLabel(self.cart_frame, text="الإجمالي: 0.0 SAR", text_color=COLOR_RED, font=(FONT_FAMILY, 20))
        self.lbl_total.pack(pady=10)
        
        self.btn_pay = ctk.CTkButton(self.cart_frame, text="الدفع وحفظ الفاتورة", fg_color="green", command=self.checkout)
        self.btn_pay.pack(pady=20, fill="x", padx=20)

        self.load_products()

    def load_products(self):
        db = sqlite3.connect("database/gym.db")
        db.row_factory = sqlite3.Row
        products = db.execute("SELECT * FROM products").fetchall()
        db.close()

        for p in products:
            card = ctk.CTkButton(self.products_frame, 
                                 text=f"{p['name']}\n{p['price']} SAR",
                                 width=150, height=100,
                                 fg_color=COLOR_DARK, hover_color=COLOR_RED,
                                 font=(FONT_FAMILY, 14, "bold"),
                                 command=lambda x=p: self.add_to_cart(x))
            card.pack(float="left", padx=5, pady=5) # Simple pack

    def add_to_cart(self, product):
        # check if in cart
        found = False
        for i, item in enumerate(self.cart):
            if item['id'] == product['id']:
                self.cart[i]['qty'] += 1
                found = True
                break
        
        if not found:
            self.cart.append({'id': product['id'], 'name': product['name'], 'price': product['price'], 'qty': 1})
        
        self.update_cart_ui()

    def update_cart_ui(self):
        for w in self.cart_list.winfo_children(): w.destroy()
        
        total = 0
        for item in self.cart:
            row_total = item['price'] * item['qty']
            total += row_total
            
            f = ctk.CTkFrame(self.cart_list, fg_color="#333")
            f.pack(fill="x", pady=2)
            ctk.CTkLabel(f, text=f"{item['name']} x{item['qty']} ({row_total})").pack(side="right", padx=10)

        self.lbl_total.configure(text=f"الإجمالي: {total} SAR")

    def checkout(self):
        if not self.cart: return
        
        total = sum(i['price'] * i['qty'] for i in self.cart)
        
        db = sqlite3.connect("database/gym.db")
        cur = db.cursor()
        
        cur.execute("INSERT INTO sales (total_amount) VALUES (?)", (total,))
        sale_id = cur.lastrowid
        
        for item in self.cart:
            cur.execute("INSERT INTO sale_items (sale_id, product_id, quantity, price_at_sale) VALUES (?, ?, ?, ?)",
                        (sale_id, item['id'], item['qty'], item['price']))
            
            # Decrease stock
            cur.execute("UPDATE products SET stock = stock - ? WHERE id = ?", (item['qty'], item['id']))
            
        db.commit()
        db.close()
        
        self.cart = []
        self.update_cart_ui()
        print("Sale Confirmed")
