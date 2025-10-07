from tkinter import *

root = Tk()
root.title("place() demo")
root.geometry("300x200")

Label(root, text="Xin chào", bg="yellow").place(x=50, y=50)
Button(root, text="Bấm tôi").place(x=120, y=100)

root.mainloop()
