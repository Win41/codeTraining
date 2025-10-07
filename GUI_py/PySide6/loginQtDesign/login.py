from PySide6.QtWidgets import QApplication, QDialog, QMessageBox
from login_ui import Ui_Dialog
from database import init_db, add_user, check_user

class LoginApp(QDialog, Ui_Dialog):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        # Kết nối nút bấm
        self.buttonBox.rejected.connect(self.close)   # Cancel
        self.buttonBox.accepted.connect(self.login)  # Ok
        self.btn_save.clicked.connect(self.save_user) # Save

    def login(self):
        """Đăng nhập với username/password"""
        username = self.lineEdit_Username.text()
        password = self.lineEdit_Password.text()

        if not username or not password:
            QMessageBox.warning(self, "Lỗi", "Vui lòng nhập đầy đủ thông tin!")
            return

        user = check_user(username, password)
        if user:
            QMessageBox.information(self, "Thành công", f"Đăng nhập thành công: {username}")
        else:
            QMessageBox.warning(self, "Thất bại", "Sai username hoặc password!")

    def save_user(self):
        """Lưu user mới vào database"""
        username = self.lineEdit_Username.text()
        password = self.lineEdit_Password.text()

        if not username or not password:
            QMessageBox.warning(self, "Lỗi", "Vui lòng nhập đầy đủ thông tin!")
            return

        success = add_user(username, password)
        if success:
            QMessageBox.information(self, "Thành công", f"Đã lưu user: {username}")
        else:
            QMessageBox.warning(self, "Thất bại", f"Username {username} đã tồn tại!")

if __name__ == "__main__":
    # Khởi tạo database và thêm user mặc định
    init_db()
    add_user("admin", "123456")

    app = QApplication([])
    window = LoginApp()
    window.show()
    app.exec()
