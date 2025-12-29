# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'jz.ui'
##
## Created by: Qt User Interface Compiler version 6.7.0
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
from PySide6.QtWidgets import (QApplication, QLabel, QProgressBar, QSizePolicy,
    QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(970, 746)
        self.progressBar = QProgressBar(Form)
        self.progressBar.setObjectName(u"progressBar")
        self.progressBar.setGeometry(QRect(240, 440, 561, 31))
        self.progressBar.setStyleSheet(u"QProgressBar::chunk {\n"
"    border-radius:15px;\n"
"    background: qlineargradient(spread: pad, x1: 0, y1: 0, x2: 1, y2: 0,stop: 0 #01FAFF,stop: 1 #26B4FF);\n"
"}\n"
"\n"
"QProgressBar#progressBar{\n"
"\n"
"text-align:center;\n"
"font-size:12px;\n"
"color:white;\n"
"border-radius:15px;\n"
"background: #1D5573 ;\n"
"\n"
"}")
        self.progressBar.setMinimum(0)
        self.progressBar.setValue(0)
        self.progressBar.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.progressBar.setTextVisible(True)
        self.loadingl1 = QLabel(Form)
        self.loadingl1.setObjectName(u"loadingl1")
        self.loadingl1.setGeometry(QRect(430, 310, 181, 61))
        self.loadingl1.setStyleSheet(u"#loadingl1{\n"
"	\n"
"	font: 36pt \"\u6977\u4f53\";\n"
"    color: rgb(52, 52, 52);\n"
"}")
        self.loadingl1.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.loadingl1.setText(QCoreApplication.translate("Form", u"\u52a0\u8f7d\u4e2d", None))
    # retranslateUi

