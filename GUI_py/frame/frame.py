import tkinter as tk

root = tk.Tk()
root.title("Frame Demo")
root.geometry("500x200")

frame_header = tk.Frame(root, bg = "lightblue", height=50)
frame_sidebar = tk.Frame(root, bg = "lightgreen", width=100)
frame_content = tk.Frame(root, bg = "white")

frame_header.pack(side="top", fill="x")
frame_sidebar.pack(side="left", fill="y")
frame_content.pack(side="right", fill="both", expand=True)

tk.Label(frame_header, text="Header").pack(pady=10)

tk.Button(frame_sidebar, text="Menu1").pack(pady=10)
tk.Button(frame_sidebar, text="Menu2").pack(pady=10)
tk.Label(frame_content, text="Nội dung chính ", bg="white", font=("Arial", 14)).pack(pady=50)


root.mainloop()
