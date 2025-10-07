from PySide6.QtWidgets import *

class StudentForm(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Quản lý học sinh')
        self.resize(500, 400)
        self.students = []

        self.lbl_name = QLabel('Ho ten:')
        self.txt_name = QLineEdit()
        self.txt_name.setPlaceholderText('Nhap ho ten')

        self.lbl_age = QLabel('Tuoi:')
        self.txt_age = QLineEdit()
        self.txt_age.setPlaceholderText('Nhap tuoi')

        self.lbl_class = QLabel('Lop:')
        self.txt_class = QLineEdit()
        self.txt_class.setPlaceholderText('Nhap lop')

        self.btn_save = QPushButton('Them')
        self.btn_delete = QPushButton('Xoa')
        self.btn_view = QPushButton('Xem ds')

        self.table = QTableWidget()
        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(['Ho ten', 'Tuoi', 'Lop'])

        self.form_layout = QVBoxLayout()
        self.form_layout.addWidget(self.lbl_name)
        self.form_layout.addWidget(self.txt_name)
        self.form_layout.addWidget(self.lbl_age)
        self.form_layout.addWidget(self.txt_age)
        self.form_layout.addWidget(self.lbl_class)
        self.form_layout.addWidget(self.txt_class)
        
        self.btn_layout = QHBoxLayout()
        self.btn_layout.addWidget(self.btn_save)
        self.btn_layout.addWidget(self.btn_delete)
        self.btn_layout.addWidget(self.btn_view)

        self.main_layout = QVBoxLayout()
        self.main_layout.addLayout(self.form_layout)
        self.main_layout.addLayout(self.btn_layout)
        self.main_layout.addWidget(self.table)

        self.setLayout(self.main_layout)

        self.btn_save.clicked.connect(self.save_student)
        self.btn_delete.clicked.connect(self.delete_student)
        self.btn_view.clicked.connect(self.view_students)

    def save_student(self):
        name = self.txt_name.text()
        age = self.txt_age.text()
        class_name = self.txt_class.text()

        if not name or not age or not class_name:
            QMessageBox.warning(self, 'Warning', 'Vui long nhap day du thong tin')
            return

        self.students.append((name, age, class_name))
        QMessageBox.information(self, "Thành công", f"Đã lưu học sinh: {name}")
        self.txt_name.clear()
        self.txt_age.clear()
        self.txt_class.clear()
    
    def delete_student(self):
        row = self.table.currentRow()
        if row < 0:
            QMessageBox.warning(self, 'Warning', 'Vui long chon học sinh')
            return
        
        del self.students[row]
        self.table.removeRow(row)
        QMessageBox.information(self, "Thành công", "Đã xóa học sinh")

    def view_students(self):
        self.table.setRowCount(len(self.students))
        for i, (name, age, class_name) in enumerate(self.students):
            self.table.setItem(i, 0, QTableWidgetItem(name))
            self.table.setItem(i, 1, QTableWidgetItem(age))
            self.table.setItem(i, 2, QTableWidgetItem(class_name))

if __name__ == '__main__':
    app = QApplication()
    form = StudentForm()
    form.show()
    app.exec()