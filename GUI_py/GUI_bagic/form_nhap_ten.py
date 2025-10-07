from tkinter import *

def submit_action():
    name = entry.get()
    label_result.config(text="Xin chào, " + name)

root = Tk()
root.title("Form với grid")

label = Label(root,text="nhap ten:")
label.grid(row=0, column=0, padx=10, pady=10)

entry = Entry(root, width=20)
entry.grid(row=0, column=1, padx=10, pady=10)

button = Button(root, text="gửi", command= submit_action)
button.grid(row=1, column=0, columnspan=2,  pady=10)

label_result = Label(root, text="")
label_result.grid(row=2, column=0, columnspan=2, pady=10)

root.mainloop()