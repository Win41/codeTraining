# Viết class Car có thuộc tính (hãng, năm, tốc độ). Thêm phương thức tăng tốc & giảm tốc.

class Car:
    def __init__(self, hang, nam, toc_do):
        self.hang = hang
        self.nam = nam
        self.toc_do = toc_do

    def tang_toc(self, toc_do_moi):
        if toc_do_moi > 0:
            self.toc_do += toc_do_moi
            print(f"Tăng tốc {toc_do_moi} km/h. Tốc độ hiện tại: {self.toc_do} km/h")
        else:
            print("Giá trị tăng tốc phải lớn hơn 0.")


    def giam_toc(self, toc_do_moi):
        if toc_do_moi > 0:
            self.toc_do -= toc_do_moi
            if self.toc_do < 0:
                self.toc_do = 0
            print(f"Giam tốc {toc_do_moi} km/h. Tốc độ hiện tại: {self.toc_do} km/h")
        else:
            print("Giá trị giam tốc phải lớn hơn 0.")

    def display_info(self):
            print(f"Hang: {self.hang}, Nam: {self.nam}, Toc do: {self.toc_do} km/h")

xe = Car("Toyota", 2022, 100)
xe.display_info()
xe.tang_toc(50)
xe.giam_toc(30)
xe.display_info()