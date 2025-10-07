# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'login.ui'
##
## Created by: Qt User Interface Compiler version 6.9.3
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QAbstractButton, QApplication, QDialog, QDialogButtonBox,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(357, 205)
        self.buttonBox = QDialogButtonBox(Dialog)
        self.buttonBox.setObjectName(u"buttonBox")
        self.buttonBox.setGeometry(QRect(130, 150, 181, 32))
        self.buttonBox.setOrientation(Qt.Orientation.Horizontal)
        self.buttonBox.setStandardButtons(QDialogButtonBox.StandardButton.Cancel|QDialogButtonBox.StandardButton.Ok)
        self.label_Username = QLabel(Dialog)
        self.label_Username.setObjectName(u"label_Username")
        self.label_Username.setGeometry(QRect(20, 60, 111, 31))
        font = QFont()
        font.setPointSize(12)
        self.label_Username.setFont(font)
        self.label_Password = QLabel(Dialog)
        self.label_Password.setObjectName(u"label_Password")
        self.label_Password.setGeometry(QRect(20, 110, 111, 31))
        self.label_Password.setFont(font)
        self.label_title = QLabel(Dialog)
        self.label_title.setObjectName(u"label_title")
        self.label_title.setGeometry(QRect(120, 10, 111, 31))
        font1 = QFont()
        font1.setPointSize(16)
        self.label_title.setFont(font1)
        self.lineEdit_Username = QLineEdit(Dialog)
        self.lineEdit_Username.setObjectName(u"lineEdit_Username")
        self.lineEdit_Username.setGeometry(QRect(140, 70, 171, 21))
        self.lineEdit_Password = QLineEdit(Dialog)
        self.lineEdit_Password.setObjectName(u"lineEdit_Password")
        self.lineEdit_Password.setGeometry(QRect(140, 120, 171, 21))
        self.lineEdit_Password.setEchoMode(QLineEdit.EchoMode.Password)
        self.btn_save = QPushButton(Dialog)
        self.btn_save.setObjectName(u"btn_save")
        self.btn_save.setGeometry(QRect(10, 160, 79, 24))

        self.retranslateUi(Dialog)
        self.buttonBox.accepted.connect(Dialog.accept)
        self.buttonBox.rejected.connect(Dialog.reject)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.label_Username.setText(QCoreApplication.translate("Dialog", u"Username", None))
        self.label_Password.setText(QCoreApplication.translate("Dialog", u"Password", None))
        self.label_title.setText(QCoreApplication.translate("Dialog", u"LOGIN", None))
        self.btn_save.setText(QCoreApplication.translate("Dialog", u"save", None))
    # retranslateUi

