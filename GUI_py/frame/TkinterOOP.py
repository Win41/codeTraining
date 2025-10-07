import tkinter as tk
from tkinter import ttk, messagebox
import csv

FILENAME = "contacts.csv"

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Contact Manager - Treeview")
        self.geometry("550x400")

        # --- Form nhập liệu ---
        form = tk.Frame(self)
        form.pack(pady=5)

        tk.Label(form, text="Tên:").grid(row=0, column=0, padx=5, pady=2)
        tk.Label(form, text="SĐT:").grid(row=1, column=0, padx=5, pady=2)
        tk.Label(form, text="Email:").grid(row=2, column=0, padx=5, pady=2)

        self.entry_name = tk.Entry(form, width=30)
        self.entry_phone = tk.Entry(form, width=30)
        self.entry_email = tk.Entry(form, width=30)

        self.entry_name.grid(row=0, column=1, padx=5, pady=2)
        self.entry_phone.grid(row=1, column=1, padx=5, pady=2)
        self.entry_email.grid(row=2, column=1, padx=5, pady=2)

        # --- Nút chức năng ---
        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=5)

        tk.Button(btn_frame, text="Add", command=self.add_contact, bg="lightgreen").grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Delete", command=self.delete_contact, bg="red", fg="white").grid(row=0, column=1, padx=5)

        # --- Treeview hiển thị danh sách ---
        columns = ("name", "phone", "email")
        self.tree = ttk.Treeview(self, columns=columns, show="headings", height=10)
        self.tree.heading("name", text="Tên")
        self.tree.heading("phone", text="SĐT")
        self.tree.heading("email", text="Email")

        self.tree.column("name", width=150)
        self.tree.column("phone", width=120)
        self.tree.column("email", width=200)

        self.tree.pack(fill="both", expand=True, padx=10, pady=5)

        # --- Nút Load / Save ---
        file_frame = tk.Frame(self)
        file_frame.pack(pady=5)

        tk.Button(file_frame, text="Load", command=self.load_contacts, bg="lightblue").grid(row=0, column=0, padx=5)
        tk.Button(file_frame, text="Save", command=self.save_contacts, bg="orange").grid(row=0, column=1, padx=5)

    # --- Các hàm xử lý ---
    def add_contact(self):
        name = self.entry_name.get().strip()
        phone = self.entry_phone.get().strip()
        email = self.entry_email.get().strip()

        if not name or not phone or not email:
            messagebox.showwarning("Cảnh báo", "Vui lòng nhập đầy đủ thông tin!")
            return

        self.tree.insert("", tk.END, values=(name, phone, email))

        # Xóa ô nhập sau khi thêm
        self.entry_name.delete(0, tk.END)
        self.entry_phone.delete(0, tk.END)
        self.entry_email.delete(0, tk.END)

    def delete_contact(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Cảnh báo", "Chưa chọn dòng để xóa!")
            return
        for item in selected:
            self.tree.delete(item)

    def save_contacts(self):
        contacts = []
        for row in self.tree.get_children():
            contacts.append(self.tree.item(row)["values"])

        with open(FILENAME, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerows(contacts)

        messagebox.showinfo("Thông báo", "Đã lưu dữ liệu vào file!")

    def load_contacts(self):
        self.tree.delete(*self.tree.get_children())
        try:
            with open(FILENAME, "r", newline="", encoding="utf-8") as f:
                reader = csv.reader(f)
                for row in reader:
                    if row:
                        self.tree.insert("", tk.END, values=row)
        except FileNotFoundError:
            messagebox.showwarning("Cảnh báo", "Chưa có file dữ liệu!")

if __name__ == "__main__":
    app = App()
    app.mainloop()
