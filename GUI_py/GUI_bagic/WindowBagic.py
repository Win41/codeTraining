from tkinter import *
# Tạo cửa sổ chính
window = Tk()

# Đặt tiêu đề
window.title("My first GUI Program")
# Kích thước 300x200, vị trí cách mép trái 100px và mép trên 100px
window.geometry("300x200+100+100")
# window.minsize(width=500, height=300)
# window.config(padx=100, pady=200)
# Đặt màu nền trắng
window.configure(bg="white")
# Vòng lặp sự kiện

label = Label(window, text="Hello World", bg="black", fg="white")
label.pack()
def hello():
    print("Hello World")
btn = Button(window, text="Bấm tôi", command=hello)
btn.pack()

entry = Entry(window, width=30)
entry.pack()

text = Text(window, width=40, height=5)
text.pack()

var1 = IntVar()
var2 = IntVar()



lb = Listbox(window, height=5, selectmode=SINGLE)
subjects = ["Toán", "Lý", "Hóa", "Tin học", "Anh văn"]

for s in subjects:
    lb.insert(END, s)

lb.pack()

cb1 = Checkbutton(window, text="Option 1", variable=var1)
cb2 = Checkbutton(window, text="Option 2", variable=var2)
cb1.pack(anchor="w")
cb2.pack(anchor="w")

frame_left = Frame(window, bg="lightblue", width=150, height=200)
frame_left.pack(side="left", fill="y")

frame_right = Frame(window, bg="lightgreen", width=200, height=200)
frame_right.pack(side="right", fill="both", expand=True)

Label(frame_left, text="Menu").pack(pady=10)
Button(frame_right, text="Nội dung chính").pack(pady=10)
window.mainloop()