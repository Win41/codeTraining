from tkinter import *

def on_enter(event):
    name = entry.get()
    label_result.config(text="Xin chào, " + name)
def on_click(event):
    label_result.config(text=f"Bạn click tại ({event.x}, {event.y})")
window = Tk()

window.title("Event Handling Demo")
window.geometry("300x200+100+100")
window.configure(bg="white")

Label(window, text = "nhập tên: ").pack()

entry = Entry(window, width = 30)
entry.pack()

entry.bind("<Return>", on_enter)
window.bind("<Button-1>", on_click)
label_result = Label(window, text = "",fg= "blue", font= ("Arial", 16))
label_result.pack(pady=10)
window.mainloop()