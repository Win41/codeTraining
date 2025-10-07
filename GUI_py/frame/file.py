import tkinter as tk
from tkinter import messagebox

def add_item():
    data = entry.get()
    if data.strip() == "":
        messagebox.showwarning("Cảnh báo", "Chưa nhập dữ liệu!")
        return
    listbox.insert(tk.END, data)
    entry.delete(0, tk.END)

def save_file():
    try:
        with open("data.txt", "w", encoding="utf-8") as f:
            for i in range(listbox.size()):
                f.write(listbox.get(i) + "\n")
        messagebox.showinfo("Thông báo", "Đã lưu dữ liệu vào file data.txt")
    except Exception as e:
        messagebox.showerror("Lỗi", str(e))

def open_file():
    listbox.delete(0, tk.END)  # Xóa dữ liệu cũ
    try:
        with open("data.txt", "r", encoding="utf-8") as f:
            for line in f:
                listbox.insert(tk.END, line.strip())
    except FileNotFoundError:
        messagebox.showwarning("Cảnh báo", "Chưa có file để mở!")

root = tk.Tk()
root.title("File Demo")
root.geometry("400x400")

entry = tk.Entry(root, width=30)
entry.pack(pady=5)

btn_add = tk.Button(root, text="Thêm", command=add_item)
btn_add.pack(pady=5)

listbox = tk.Listbox(root, width=40, height=10)
listbox.pack(pady=5)

btn_open = tk.Button(root, text="Mở file", bg="lightblue", command=open_file)
btn_open.pack(pady=5)

btn_save = tk.Button(root, text="Lưu file", bg="orange", command=save_file)
btn_save.pack(pady=5)

root.mainloop()
