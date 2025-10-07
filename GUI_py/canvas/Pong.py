import tkinter as tk
import random

root = tk.Tk()
root.title("Pong")

WIDTH = 400
HEIGHT = 400
canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="black")
canvas.pack()

paddle_w = 10
paddle_h = 80
paddle_speed = 20
paddle_left = canvas.create_rectangle(30, HEIGHT/2 - paddle_h/2,30 + paddle_w, HEIGHT/2 + paddle_h/2, fill="white")
paddle_right = canvas.create_rectangle(WIDTH - 40 - paddle_w, HEIGHT/2 - paddle_h/2, WIDTH - 40 + paddle_w, HEIGHT/2 + paddle_h/2, fill="white")

ball_size = 20
ball = canvas.create_oval(WIDTH/2 - ball_size/2, HEIGHT/2 - ball_size/2, WIDTH/2 + ball_size/2, HEIGHT/2 + ball_size/2, fill="yellow")
ball_dx = random.choice([-4,4])
ball_dy = random.choice([-3,3])

def move_up_left(event):
    canvas.move(paddle_left, 0, -paddle_speed)
def move_down_left(event):
    canvas.move(paddle_left, 0, paddle_speed)
def move_up_right(event):
    canvas.move(paddle_right, 0, -paddle_speed)    
def move_down_right(event):
    canvas.move(paddle_right, 0, paddle_speed)

root.bind("<w>", move_up_left)
root.bind("<s>", move_down_left)
root.bind("<Up>", move_up_right)
root.bind("<Down>", move_down_right)

def move_ball():
    global ball_dx, ball_dy
    canvas.move(ball, ball_dx, ball_dy)
    x1, y1, x2, y2 = canvas.coords(ball)
    
    if y1 <=0 or y2 >= HEIGHT:
        ball_dy = - ball_dy
    if x1<= 40 and y2 >= canvas.coords(paddle_left)[1] and y1 <= canvas.coords(paddle_left)[3]:
        ball_dx = -ball_dx
    if x2 >= WIDTH - 40 and y2 >= canvas.coords(paddle_right)[1] and y1 <= canvas.coords(paddle_right)[3]:
        ball_dx = -ball_dx
    if x1 <= 0 or x2 >= WIDTH:
        canvas.coords(ball, WIDTH/2 - ball_size/2, HEIGHT/2 - ball_size/2, WIDTH/2 + ball_size/2, HEIGHT/2 + ball_size/2)
        ball_dx = random.choice([-4,4])
        ball_dy = random.choice([-3,3])
    root.after(20, move_ball)

move_ball()
root.mainloop()