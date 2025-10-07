from tkinter import Tk ,ttk

root = Tk()
root.title("Combobox Demo")
root.geometry("300x200")

options = ["Option 1", "Option 2", "Option 3", "Option 4", "Option 5"]
combobox = ttk.Combobox(root, values=options)
combobox.current(0)
combobox.pack(padx=10, pady=10)

root.mainloop()