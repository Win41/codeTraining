from PySide6.QtWidgets import QApplication, QWidget, QLabel

app = QApplication()
window = QWidget()
window.resize(250, 150)
window.move(300, 300)
window.setWindowTitle('Hello World')
label = QLabel('Hello World', parent=window)
label.move(110, 50)

window.show()
app.exec()