from tkinter import *
from tkinter import messagebox

def new_file():
    print("new file")
    messagebox.showinfo("New","Tạo file mới")

def open_file():
    print("open file")
    messagebox.showinfo("Open","Mô file")

def exit_app():
    print("exit app")
    root.quit

def copy_text():
    print("copy text")
    messagebox.showinfo("Copy","Sao chep")
def paste_text():
    print("paste text")
    messagebox.showinfo("Paste","Danh cho")

def about():
    print("about")
    messagebox.showinfo("About","Gioi thieu")


root = Tk()
root.title("Menu Demo")
root.geometry("300x200")

menubar = Menu(root)
root.config(menu=menubar)

file_menu = Menu(menubar, tearoff=0)
file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=exit_app)
menubar.add_cascade(label="File", menu=file_menu)

edit_menu = Menu(menubar, tearoff=0)
edit_menu.add_command(label="Copy", command=copy_text)
edit_menu.add_command(label="Paste", command=paste_text)
menubar.add_cascade(label="Edit", menu=edit_menu)

help_menu = Menu(menubar, tearoff=0)
help_menu.add_command(label="About", command=about)
menubar.add_cascade(label="Help", menu=help_menu)

root.mainloop()