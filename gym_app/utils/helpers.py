import customtkinter as ctk
from tkinter import ttk
import qrcode
from PIL import Image, ImageTk

# --- RTL Treeview Helpers ---
def setup_rtl_treeview(parent, columns, headers):
    scroll_y = ttk.Scrollbar(parent, orient="vertical")
    
    style = ttk.Style()
    style.configure("Treeview", font=('Tajawal', 12), rowheight=30)
    style.configure("Treeview.Heading", font=('Tajawal', 13, "bold"))
    
    tree = ttk.Treeview(parent, columns=columns, show='headings', yscrollcommand=scroll_y.set)
    scroll_y.config(command=tree.yview)
    scroll_y.pack(side="left", fill="y") 
    tree.pack(side="right", fill="both", expand=True) 

    for col, head in zip(columns, headers):
        tree.heading(col, text=head, anchor="e") 
        tree.column(col, anchor="e", width=150) 

    return tree

def clear_tree(tree):
    for item in tree.get_children():
        tree.delete(item)

# --- QR Code Helpers ---
def generate_qr_image(data):
    qr = qrcode.QRCode(version=1, box_size=10, border=2)
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    return img

def get_tk_image(pil_image, size=(100, 100)):
    pil_image = pil_image.resize(size, Image.LANCZOS)
    return ImageTk.PhotoImage(pil_image)
