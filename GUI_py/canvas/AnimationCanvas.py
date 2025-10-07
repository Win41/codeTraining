import tkinter as  tk

root = tk.Tk()
root.title("canvas")
canvas = tk.Canvas(root, width=400, height=400, bg="white")
canvas.pack()

x, y = 50, 50
dx, dy = 2, 2

circle = canvas.create_oval(x, y, x+20, y+20, fill="blue")

def move():
    global  dx, dy
    canvas.move(circle, dx, dy)
    pos = canvas.coords(circle)
    if pos[2] >= 400 or pos[0] <= 0:
        dx *= -1 
    if pos[3] >= 400 or pos[1] <= 0:
        dy *= -1
    root.after(20, move)

move()
root.mainloop()