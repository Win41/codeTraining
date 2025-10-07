from PySide6.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QGridLayout

app = QApplication()

win = QWidget()
win.setWindowTitle('QGridLayout Example')

lbl_user = QLabel('Username')
txt_user = QLineEdit()

lbl_pass = QLabel('Password')
txt_pass = QLineEdit()
txt_pass.setEchoMode(QLineEdit.Password)
btn_login = QPushButton('Login')

layout = QGridLayout()
layout.addWidget(lbl_user, 0, 0)
layout.addWidget(txt_user, 0, 1)
layout.addWidget(lbl_pass, 1, 0)
layout.addWidget(txt_pass, 1, 1)
layout.addWidget(btn_login, 2, 0, 1, 2)

win.setLayout(layout)

win.show()
app.exec()