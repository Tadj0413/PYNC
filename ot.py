import json
import os
import tkinter as tk
from tkinter import messagebox

JSON_FILE = "contacts.json"

# ====== HÀM XỬ LÝ DỮ LIỆU ======
def load_contacts():
    if os.path.exists(JSON_FILE):
        with open(JSON_FILE, 'r', encoding='utf-8') as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []
    return []

def save_contacts():
    with open(JSON_FILE, 'w', encoding='utf-8') as f:
        json.dump(contacts, f, indent=4, ensure_ascii=False)
    messagebox.showinfo("Lưu trữ", "Đã lưu dữ liệu vào file JSON.")

def refresh_listbox():
    """Cập nhật danh sách hiển thị"""
    listbox_name.delete(0, tk.END)
    for c in contacts:
        listbox_name.insert(tk.END, f"{c['name']} - {c['phone']} - {c['email']}")

def clear_entries():
    name.set("")
    phone.set("")
    email.set("")

# ====== CHỨC NĂNG: THÊM ======
def add_contact():
    n = name.get().strip()
    p = phone.get().strip()
    e = email.get().strip()

    if not n or not p:
        messagebox.showerror("Lỗi", "Họ tên và số điện thoại không được để trống!")
        return
    if not p.isdigit():
        messagebox.showerror("Lỗi", "Số điện thoại chỉ được chứa chữ số!")
        return

    contacts.append({"name": n, "phone": p, "email": e})
    refresh_listbox()
    clear_entries()
    messagebox.showinfo("Thành công", f"Đã thêm liên hệ '{n}' thành công!")

# ====== CHỨC NĂNG: CHỌN LIÊN HỆ ======
def on_select(event):
    try:
        index = listbox_name.curselection()[0]
        selected = contacts[index]
        name.set(selected["name"])
        phone.set(selected["phone"])
        email.set(selected["email"])
    except IndexError:
        pass

# ====== CHỨC NĂNG: CẬP NHẬT ======
def update_contact():
    try:
        index = listbox_name.curselection()[0]
    except IndexError:
        messagebox.showwarning("Chú ý", "Vui lòng chọn một liên hệ để cập nhật!")
        return

    n = name.get().strip()
    p = phone.get().strip()
    e = email.get().strip()

    if not n or not p:
        messagebox.showerror("Lỗi", "Họ tên và số điện thoại không được để trống!")
        return
    if not p.isdigit():
        messagebox.showerror("Lỗi", "Số điện thoại chỉ được chứa chữ số!")
        return

    contacts[index] = {"name": n, "phone": p, "email": e}
    refresh_listbox()
    clear_entries()
    messagebox.showinfo("Thành công", f"Đã cập nhật liên hệ '{n}' thành công!")

# ====== CHỨC NĂNG: XÓA ======
def delete_contact():
    try:
        index = listbox_name.curselection()[0]
        selected = contacts[index]
    except IndexError:
        messagebox.showwarning("Chú ý", "Vui lòng chọn một liên hệ để xóa!")
        return

    confirm = messagebox.askyesno("Xóa liên hệ", f"Bạn có chắc muốn xóa '{selected['name']}' không?")
    if confirm:
        del contacts[index]
        refresh_listbox()
        clear_entries()
        messagebox.showinfo("Thành công", "Đã xóa liên hệ thành công!")

# ====== GIAO DIỆN CHÍNH ======
root = tk.Tk()
root.title("Ứng Dụng Quản Lý Danh Bạ")
root.geometry('520x520')

contacts = load_contacts()

name = tk.StringVar()
phone = tk.StringVar()
email = tk.StringVar()

# --- Khung nhập ---
frame_input = tk.Frame(root)
frame_input.grid(row=0, padx=50, pady=5)

tk.Label(frame_input, text="Họ tên: ").grid(row=0, column=0, pady=5, sticky='e')
tk.Entry(frame_input, width=30, textvariable=name).grid(row=0, column=1)

tk.Label(frame_input, text="Số điện thoại: ").grid(row=1, column=0, pady=5, sticky='e')
tk.Entry(frame_input, width=30, textvariable=phone).grid(row=1, column=1)

tk.Label(frame_input, text="Email: ").grid(row=2, column=0, pady=5, sticky='e')
tk.Entry(frame_input, width=30, textvariable=email).grid(row=2, column=1)

# --- Khung nút ---
frame_btn = tk.Frame(root)
frame_btn.grid(row=1, column=0, columnspan=2, pady=10)

tk.Button(frame_btn, text="Thêm", width=10, command=add_contact).pack(side=tk.LEFT, padx=15)
tk.Button(frame_btn, text="Cập nhật", width=10, command=update_contact).pack(side=tk.LEFT, padx=15)
tk.Button(frame_btn, text="Xóa", width=10, command=delete_contact).pack(side=tk.LEFT, padx=15)
tk.Button(frame_btn, text="Lưu", width=10, command=save_contacts).pack(side=tk.LEFT, padx=15)

# --- Danh sách liên hệ ---
frame_list = tk.Frame(root)
frame_list.grid(row=2, column=0, sticky='w', padx=18)

tk.Label(frame_list, text="Danh sách liên hệ:").pack(side=tk.LEFT)
listbox_name = tk.Listbox(width=75, height=15)
listbox_name.grid(row=3, padx=20, pady=5)

# --- Gắn sự kiện ---
listbox_name.bind("<Double-Button-1>", on_select)

# --- Hiển thị danh sách ban đầu ---
refresh_listbox()

root.mainloop()
