from PySide6.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout

app = QApplication()

win = QWidget()
win.setWindowTitle('QVBoxLayout Example')

label = QLabel('tiêu đề')
btn1 = QPushButton('Button A')
btn2 = QPushButton('Button B')


layout = QVBoxLayout()
layout.addWidget(label)
layout.addWidget(btn1)
layout.addWidget(btn2)

win.setLayout(layout)

win.show()
app.exec()