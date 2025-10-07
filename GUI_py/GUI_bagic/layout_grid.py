from tkinter import *

root = Tk()
root.title("grid() demo")

Label(root, text="Tên:").grid(row=0, column=0, padx=5, pady=5)
Entry(root).grid(row=0, column=1, padx=5, pady=5)

Label(root, text="Mật khẩu:").grid(row=1, column=0, padx=5, pady=5)
Entry(root, show="*").grid(row=1, column=1, padx=5, pady=5)

Button(root, text="Đăng nhập").grid(row=2, column=0, columnspan=2, pady=10)

root.mainloop()
