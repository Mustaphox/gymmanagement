import customtkinter as ctk
from tkinter import messagebox
from database import execute_query
from utils.helpers import setup_rtl_treeview, clear_tree

class POSProductsFrame(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, fg_color="transparent", **kwargs)
        
        # --- Top Form (Add/Edit) ---
        form = ctk.CTkFrame(self, fg_color="#1A1A1A")
        form.pack(fill="x", padx=10, pady=10)
        
        # Right-to-Left Layout
        self.e_sku = ctk.CTkEntry(form, placeholder_text="SKU / Barcode", justify="right", width=120)
        self.e_sku.pack(side="right", padx=5, pady=10)
        
        self.e_name = ctk.CTkEntry(form, placeholder_text="اسم المنتج", justify="right", width=200)
        self.e_name.pack(side="right", padx=5, pady=10)
        
        self.e_price = ctk.CTkEntry(form, placeholder_text="السعر (بيع)", justify="right", width=80)
        self.e_price.pack(side="right", padx=5, pady=10)
        
        self.e_cost = ctk.CTkEntry(form, placeholder_text="التكلفة (شراء)", justify="right", width=80)
        self.e_cost.pack(side="right", padx=5, pady=10)
        
        self.e_stock = ctk.CTkEntry(form, placeholder_text="المخزون", justify="right", width=80)
        self.e_stock.pack(side="right", padx=5, pady=10)
        
        self.e_low = ctk.CTkEntry(form, placeholder_text="تنبيه المخزون", justify="right", width=80)
        self.e_low.pack(side="right", padx=5, pady=10)
        self.e_low.insert(0, "5")

        ctk.CTkButton(form, text="حفظ المنتج", command=self.save_product, fg_color="#E50914").pack(side="right", padx=20)
        ctk.CTkButton(form, text="مسح الحقول", command=self.clear_form, fg_color="#444").pack(side="right", padx=5)

        # --- Search ---
        search_fr = ctk.CTkFrame(self, fg_color="transparent")
        search_fr.pack(fill="x", padx=10)
        
        self.search_var = ctk.StringVar()
        self.search_var.trace("w", self.load_data)
        ctk.CTkEntry(search_fr, textvariable=self.search_var, placeholder_text="بحث عن منتج...", justify="right").pack(side="right", padx=5)

        # --- Table ---
        # Columns: LowStock?, SKU, Stock, Cost, Price, Name, ID
        cols = ["low", "sku", "stock", "cost", "price", "name", "id"]
        headers = ["الحالة", "SKU", "المخزون", "التكلفة", "السعر", "الاسم", "ID"]
        
        self.tree = setup_rtl_treeview(self, cols, headers)
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)
        
        ctk.CTkButton(self, text="حذف المحدد", fg_color="red", command=self.delete_product).pack(pady=5)
        
        self.tree.bind("<Double-1>", self.on_edit)
        self.load_data()

    def save_product(self):
        sku = self.e_sku.get().strip()
        name = self.e_name.get().strip()
        try:
            price = float(self.e_price.get())
            cost = float(self.e_cost.get() or 0)
            stock = int(self.e_stock.get())
            low = int(self.e_low.get())
        except ValueError:
            messagebox.showerror("خطأ", "تأكد من إدخال أرقام صحيحة للسعر والمخزون")
            return

        if not name or not sku:
            messagebox.showerror("خطأ", "الاسم و SKU مطلوبان")
            return

        # Check update or insert (Naive check: try insert, if fail catch unique error or just use SKU as key)
        # For full CRUD with edit, we should store ID in hidden field or use SKU.
        # Let's try INSERT OR REPLACE logic or check ID?
        # Simplified: Check if SKU exists
        exist = execute_query("SELECT id FROM products WHERE sku=?", (sku,), fetch_one=True)
        
        if exist:
            if messagebox.askyesno("تحديث", "المنتج موجود بالفعل. هل تريد تحديث بياناته؟"):
                execute_query("""UPDATE products SET name=?, price=?, cost_price=?, stock=?, low_stock_limit=? 
                                 WHERE sku=?""", (name, price, cost, stock, low, sku), commit=True)
                messagebox.showinfo("تم", "تم تحديث المنتج")
        else:
            execute_query("""INSERT INTO products (sku, name, price, cost_price, stock, low_stock_limit)
                             VALUES (?,?,?,?,?,?)""", (sku, name, price, cost, stock, low), commit=True)
            messagebox.showinfo("تم", "تم إضافة المنتج")
        
        self.clear_form()
        self.load_data()

    def load_data(self, *args):
        clear_tree(self.tree)
        s = f"%{self.search_var.get()}%"
        rows = execute_query("SELECT * FROM products WHERE name LIKE ? OR sku LIKE ?", (s,s), fetch_all=True)
        
        if not rows:
            return
        
        for r in rows:
            low_alert = "⚠️" if r['stock'] <= (r['low_stock_limit'] or 5) else "✅"
            self.tree.insert("", "end", values=(low_alert, r['sku'], r['stock'], r['cost_price'], 
                                                r['price'], r['name'], r['id']))

    def on_edit(self, event):
        sel = self.tree.selection()
        if not sel: return
        vals = self.tree.item(sel[0])['values']
        # vals: low, sku, stock, cost, price, name, id
        self.clear_form()
        self.e_sku.insert(0, vals[1])
        self.e_stock.insert(0, vals[2])
        self.e_cost.insert(0, vals[3])
        self.e_price.insert(0, vals[4])
        self.e_name.insert(0, vals[5])

    def delete_product(self):
        sel = self.tree.selection()
        if not sel: return
        if messagebox.askyesno("حذف", "حذف المنتج المحدد؟"):
            sku = self.tree.item(sel[0])['values'][1]
            execute_query("DELETE FROM products WHERE sku=?", (str(sku),), commit=True)
            self.load_data()

    def clear_form(self):
        self.e_sku.delete(0, 'end')
        self.e_name.delete(0, 'end')
        self.e_price.delete(0, 'end')
        self.e_cost.delete(0, 'end')
        self.e_stock.delete(0, 'end')
        self.e_low.delete(0, 'end')
        self.e_low.insert(0, "5")
