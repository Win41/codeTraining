from tkinter import *
from tkinter import messagebox

def format_num(num):
    if num is None:
        return ""
    if abs(num - int(num)) <1e-9:
        return str(int(num))
    return str(num)

def compute(op):
    s1 = entry1.get().strip()
    s2 = entry2.get().strip()
    try:
        a = float(s1)
    except ValueError:
        messagebox.showerror("Lỗi", "Giá trị ô 1 không phải số")
        return
    try:
        b = float(s2)
    except ValueError:
        messagebox.showerror("Lỗi", "Giá trị ô 2 không phải số")
        return

    try:
        if op == '+': res = a+b
        elif op == '-': res = a-b
        elif op == '*': res = a*b
        elif op == '/':
            if abs(b) < 1e-12: raise ZeroDivisionError
            res = a/b
        else: return
    except ZeroDivisionError:
        messagebox.showerror("Lỗi", "Chia cho 0")
        return

    lbl_result.config(text="Kết quả: " + format_num(res))
    history_text.insert(END, f"{format_num(a)} {op} {format_num(b)} = {format_num(res)}\n")
    history_text.see(END)

def on_enter(event):
    compute("+")

def clear_all():
    entry1.delete(0, END)
    entry2.delete(0, END)
    lbl_result.config(text="Kết quả:")
    history_text.delete('1.0', END)


root = Tk()
root.title("Calculator")
root.geometry("350x280")
root.resizable(False, False)

padx = 8
pady = 6

# Frame cho input, dùng grid
frame = Frame(root)
frame.pack(padx=10, pady=10, fill="x")

Label(frame,text="Số thứ nhất:").grid(row=0, column=0, sticky="e", padx=padx, pady=pady)
entry1 = Entry(frame, width=18)
entry1.grid(row=0, column=1, padx=padx, pady=pady)

Label(frame,text="Số thứ hai:").grid(row=1, column=0, sticky="e", padx=padx, pady=pady)
entry2 = Entry(frame, width=18)
entry2.grid(row=1, column=1, padx=padx, pady=pady)
entry2.bind("<Return>", on_enter)

# Buttons
btn_frame = Frame(root)
btn_frame.pack(padx=10, pady=(0,10))

Button(btn_frame, text="+", width=6,command=lambda: compute("+")).grid(row=0, column=0, padx=5, pady=5)
Button(btn_frame, text="-", width=6,command=lambda: compute("-")).grid(row=0, column=1, padx=5, pady=5)
Button(btn_frame, text="*", width=6,command=lambda: compute("*")).grid(row=0, column=2, padx=5, pady=5)
Button(btn_frame, text="/", width=6,command=lambda: compute("/")).grid(row=0, column=3, padx=5, pady=5)
Button(btn_frame, text="Clear", width=6,command=clear_all).grid(row=1, column=0, padx=5, pady=5)

# Result
lbl_result = Label(root, text="Kết quả:", font=("Arial", 12), fg="darkgreen")
lbl_result.pack(padx=10, pady=(0,10),anchor="w")

# History
history_label = Label(root, text="History", anchor="w")
history_label.pack(padx=10,anchor="w")
history_text = Text(root, width=30, height=6)
history_text.pack(padx=10, pady=(0,10))

root.mainloop()
