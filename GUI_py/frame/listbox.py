import tkinter as tk

root = tk.Tk()
root.title("Listbox Demo")
root.geometry("300x200")

lb = tk.Listbox(root, selectmode= "single", height=5) # single, multiple
items = ["Item 1", "Item 2", "Item 3", "Item 4", "Item 5"]
for item in items:
    lb.insert(tk.END, item)
lb.pack()
root.mainloop()