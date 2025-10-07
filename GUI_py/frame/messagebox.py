import tkinter as tk
from tkinter import messagebox

def on_exit():
    confirm = messagebox.askyesno("Exit", "Are you sure you want to exit?")
    if confirm:
        root.destroy()

def on_save():
    messagebox.showinfo("Save", "Data saved successfully!") 

def on_warning():
    messagebox.showwarning("Warning", "Warning message")
root = tk.Tk()
root.title("Messagebox Demo")
root.geometry("300x200")

btn_save = tk.Button(root, text="Save", command=on_save, bg="green", fg="white")
btn_save.pack(pady=10)

btn_warning = tk.Button(root, text="Warning", command=on_warning, bg="yellow", fg="black")
btn_warning.pack(pady=10)

btn_exit = tk.Button(root, text="Exit", command=on_exit, bg="red", fg="white")
btn_exit.pack(pady=10)

root.mainloop()