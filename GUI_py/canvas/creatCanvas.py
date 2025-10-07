import tkinter as tk

root = tk.Tk()
root.title("canvas")
canvas = tk.Canvas(root, width=400, height=400, bg="white")
canvas.pack()

canvas.create_line(50, 50, 400, 200, fill="blue", width=3)
canvas.create_rectangle(50, 80, 200, 150, fill="red", outline="black")
canvas.create_oval(100, 180, 180, 260, fill="green", outline="black")
canvas.create_text(150, 280, text="Hello World", fill="red", font=("Arial", 14))
root.mainloop()