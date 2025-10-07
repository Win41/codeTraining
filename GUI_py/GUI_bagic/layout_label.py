from tkinter import *

root = Tk()
root.title("My first GUI Program")

Label(root, text="Top", bg="lightblue").pack(side="top", fill="x")
Label(root, text="Bottom", bg="lightgreen").pack(side="bottom", fill="x")
Label(root, text="Left", bg="pink").pack(side="left", fill="y")
Label(root, text="Right", bg="orange").pack(side="right", fill="y")


root.mainloop()