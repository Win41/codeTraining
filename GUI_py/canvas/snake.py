import tkinter as tk
import random

root = tk.Tk()
root.title("Snake Game")

WIDTH = 400
HEIGHT = 400
SEG_SIZE = 20
UPDATE_DELAY = 100
canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="black")
canvas.pack()

snake = [(100, 100), (80, 100), (60, 100)]
snake_dir = "right"
food = None

def create_food():
    global food
    x = random.randrange(0, WIDTH, SEG_SIZE)
    y = random.randrange(0, HEIGHT, SEG_SIZE)
    food = canvas.create_rectangle(x, y, x + SEG_SIZE, y + SEG_SIZE, fill="red", outline="")
    return (x, y)

food_pos = create_food()

def change_direction(new_dir):
    global snake_dir
    opposites = {"left": "right", "right": "left", "up": "down", "down": "up"}
    if new_dir != opposites[snake_dir]:
        snake_dir = new_dir

root.bind("<Left>", lambda event: change_direction("left"))
root.bind("<Right>", lambda event: change_direction("right"))
root.bind("<Up>", lambda event: change_direction("up"))
root.bind("<Down>", lambda event: change_direction("down"))

def move_snake():
    global snake, food_pos
    head_x, head_y = snake[0]
    if snake_dir == "left":
        head_x -= SEG_SIZE
    elif snake_dir == "right":  
        head_x += SEG_SIZE
    elif snake_dir == "up":
        head_y -= SEG_SIZE
    elif snake_dir == "down":
        head_y += SEG_SIZE
    
    new_head = (head_x, head_y)
    snake.insert(0, new_head)


    if (head_x, head_y) == food_pos:
        canvas.delete("food")
        food_pos = create_food()
    else:
        snake.pop()
    
    canvas.delete("snake")
    for segment in snake:
        x,y = segment
        canvas.create_rectangle(x, y, x + SEG_SIZE, y + SEG_SIZE, fill="lime", tags="snake")

    if (head_x < 0 or head_x >= WIDTH or head_y < 0 or head_y >= HEIGHT) or new_head in snake[1:]:
        canvas.create_text(WIDTH/2, HEIGHT/2, text="💀 Game Over", fill="white", font=("Arial", 24,"bold"))
        return
    
    root.after(UPDATE_DELAY, move_snake)

move_snake()
root.mainloop()