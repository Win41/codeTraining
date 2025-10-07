import tkinter as tk

root = tk.Tk()
root.title("Checkbutton Demo")
root.geometry("300x200")

# var1 = tk.BooleanVar()
# var2 = tk.BooleanVar()
var1 = tk.IntVar()
var2 = tk.IntVar()

checkbutton1 = tk.Checkbutton(root, text="Option 1", variable=var1)
checkbutton1.pack()

checkbutton2 = tk.Checkbutton(root, text="Option 2", variable=var2)
checkbutton2.pack()

root.mainloop()