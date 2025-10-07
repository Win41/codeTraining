import tkinter as tk
from tkinter import ttk, messagebox

def submit():
    name = entry_name.get()
    gender = gender_var.get()
    hobby = []
    if chk_reading.get(): hobby.append("Đọc sách")
    if chk_sports.get(): hobby.append("Thể thao")
    if chk_music.get(): hobby.append("Âm nhạc")

    country = combo_country.get()
    subjects = [listbox_subjects.get(i) for i in listbox_subjects.curselection()]

    result = f"""
    Họ tên: {name}
    Giới tính: {gender}
    Sở thích: {", ".join(hobby)}
    Quốc gia: {country}
    Môn học: {", ".join(subjects)}
    """
    messagebox.showinfo("Thông tin đã nhập", result)

root = tk.Tk()
root.title("Form nhập thông tin")
root.geometry("400x450")

# --- Nhập họ tên ---
tk.Label(root, text="Họ tên:").pack(anchor="w", padx=10, pady=5)
entry_name = tk.Entry(root, width=30)
entry_name.pack(padx=10)

# --- Chọn giới tính ---
tk.Label(root, text="Giới tính:").pack(anchor="w", padx=10, pady=5)
gender_var = tk.StringVar(value="Nam")
tk.Radiobutton(root, text="Nam", variable=gender_var, value="Nam").pack(anchor="w", padx=20)
tk.Radiobutton(root, text="Nữ", variable=gender_var, value="Nữ").pack(anchor="w", padx=20)

# --- Sở thích ---
tk.Label(root, text="Sở thích:").pack(anchor="w", padx=10, pady=5)
chk_reading = tk.BooleanVar()
chk_sports = tk.BooleanVar()
chk_music = tk.BooleanVar()
tk.Checkbutton(root, text="Đọc sách", variable=chk_reading).pack(anchor="w", padx=20)
tk.Checkbutton(root, text="Thể thao", variable=chk_sports).pack(anchor="w", padx=20)
tk.Checkbutton(root, text="Âm nhạc", variable=chk_music).pack(anchor="w", padx=20)

# --- Quốc gia (Combobox) ---
tk.Label(root, text="Quốc gia:").pack(anchor="w", padx=10, pady=5)
combo_country = ttk.Combobox(root, values=["Việt Nam", "Mỹ", "Nhật Bản", "Hàn Quốc"])
combo_country.current(0)
combo_country.pack(padx=10, fill="x")

# --- Môn học (Listbox) ---
tk.Label(root, text="Môn học yêu thích:").pack(anchor="w", padx=10, pady=5)
listbox_subjects = tk.Listbox(root, selectmode="multiple", height=5)
subjects = ["Toán", "Lý", "Hóa", "Văn", "Anh", "Tin học"]
for s in subjects:
    listbox_subjects.insert(tk.END, s)
listbox_subjects.pack(padx=10, fill="x")

# --- Nút Submit ---
tk.Button(root, text="Gửi thông tin", command=submit, bg="lightblue").pack(pady=15)

root.mainloop()
