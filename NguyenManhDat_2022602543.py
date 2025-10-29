import json
import os
import tkinter as tk
from tkinter import messagebox


class ContactBookApp(tk.Tk):
    """Ứng dụng quản lý danh bạ sử dụng Tkinter và OOP."""

    JSON_FILE = "contacts.json"

    def __init__(self):
        super().__init__()
        self.title("Ứng Dụng Quản Lý Danh Bạ (OOP)")
        self.geometry('520x520')

        # 1. Thuộc tính Dữ liệu
        self.contacts = self._load_contacts()

        # 2. Thuộc tính Tkinter Variables
        self.name = tk.StringVar()
        self.phone = tk.StringVar()
        self.email = tk.StringVar()

        # 3. Khởi tạo Giao diện
        self._create_widgets()

        # 4. Hiển thị danh sách ban đầu
        self._refresh_listbox()

        # 5. Bắt đầu vòng lặp chính
        self.mainloop()

    # --- HÀM XỬ LÝ DỮ LIỆU (Private methods) ---
    def _load_contacts(self):
        """Tải danh bạ từ file JSON."""
        if os.path.exists(self.JSON_FILE):
            with open(self.JSON_FILE, 'r', encoding='utf-8') as f:
                try:
                    return json.load(f)
                except json.JSONDecodeError:
                    return []
        return []

    def _save_contacts(self):
        """Lưu danh bạ vào file JSON."""
        with open(self.JSON_FILE, 'w', encoding='utf-8') as f:
            json.dump(self.contacts, f, indent=4, ensure_ascii=False)
        messagebox.showinfo("Lưu trữ", "Đã lưu dữ liệu vào file JSON.")

    def _refresh_listbox(self):
        """Cập nhật danh sách hiển thị trong Listbox."""
        self.listbox_name.delete(0, tk.END)
        for c in self.contacts:
            self.listbox_name.insert(tk.END, f"{c['name']} - {c['phone']} - {c['email']}")

    def _clear_entries(self):
        """Xóa nội dung trong các ô nhập liệu."""
        self.name.set("")
        self.phone.set("")
        self.email.set("")

    # --- CÁC CHỨC NĂNG (Public methods/Command callbacks) ---
    def add_contact(self):
        """Thêm một liên hệ mới."""
        n = self.name.get().strip()
        p = self.phone.get().strip()
        e = self.email.get().strip()

        if not n or not p:
            messagebox.showerror("Lỗi", "Họ tên và số điện thoại không được để trống!")
            return
        if not p.isdigit():
            messagebox.showerror("Lỗi", "Số điện thoại chỉ được chứa chữ số!")
            return

        self.contacts.append({"name": n, "phone": p, "email": e})
        self._refresh_listbox()
        self._clear_entries()
        messagebox.showinfo("Thành công", f"Đã thêm liên hệ '{n}' thành công!")

    def on_select(self, event):
        """Sự kiện khi chọn một mục trong Listbox."""
        try:
            index = self.listbox_name.curselection()[0]
            selected = self.contacts[index]
            self.name.set(selected["name"])
            self.phone.set(selected["phone"])
            self.email.set(selected["email"])
        except IndexError:
            pass

    def update_contact(self):
        """Cập nhật liên hệ đã chọn."""
        try:
            index = self.listbox_name.curselection()[0]
        except IndexError:
            messagebox.showwarning("Chú ý", "Vui lòng chọn một liên hệ để cập nhật!")
            return

        n = self.name.get().strip()
        p = self.phone.get().strip()
        e = self.email.get().strip()

        if not n or not p:
            messagebox.showerror("Lỗi", "Họ tên và số điện thoại không được để trống!")
            return
        if not p.isdigit():
            messagebox.showerror("Lỗi", "Số điện thoại chỉ được chứa chữ số!")
            return

        self.contacts[index] = {"name": n, "phone": p, "email": e}
        self._refresh_listbox()
        self._clear_entries()
        messagebox.showinfo("Thành công", f"Đã cập nhật liên hệ '{n}' thành công!")

    def delete_contact(self):
        """Xóa liên hệ đã chọn."""
        try:
            index = self.listbox_name.curselection()[0]
            selected = self.contacts[index]
        except IndexError:
            messagebox.showwarning("Chú ý", "Vui lòng chọn một liên hệ để xóa!")
            return

        confirm = messagebox.askyesno("Xóa liên hệ", f"Bạn có chắc muốn xóa '{selected['name']}' không?")
        if confirm:
            del self.contacts[index]
            self._refresh_listbox()
            self._clear_entries()
            messagebox.showinfo("Thành công", "Đã xóa liên hệ thành công!")

    # --- XÂY DỰNG GIAO DIỆN ---
    def _create_widgets(self):
        """Xây dựng và bố trí tất cả các widget Tkinter."""

        # --- Khung nhập ---
        frame_input = tk.Frame(self)
        frame_input.grid(row=0, padx=50, pady=5)

        tk.Label(frame_input, text="Họ tên: ").grid(row=0, column=0, pady=5, sticky='e')
        tk.Entry(frame_input, width=30, textvariable=self.name).grid(row=0, column=1)

        tk.Label(frame_input, text="Số điện thoại: ").grid(row=1, column=0, pady=5, sticky='e')
        tk.Entry(frame_input, width=30, textvariable=self.phone).grid(row=1, column=1)

        tk.Label(frame_input, text="Email: ").grid(row=2, column=0, pady=5, sticky='e')
        tk.Entry(frame_input, width=30, textvariable=self.email).grid(row=2, column=1)

        # --- Khung nút ---
        frame_btn = tk.Frame(self)
        frame_btn.grid(row=1, column=0, columnspan=2, pady=10)

        # Gán command là các phương thức của đối tượng `self`
        tk.Button(frame_btn, text="Thêm", width=10, command=self.add_contact).pack(side=tk.LEFT, padx=15)
        tk.Button(frame_btn, text="Cập nhật", width=10, command=self.update_contact).pack(side=tk.LEFT, padx=15)
        tk.Button(frame_btn, text="Xóa", width=10, command=self.delete_contact).pack(side=tk.LEFT, padx=15)
        tk.Button(frame_btn, text="Lưu", width=10, command=self._save_contacts).pack(side=tk.LEFT, padx=15)

        # --- Danh sách liên hệ ---
        frame_list = tk.Frame(self)
        frame_list.grid(row=2, column=0, sticky='w', padx=18)

        tk.Label(frame_list, text="Danh sách liên hệ:").pack(side=tk.LEFT)

        # Lưu Listbox vào thuộc tính `self.listbox_name` để các phương thức khác có thể truy cập
        self.listbox_name = tk.Listbox(width=75, height=15)
        self.listbox_name.grid(row=3, padx=20, pady=5)

        # --- Gắn sự kiện ---
        self.listbox_name.bind("<Double-Button-1>", self.on_select)


# Khởi tạo và chạy ứng dụng
if __name__ == "__main__":
    app = ContactBookApp()