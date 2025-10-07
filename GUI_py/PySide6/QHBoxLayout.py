from PySide6.QtWidgets import QApplication, QWidget, QPushButton, QHBoxLayout

app = QApplication()

win = QWidget()
win.setWindowTitle('QHBoxLayout Example')

btn1 = QPushButton('Button 1')
btn2 = QPushButton('Button 2')
btn3 = QPushButton('Button 3')

layout = QHBoxLayout()
layout.addWidget(btn1)
layout.addWidget(btn2)
layout.addWidget(btn3)

win.setLayout(layout)

win.show()
app.exec(
    
)