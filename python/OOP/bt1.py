# Tạo class Student (thuộc tính: tên, tuổi, điểm).
class Student:
    def __init__(self, ten, tuoi, diem):
        self.ten = ten
        self.tuoi = tuoi
        self.diem = diem
    def cap_nhap_diem(self, diem_moi):
        self.diem = diem_moi
    def hoc_luc(self):
        if self.diem >= 8:
            return "Gioi"
        elif self.diem >= 6:
            return "Kha"
        else:
            return "Trung binh"
    def hien_thi(self):
        print(f"Ten: {self.ten}, Tuoi: {self.tuoi}, Diem: {self.diem}, Hoc luc: {self.hoc_luc()}")

sv = Student("Nguyen Van A", 20, 7.5)
sv.hien_thi()
sv.cap_nhap_diem(8.5)
sv.hien_thi()
