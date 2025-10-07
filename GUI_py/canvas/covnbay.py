import tkinter as tk, math

root = tk.Tk()
root.title("Cờ Việt Nam bay phấp phới 🇻🇳")

w, h = 500, 300
canvas = tk.Canvas(root, width=w, height=h, bg="skyblue")
canvas.pack()

# cờ nhỏ nằm giữa
flag_w, flag_h = 350, 230
flag_x0 = (w - flag_w)//2
flag_y0 = (h - flag_h)//2

# số cột lượn sóng
cols = 30
dx = flag_w / cols

# tạo dải đỏ
rects = []
for i in range(cols):
    x0 = flag_x0 + i*dx
    x1 = x0 + dx + 1
    r = canvas.create_rectangle(x0, flag_y0, x1, flag_y0+flag_h, fill="red", width=0)
    rects.append(r)

# ngôi sao vàng ở trung tâm
def star_points(cx, cy, R, r):
    pts=[]
    for i in range(10):
        ang=math.radians(i*36-90)
        rad=R if i%2==0 else r
        pts.extend([cx+rad*math.cos(ang), cy+rad*math.sin(ang)])
    return pts

star = canvas.create_polygon(
    star_points(w/2, h/2, 40, 16), fill="yellow", outline="yellow"
)

canvas.create_text(w/2, flag_y0+flag_h+25, text="Cờ VIỆT NAM",
                   font=("Arial", 18, "bold"), fill="white")

# animation
offset = 0
def animate():
    global offset
    offset += 0.25
    for i, r in enumerate(rects):
        dy = math.sin(offset + i*0.5) * 10
        canvas.move(r, 0, dy - canvas.coords(r)[1] + flag_y0)
    canvas.coords(star, star_points(w/2, h/2 + math.sin(offset)*4, 40, 16))
    root.after(50, animate)

animate()
root.mainloop()
