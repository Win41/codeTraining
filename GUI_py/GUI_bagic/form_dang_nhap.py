from tkinter import *
from tkinter import messagebox

def login():
    username = entry_username.get()
    password = entry_password.get()

    if username == "admin" and password == "admin":
        messagebox.showinfo("Login", "Đăng nhập thành công")
    else:
        messagebox.showerror("Login", "Sai tên đăng nhập hoặc mật khẩu")

root = Tk()
root.title("Đăng nhập")
root.geometry("300x200")

label_username = Label(root, text="Tên đăng nhập:").grid(row=0, column=0, padx=10, pady=10)
entry_username = Entry(root,width=20)
entry_username.grid(row=0, column=1, padx=10, pady=10)

label_password = Label(root, text="Mật khẩu:").grid(row=1, column=0, padx=10, pady=10)

entry_password = Entry(root, show="*")
entry_password.grid(row=1, column=1, padx=10, pady=10)

button_login = Button(root, text="Đăng nhập", command=login).grid(row=2, column=0, columnspan=2, pady=10)

root.mainloop()