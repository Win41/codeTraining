import tkinter as tk

root = tk.Tk()
root.title("Listbox Demo")
root.geometry("300x200")

gender = tk.StringVar()
gender.set("male")

radio_button1 = tk.Radiobutton(root, text="Male", variable=gender, value="male")
radio_button1.pack()

radio_button2 = tk.Radiobutton(root, text="Female", variable=gender, value="female")
radio_button2.pack()

radio_button3 = tk.Radiobutton(root, text="Other", variable=gender, value="other")
radio_button3.pack()

root.mainloop()