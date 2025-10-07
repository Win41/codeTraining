from PySide6.QtWidgets import *

app = QApplication()
window = QWidget()
window.resize(250, 150)
window.move(300, 300)
window.setWindowTitle('Nested Layouts')

label = QLabel('Hello World')
bt1 = QPushButton('Ok')
bt2 = QPushButton('Cancel')

hbox = QHBoxLayout()
hbox.addWidget(bt1)
hbox.addWidget(bt2)

vbox = QVBoxLayout()
vbox.addWidget(label)
vbox.addLayout(hbox)

window.setLayout(vbox)
window.show()
app.exec()