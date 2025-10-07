import tkinter as tk
import math

root = tk.Tk()
root.title("Cờ VIỆT NAM 🇻🇳")

canvas_width = 500
canvas_height = 400
canvas = tk.Canvas(root, width=canvas_width, height=canvas_height, bg="skyblue")
canvas.pack()

# --- Kích thước cờ (nhỏ hơn khung, nằm giữa) ---
flag_width = 300
flag_height = 200
flag_x0 = (canvas_width - flag_width) / 2
flag_y0 = (canvas_height - flag_height) / 2
flag_x1 = flag_x0 + flag_width
flag_y1 = flag_y0 + flag_height

# --- Vẽ nền đỏ ---
rect = canvas.create_rectangle(flag_x0, flag_y0, flag_x1, flag_y1, fill="red", outline="red")

# --- Vẽ ngôi sao vàng ---
def star_points(cx, cy, outer_radius, inner_radius):
    pts = []
    for i in range(10):
        angle = math.radians(i * 36 - 90)
        r = outer_radius if i % 2 == 0 else inner_radius
        x = cx + r * math.cos(angle)
        y = cy + r * math.sin(angle)
        pts.extend([x, y])
    return pts

# Tâm ngôi sao nằm giữa lá cờ
center_x = (flag_x0 + flag_x1) / 2
center_y = (flag_y0 + flag_y1) / 2
outer_r = 40
inner_r = outer_r * 0.4

star = canvas.create_polygon(star_points(center_x, center_y, outer_r, inner_r),
                            fill="yellow", outline="yellow")

# --- Viết chữ ---
text = canvas.create_text(canvas_width / 2, flag_y1 + 25,
                          text="Cờ VIỆT NAM",
                          fill="white",
                          font=("Arial", 18, "bold"))

# --- Animation bay phấp phới ---
offset = 0
def animate():
    global offset
    offset += 0.2
    amplitude = 5  # độ cao sóng (biên độ)
    wavelength = 40  # độ rộng sóng

    # Di chuyển từng điểm của lá cờ như đang gợn sóng
    coords = []
    steps = 50
    for i in range(steps + 1):
        x = flag_x0 + i * (flag_width / steps)
        y = flag_y0 + math.sin((i / wavelength + offset)) * amplitude
        coords.extend([x, y])

    # Xóa lá cờ cũ
    canvas.coords(rect, flag_x0, flag_y0, flag_x1, flag_y1)
    # Dịch chuyển sao lên xuống nhẹ (giả lập gió)
    dy = math.sin(offset) * 2
    star_coords = star_points(center_x, center_y + dy, outer_r, inner_r)
    canvas.coords(star, star_coords)

    # Lặp lại animation
    root.after(30, animate)

animate()

root.mainloop()
