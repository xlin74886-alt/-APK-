# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main.ui'
##
## Created by: Qt User Interface Compiler version 6.7.2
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
from PySide6.QtWidgets import (QApplication, QFrame, QGridLayout, QHBoxLayout,
    QHeaderView, QLabel, QLineEdit, QMainWindow,
    QProgressBar, QPushButton, QSizePolicy, QSpacerItem,
    QStackedWidget, QTableWidget, QTableWidgetItem, QTextEdit,
    QVBoxLayout, QWidget)
import resources_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1064, 803)
        MainWindow.setMinimumSize(QSize(60, 50))
        MainWindow.setMaximumSize(QSize(1200, 16777215))
        self.styleSheet = QWidget(MainWindow)
        self.styleSheet.setObjectName(u"styleSheet")
        font = QFont()
        font.setFamilies([u"Segoe UI"])
        font.setPointSize(10)
        font.setBold(False)
        font.setItalic(False)
        self.styleSheet.setFont(font)
        self.styleSheet.setStyleSheet(u"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"\n"
"SET APP STYLESHEET - FULL STYLES HERE\n"
"DARK THEME - DRACULA COLOR BASED\n"
"\n"
"///////////////////////////////////////////////////////////////////////////////////////////////// */\n"
"\n"
"QWidget{\n"
"	color: rgb(221, 221, 221);\n"
"	font: 10pt \"Segoe UI\";\n"
"}\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"Tooltip */\n"
"QToolTip {\n"
"	color: #ffffff;\n"
"	background-color: rgba(33, 37, 43, 180);\n"
"	border: 1px solid rgb(44, 49, 58);\n"
"	background-image: none;\n"
"	background-position: left center;\n"
"    background-repeat: no-repeat;\n"
"	border: none;\n"
"	border-left: 2px solid rgb(255, 121, 198);\n"
"	text-align: left;\n"
"	padding-left: 8px;\n"
"	margin: 0px;\n"
"}\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"Bg App */\n"
"#bgApp {	\n"
"	background"
                        "-color: rgb(40, 44, 52);\n"
"	border: 1px solid rgb(44, 49, 58);\n"
"}\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"Left Menu */\n"
"#leftMenuBg {	\n"
"	background-color: rgb(33, 37, 43);\n"
"}\n"
"\n"
"#titleLeftApp { font: 63 12pt \"Segoe UI Semibold\"; }\n"
"#titleLeftDescription { font: 8pt \"Segoe UI\"; color: rgb(189, 147, 249); }\n"
"\n"
"/* MENUS */\n"
"#topMenu .QPushButton {	\n"
"	background-position: left center;\n"
"    background-repeat: no-repeat;\n"
"	border: none;\n"
"	border-left: 22px solid transparent;\n"
"	background-color: transparent;\n"
"	text-align: left;\n"
"	padding-left: 44px;\n"
"}\n"
"#topMenu .QPushButton:hover {\n"
"	background-color: rgb(40, 44, 52);\n"
"}\n"
"#topMenu .QPushButton:pressed {	\n"
"	background-color: rgb(189, 147, 249);\n"
"	color: rgb(255, 255, 255);\n"
"}\n"
"#bottomMenu .QPushButton {	\n"
"	background-position: left center;\n"
"    background-repeat: no-repeat;\n"
"	border: none;\n"
"	border-l"
                        "eft: 20px solid transparent;\n"
"	background-color:transparent;\n"
"	text-align: left;\n"
"	padding-left: 44px;\n"
"}\n"
"#bottomMenu .QPushButton:hover {\n"
"	background-color: rgb(40, 44, 52);\n"
"}\n"
"#bottomMenu .QPushButton:pressed {	\n"
"	background-color: rgb(189, 147, 249);\n"
"	color: rgb(255, 255, 255);\n"
"}\n"
"#leftMenuFrame{\n"
"	border-top: 3px solid rgb(44, 49, 58);\n"
"}\n"
"\n"
"/* Toggle Button */\n"
"#toggleButton {\n"
"	background-position: left center;\n"
"    background-repeat: no-repeat;\n"
"	border: none;\n"
"	border-left: 20px solid transparent;\n"
"	background-color: rgb(37, 41, 48);\n"
"	text-align: left;\n"
"	padding-left: 44px;\n"
"	color: rgb(113, 126, 149);\n"
"}\n"
"#toggleButton:hover {\n"
"	background-color: rgb(40, 44, 52);\n"
"}\n"
"#toggleButton:pressed {\n"
"	background-color: rgb(189, 147, 249);\n"
"}\n"
"\n"
"/* Title Menu */\n"
"#titleRightInfo { padding-left: 10px; }\n"
"\n"
"\n"
"/* ////////////////////////////////////////////////////////////////////////////////////"
                        "/////////////\n"
"Extra Tab */\n"
"#extraLeftBox {	\n"
"	background-color: rgb(44, 49, 58);\n"
"}\n"
"#extraTopBg{	\n"
"	background-color: rgb(189, 147, 249)\n"
"}\n"
"\n"
"/* Icon */\n"
"#extraIcon {\n"
"	background-position: center;\n"
"	background-repeat: no-repeat;\n"
"	background-image: url(:/icons/images/icons/icon_settings.png);\n"
"}\n"
"\n"
"/* Label */\n"
"#extraLabel { color: rgb(255, 255, 255); }\n"
"\n"
"/* Btn Close */\n"
"#extraCloseColumnBtn { background-color: rgba(255, 255, 255, 0); border: none;  border-radius: 5px; }\n"
"#extraCloseColumnBtn:hover { background-color: rgb(196, 161, 249); border-style: solid; border-radius: 4px; }\n"
"#extraCloseColumnBtn:pressed { background-color: rgb(180, 141, 238); border-style: solid; border-radius: 4px; }\n"
"\n"
"/* Extra Content */\n"
"#extraContent{\n"
"	border-top: 3px solid rgb(40, 44, 52);\n"
"}\n"
"\n"
"/* Extra Top Menus */\n"
"#extraTopMenu .QPushButton {\n"
"background-position: left center;\n"
"    background-repeat: no-repeat;\n"
"	border: n"
                        "one;\n"
"	border-left: 22px solid transparent;\n"
"	background-color:transparent;\n"
"	text-align: left;\n"
"	padding-left: 44px;\n"
"}\n"
"#extraTopMenu .QPushButton:hover {\n"
"	background-color: rgb(40, 44, 52);\n"
"}\n"
"#extraTopMenu .QPushButton:pressed {	\n"
"	background-color: rgb(189, 147, 249);\n"
"	color: rgb(255, 255, 255);\n"
"}\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"Content App */\n"
"#contentTopBg{	\n"
"	background-color: rgb(33, 37, 43);\n"
"}\n"
"#contentBottom{\n"
"	border-top: 3px solid rgb(44, 49, 58);\n"
"}\n"
"\n"
"/* Top Buttons */\n"
"#rightButtons .QPushButton { background-color: rgba(255, 255, 255, 0); border: none;  border-radius: 5px; }\n"
"#rightButtons .QPushButton:hover { background-color: rgb(44, 49, 57); border-style: solid; border-radius: 4px; }\n"
"#rightButtons .QPushButton:pressed { background-color: rgb(23, 26, 30); border-style: solid; border-radius: 4px; }\n"
"\n"
"/* Theme Settings */\n"
"#extraR"
                        "ightBox { background-color: rgb(44, 49, 58); }\n"
"#themeSettingsTopDetail { background-color: rgb(189, 147, 249); }\n"
"\n"
"/* Bottom Bar */\n"
"#bottomBar { background-color: rgb(44, 49, 58); }\n"
"#bottomBar QLabel { font-size: 11px; color: rgb(113, 126, 149); padding-left: 10px; padding-right: 10px; padding-bottom: 2px; }\n"
"\n"
"/* CONTENT SETTINGS */\n"
"/* MENUS */\n"
"#contentSettings .QPushButton {	\n"
"	background-position: left center;\n"
"    background-repeat: no-repeat;\n"
"	border: none;\n"
"	border-left: 22px solid transparent;\n"
"	background-color:transparent;\n"
"	text-align: left;\n"
"	padding-left: 44px;\n"
"}\n"
"#contentSettings .QPushButton:hover {\n"
"	background-color: rgb(40, 44, 52);\n"
"}\n"
"#contentSettings .QPushButton:pressed {	\n"
"	background-color: rgb(189, 147, 249);\n"
"	color: rgb(255, 255, 255);\n"
"}\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"QTableWidget */\n"
"QTableWidget {	\n"
"	background-colo"
                        "r: transparent;\n"
"	padding: 10px;\n"
"	border-radius: 5px;\n"
"	gridline-color: rgb(44, 49, 58);\n"
"	border-bottom: 1px solid rgb(44, 49, 60);\n"
"}\n"
"QTableWidget::item{\n"
"	border-color: rgb(44, 49, 60);\n"
"	padding-left: 5px;\n"
"	padding-right: 5px;\n"
"	gridline-color: rgb(44, 49, 60);\n"
"}\n"
"QTableWidget::item:selected{\n"
"	background-color: rgb(189, 147, 249);\n"
"}\n"
"QHeaderView::section{\n"
"	background-color: rgb(33, 37, 43);\n"
"	max-width: 30px;\n"
"	border: 1px solid rgb(44, 49, 58);\n"
"	border-style: none;\n"
"    border-bottom: 1px solid rgb(44, 49, 60);\n"
"    border-right: 1px solid rgb(44, 49, 60);\n"
"}\n"
"QTableWidget::horizontalHeader {	\n"
"	background-color: rgb(33, 37, 43);\n"
"}\n"
"QHeaderView::section:horizontal\n"
"{\n"
"    border: 1px solid rgb(33, 37, 43);\n"
"	background-color: rgb(33, 37, 43);\n"
"	padding: 3px;\n"
"	border-top-left-radius: 7px;\n"
"    border-top-right-radius: 7px;\n"
"}\n"
"QHeaderView::section:vertical\n"
"{\n"
"    border: 1px solid rgb(44, "
                        "49, 60);\n"
"}\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"LineEdit */\n"
"QLineEdit {\n"
"	background-color: rgb(33, 37, 43);\n"
"	border-radius: 5px;\n"
"	border: 2px solid rgb(33, 37, 43);\n"
"	padding-left: 10px;\n"
"	selection-color: rgb(255, 255, 255);\n"
"	selection-background-color: rgb(255, 121, 198);\n"
"}\n"
"QLineEdit:hover {\n"
"	border: 2px solid rgb(64, 71, 88);\n"
"}\n"
"QLineEdit:focus {\n"
"	border: 2px solid rgb(91, 101, 124);\n"
"}\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"PlainTextEdit */\n"
"QPlainTextEdit {\n"
"	background-color: rgb(27, 29, 35);\n"
"	border-radius: 5px;\n"
"	padding: 10px;\n"
"	selection-color: rgb(255, 255, 255);\n"
"	selection-background-color: rgb(255, 121, 198);\n"
"}\n"
"QPlainTextEdit  QScrollBar:vertical {\n"
"    width: 8px;\n"
" }\n"
"QPlainTextEdit  QScrollBar:horizontal {\n"
"    height: 8px;\n"
" }\n"
"QPlainTextEdit:h"
                        "over {\n"
"	border: 2px solid rgb(64, 71, 88);\n"
"}\n"
"QPlainTextEdit:focus {\n"
"	border: 2px solid rgb(91, 101, 124);\n"
"}\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"ScrollBars */\n"
"QScrollBar:horizontal {\n"
"    border: none;\n"
"    background: rgb(52, 59, 72);\n"
"    height: 8px;\n"
"    margin: 0px 21px 0 21px;\n"
"	border-radius: 0px;\n"
"}\n"
"QScrollBar::handle:horizontal {\n"
"    background: rgb(189, 147, 249);\n"
"    min-width: 25px;\n"
"	border-radius: 4px\n"
"}\n"
"QScrollBar::add-line:horizontal {\n"
"    border: none;\n"
"    background: rgb(55, 63, 77);\n"
"    width: 20px;\n"
"	border-top-right-radius: 4px;\n"
"    border-bottom-right-radius: 4px;\n"
"    subcontrol-position: right;\n"
"    subcontrol-origin: margin;\n"
"}\n"
"QScrollBar::sub-line:horizontal {\n"
"    border: none;\n"
"    background: rgb(55, 63, 77);\n"
"    width: 20px;\n"
"	border-top-left-radius: 4px;\n"
"    border-bottom-left-radius: 4px;\n"
""
                        "    subcontrol-position: left;\n"
"    subcontrol-origin: margin;\n"
"}\n"
"QScrollBar::up-arrow:horizontal, QScrollBar::down-arrow:horizontal\n"
"{\n"
"     background: none;\n"
"}\n"
"QScrollBar::add-page:horizontal, QScrollBar::sub-page:horizontal\n"
"{\n"
"     background: none;\n"
"}\n"
" QScrollBar:vertical {\n"
"	border: none;\n"
"    background: rgb(52, 59, 72);\n"
"    width: 8px;\n"
"    margin: 21px 0 21px 0;\n"
"	border-radius: 0px;\n"
" }\n"
" QScrollBar::handle:vertical {	\n"
"	background: rgb(189, 147, 249);\n"
"    min-height: 25px;\n"
"	border-radius: 4px\n"
" }\n"
" QScrollBar::add-line:vertical {\n"
"     border: none;\n"
"    background: rgb(55, 63, 77);\n"
"     height: 20px;\n"
"	border-bottom-left-radius: 4px;\n"
"    border-bottom-right-radius: 4px;\n"
"     subcontrol-position: bottom;\n"
"     subcontrol-origin: margin;\n"
" }\n"
" QScrollBar::sub-line:vertical {\n"
"	border: none;\n"
"    background: rgb(55, 63, 77);\n"
"     height: 20px;\n"
"	border-top-left-radius: 4px;\n"
"    bo"
                        "rder-top-right-radius: 4px;\n"
"     subcontrol-position: top;\n"
"     subcontrol-origin: margin;\n"
" }\n"
" QScrollBar::up-arrow:vertical, QScrollBar::down-arrow:vertical {\n"
"     background: none;\n"
" }\n"
"\n"
" QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {\n"
"     background: none;\n"
" }\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"CheckBox */\n"
"QCheckBox::indicator {\n"
"    border: 3px solid rgb(52, 59, 72);\n"
"	width: 15px;\n"
"	height: 15px;\n"
"	border-radius: 10px;\n"
"    background: rgb(44, 49, 60);\n"
"}\n"
"QCheckBox::indicator:hover {\n"
"    border: 3px solid rgb(58, 66, 81);\n"
"}\n"
"QCheckBox::indicator:checked {\n"
"    background: 3px solid rgb(52, 59, 72);\n"
"	border: 3px solid rgb(52, 59, 72);	\n"
"	background-image: url(:/icons/images/icons/cil-check-alt.png);\n"
"}\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"RadioButton *"
                        "/\n"
"QRadioButton::indicator {\n"
"    border: 3px solid rgb(52, 59, 72);\n"
"	width: 15px;\n"
"	height: 15px;\n"
"	border-radius: 10px;\n"
"    background: rgb(44, 49, 60);\n"
"}\n"
"QRadioButton::indicator:hover {\n"
"    border: 3px solid rgb(58, 66, 81);\n"
"}\n"
"QRadioButton::indicator:checked {\n"
"    background: 3px solid rgb(94, 106, 130);\n"
"	border: 3px solid rgb(52, 59, 72);	\n"
"}\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"ComboBox */\n"
"QComboBox{\n"
"	background-color: rgb(27, 29, 35);\n"
"	border-radius: 5px;\n"
"	border: 2px solid rgb(33, 37, 43);\n"
"	padding: 5px;\n"
"	padding-left: 10px;\n"
"}\n"
"QComboBox:hover{\n"
"	border: 2px solid rgb(64, 71, 88);\n"
"}\n"
"QComboBox::drop-down {\n"
"	subcontrol-origin: padding;\n"
"	subcontrol-position: top right;\n"
"	width: 25px; \n"
"	border-left-width: 3px;\n"
"	border-left-color: rgba(39, 44, 54, 150);\n"
"	border-left-style: solid;\n"
"	border-top-right-radius: 3px;\n"
""
                        "	border-bottom-right-radius: 3px;	\n"
"	background-image: url(:/icons/images/icons/cil-arrow-bottom.png);\n"
"	background-position: center;\n"
"	background-repeat: no-reperat;\n"
" }\n"
"QComboBox QAbstractItemView {\n"
"	color: rgb(255, 121, 198);	\n"
"	background-color: rgb(33, 37, 43);\n"
"	padding: 10px;\n"
"	selection-background-color: rgb(39, 44, 54);\n"
"}\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"Sliders */\n"
"QSlider::groove:horizontal {\n"
"    border-radius: 5px;\n"
"    height: 10px;\n"
"	margin: 0px;\n"
"	background-color: rgb(52, 59, 72);\n"
"}\n"
"QSlider::groove:horizontal:hover {\n"
"	background-color: rgb(55, 62, 76);\n"
"}\n"
"QSlider::handle:horizontal {\n"
"    background-color: rgb(189, 147, 249);\n"
"    border: none;\n"
"    height: 10px;\n"
"    width: 10px;\n"
"    margin: 0px;\n"
"	border-radius: 5px;\n"
"}\n"
"QSlider::handle:horizontal:hover {\n"
"    background-color: rgb(195, 155, 255);\n"
"}\n"
"QSlider::ha"
                        "ndle:horizontal:pressed {\n"
"    background-color: rgb(255, 121, 198);\n"
"}\n"
"\n"
"QSlider::groove:vertical {\n"
"    border-radius: 5px;\n"
"    width: 10px;\n"
"    margin: 0px;\n"
"	background-color: rgb(52, 59, 72);\n"
"}\n"
"QSlider::groove:vertical:hover {\n"
"	background-color: rgb(55, 62, 76);\n"
"}\n"
"QSlider::handle:vertical {\n"
"    background-color: rgb(189, 147, 249);\n"
"	border: none;\n"
"    height: 10px;\n"
"    width: 10px;\n"
"    margin: 0px;\n"
"	border-radius: 5px;\n"
"}\n"
"QSlider::handle:vertical:hover {\n"
"    background-color: rgb(195, 155, 255);\n"
"}\n"
"QSlider::handle:vertical:pressed {\n"
"    background-color: rgb(255, 121, 198);\n"
"}\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"CommandLinkButton */\n"
"QCommandLinkButton {	\n"
"	color: rgb(255, 121, 198);\n"
"	border-radius: 5px;\n"
"	padding: 5px;\n"
"	color: rgb(255, 170, 255);\n"
"}\n"
"QCommandLinkButton:hover {	\n"
"	color: rgb(255, 170, 255);\n"
""
                        "	background-color: rgb(44, 49, 60);\n"
"}\n"
"QCommandLinkButton:pressed {	\n"
"	color: rgb(189, 147, 249);\n"
"	background-color: rgb(52, 58, 71);\n"
"}\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"Button */\n"
"#pagesContainer QPushButton {\n"
"	border: 2px solid rgb(52, 59, 72);\n"
"	border-radius: 5px;	\n"
"	background-color: rgb(52, 59, 72);\n"
"}\n"
"#pagesContainer QPushButton:hover {\n"
"	background-color: rgb(57, 65, 80);\n"
"	border: 2px solid rgb(61, 70, 86);\n"
"}\n"
"#pagesContainer QPushButton:pressed {	\n"
"	background-color: rgb(35, 40, 49);\n"
"	border: 2px solid rgb(43, 50, 61);\n"
"}\n"
"\n"
"")
        self.gridLayout_12 = QGridLayout(self.styleSheet)
        self.gridLayout_12.setObjectName(u"gridLayout_12")
        self.gridLayout_12.setContentsMargins(0, 0, 0, 0)
        self.bgApp = QFrame(self.styleSheet)
        self.bgApp.setObjectName(u"bgApp")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.bgApp.sizePolicy().hasHeightForWidth())
        self.bgApp.setSizePolicy(sizePolicy)
        self.bgApp.setMinimumSize(QSize(0, 300))
        self.bgApp.setStyleSheet(u"")
        self.bgApp.setFrameShape(QFrame.Shape.NoFrame)
        self.bgApp.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_6 = QHBoxLayout(self.bgApp)
        self.horizontalLayout_6.setSpacing(0)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.horizontalLayout_6.setContentsMargins(0, 0, 0, 0)
        self.leftMenuBg = QFrame(self.bgApp)
        self.leftMenuBg.setObjectName(u"leftMenuBg")
        self.leftMenuBg.setMinimumSize(QSize(60, 0))
        self.leftMenuBg.setMaximumSize(QSize(60, 16777215))
        self.leftMenuBg.setFrameShape(QFrame.Shape.NoFrame)
        self.leftMenuBg.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_3 = QVBoxLayout(self.leftMenuBg)
        self.verticalLayout_3.setSpacing(0)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.topLogoInfo = QFrame(self.leftMenuBg)
        self.topLogoInfo.setObjectName(u"topLogoInfo")
        self.topLogoInfo.setMinimumSize(QSize(0, 50))
        self.topLogoInfo.setMaximumSize(QSize(16777215, 50))
        self.topLogoInfo.setFrameShape(QFrame.Shape.NoFrame)
        self.topLogoInfo.setFrameShadow(QFrame.Shadow.Raised)
        self.topLogo = QFrame(self.topLogoInfo)
        self.topLogo.setObjectName(u"topLogo")
        self.topLogo.setGeometry(QRect(0, 0, 60, 50))
        self.topLogo.setMinimumSize(QSize(60, 50))
        self.topLogo.setMaximumSize(QSize(42, 42))
        self.topLogo.setStyleSheet(u"border-image: url(:/images/Image/logo.jpg);")
        self.topLogo.setFrameShape(QFrame.Shape.NoFrame)
        self.topLogo.setFrameShadow(QFrame.Shadow.Raised)
        self.label_4 = QLabel(self.topLogoInfo)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(70, 8, 160, 20))
        self.label_4.setFont(font)
        self.label_4.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)
        self.HY = QLabel(self.topLogoInfo)
        self.HY.setObjectName(u"HY")
        self.HY.setGeometry(QRect(70, 27, 160, 16))
        sizePolicy.setHeightForWidth(self.HY.sizePolicy().hasHeightForWidth())
        self.HY.setSizePolicy(sizePolicy)
        self.HY.setMaximumSize(QSize(16777215, 16))
        self.HY.setFont(font)
        self.HY.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.verticalLayout_3.addWidget(self.topLogoInfo)

        self.leftMenuFrame = QFrame(self.leftMenuBg)
        self.leftMenuFrame.setObjectName(u"leftMenuFrame")
        self.leftMenuFrame.setFrameShape(QFrame.Shape.NoFrame)
        self.leftMenuFrame.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalMenuLayout = QVBoxLayout(self.leftMenuFrame)
        self.verticalMenuLayout.setSpacing(0)
        self.verticalMenuLayout.setObjectName(u"verticalMenuLayout")
        self.verticalMenuLayout.setContentsMargins(0, 0, 0, 0)
        self.toggleBox = QFrame(self.leftMenuFrame)
        self.toggleBox.setObjectName(u"toggleBox")
        self.toggleBox.setMaximumSize(QSize(16777215, 45))
        self.toggleBox.setFrameShape(QFrame.Shape.NoFrame)
        self.toggleBox.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_4 = QVBoxLayout(self.toggleBox)
        self.verticalLayout_4.setSpacing(0)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.toggleButton = QPushButton(self.toggleBox)
        self.toggleButton.setObjectName(u"toggleButton")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.toggleButton.sizePolicy().hasHeightForWidth())
        self.toggleButton.setSizePolicy(sizePolicy1)
        self.toggleButton.setMinimumSize(QSize(0, 45))
        self.toggleButton.setFont(font)
        self.toggleButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.toggleButton.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.toggleButton.setStyleSheet(u"background-image: url(:/icons/images/icons/icon_menu.png);")

        self.verticalLayout_4.addWidget(self.toggleButton)


        self.verticalMenuLayout.addWidget(self.toggleBox)

        self.topMenu = QFrame(self.leftMenuFrame)
        self.topMenu.setObjectName(u"topMenu")
        self.topMenu.setFrameShape(QFrame.Shape.NoFrame)
        self.topMenu.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_8 = QVBoxLayout(self.topMenu)
        self.verticalLayout_8.setSpacing(0)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.verticalLayout_8.setContentsMargins(0, 0, 0, 0)
        self.btn_home = QPushButton(self.topMenu)
        self.btn_home.setObjectName(u"btn_home")
        sizePolicy1.setHeightForWidth(self.btn_home.sizePolicy().hasHeightForWidth())
        self.btn_home.setSizePolicy(sizePolicy1)
        self.btn_home.setMinimumSize(QSize(0, 45))
        self.btn_home.setFont(font)
        self.btn_home.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_home.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.btn_home.setStyleSheet(u"background-image: url(:/icons/images/icons/cil-home.png);")

        self.verticalLayout_8.addWidget(self.btn_home)

        self.btn_widgets = QPushButton(self.topMenu)
        self.btn_widgets.setObjectName(u"btn_widgets")
        sizePolicy1.setHeightForWidth(self.btn_widgets.sizePolicy().hasHeightForWidth())
        self.btn_widgets.setSizePolicy(sizePolicy1)
        self.btn_widgets.setMinimumSize(QSize(0, 45))
        self.btn_widgets.setFont(font)
        self.btn_widgets.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_widgets.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.btn_widgets.setStyleSheet(u"background-image: url(:/icons/images/icons/cil-folder-open.png);")

        self.verticalLayout_8.addWidget(self.btn_widgets)

        self.btn_new = QPushButton(self.topMenu)
        self.btn_new.setObjectName(u"btn_new")
        sizePolicy1.setHeightForWidth(self.btn_new.sizePolicy().hasHeightForWidth())
        self.btn_new.setSizePolicy(sizePolicy1)
        self.btn_new.setMinimumSize(QSize(0, 45))
        self.btn_new.setFont(font)
        self.btn_new.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_new.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.btn_new.setStyleSheet(u"background-image: url(:/icons/images/icons/cil-notes.png);")

        self.verticalLayout_8.addWidget(self.btn_new)

        self.btn_save = QPushButton(self.topMenu)
        self.btn_save.setObjectName(u"btn_save")
        sizePolicy1.setHeightForWidth(self.btn_save.sizePolicy().hasHeightForWidth())
        self.btn_save.setSizePolicy(sizePolicy1)
        self.btn_save.setMinimumSize(QSize(0, 45))
        self.btn_save.setFont(font)
        self.btn_save.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_save.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.btn_save.setStyleSheet(u"background-image: url(:/icons/images/icons/cil-layers.png);")

        self.verticalLayout_8.addWidget(self.btn_save)

        self.pushButton = QPushButton(self.topMenu)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setMinimumSize(QSize(0, 45))
        self.pushButton.setStyleSheet(u"background-image: url(:/icons/images/icons/cil-file.png);")

        self.verticalLayout_8.addWidget(self.pushButton)

        self.pr1 = QPushButton(self.topMenu)
        self.pr1.setObjectName(u"pr1")
        sizePolicy1.setHeightForWidth(self.pr1.sizePolicy().hasHeightForWidth())
        self.pr1.setSizePolicy(sizePolicy1)
        self.pr1.setMinimumSize(QSize(0, 45))
        self.pr1.setFont(font)
        self.pr1.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.pr1.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.pr1.setStyleSheet(u"background-image: url(:/icons/images/icons/cil-people.png);")
        self.pr1.setText(u"\u4e2a\u4eba\u6570\u636e")

        self.verticalLayout_8.addWidget(self.pr1)


        self.verticalMenuLayout.addWidget(self.topMenu, 0, Qt.AlignmentFlag.AlignTop)

        self.bottomMenu = QFrame(self.leftMenuFrame)
        self.bottomMenu.setObjectName(u"bottomMenu")
        self.bottomMenu.setFrameShape(QFrame.Shape.NoFrame)
        self.bottomMenu.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_9 = QVBoxLayout(self.bottomMenu)
        self.verticalLayout_9.setSpacing(0)
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.verticalLayout_9.setContentsMargins(0, 0, 0, 0)
        self.toggleLeftBox = QPushButton(self.bottomMenu)
        self.toggleLeftBox.setObjectName(u"toggleLeftBox")
        sizePolicy1.setHeightForWidth(self.toggleLeftBox.sizePolicy().hasHeightForWidth())
        self.toggleLeftBox.setSizePolicy(sizePolicy1)
        self.toggleLeftBox.setMinimumSize(QSize(0, 45))
        self.toggleLeftBox.setFont(font)
        self.toggleLeftBox.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.toggleLeftBox.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.toggleLeftBox.setStyleSheet(u"background-image: url(:/icons/images/icons/icon_settings.png);")

        self.verticalLayout_9.addWidget(self.toggleLeftBox)


        self.verticalMenuLayout.addWidget(self.bottomMenu, 0, Qt.AlignmentFlag.AlignBottom)


        self.verticalLayout_3.addWidget(self.leftMenuFrame)


        self.horizontalLayout_6.addWidget(self.leftMenuBg)

        self.contentBox = QFrame(self.bgApp)
        self.contentBox.setObjectName(u"contentBox")
        self.contentBox.setFrameShape(QFrame.Shape.NoFrame)
        self.contentBox.setFrameShadow(QFrame.Shadow.Raised)
        self.gridLayout_9 = QGridLayout(self.contentBox)
        self.gridLayout_9.setSpacing(0)
        self.gridLayout_9.setObjectName(u"gridLayout_9")
        self.gridLayout_9.setContentsMargins(0, 0, 0, 0)
        self.contentTopBg = QFrame(self.contentBox)
        self.contentTopBg.setObjectName(u"contentTopBg")
        self.contentTopBg.setMinimumSize(QSize(0, 50))
        self.contentTopBg.setMaximumSize(QSize(16777215, 50))
        self.contentTopBg.setFrameShape(QFrame.Shape.NoFrame)
        self.contentTopBg.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout = QHBoxLayout(self.contentTopBg)
        self.horizontalLayout.setSpacing(0)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 10, 0)
        self.leftBox = QFrame(self.contentTopBg)
        self.leftBox.setObjectName(u"leftBox")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.leftBox.sizePolicy().hasHeightForWidth())
        self.leftBox.setSizePolicy(sizePolicy2)
        self.leftBox.setFrameShape(QFrame.Shape.NoFrame)
        self.leftBox.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_3 = QHBoxLayout(self.leftBox)
        self.horizontalLayout_3.setSpacing(0)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.titleRightInfo = QLabel(self.leftBox)
        self.titleRightInfo.setObjectName(u"titleRightInfo")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Expanding)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.titleRightInfo.sizePolicy().hasHeightForWidth())
        self.titleRightInfo.setSizePolicy(sizePolicy3)
        self.titleRightInfo.setMaximumSize(QSize(16777215, 45))
        self.titleRightInfo.setFont(font)
        self.titleRightInfo.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_3.addWidget(self.titleRightInfo)


        self.horizontalLayout.addWidget(self.leftBox)

        self.rightButtons = QFrame(self.contentTopBg)
        self.rightButtons.setObjectName(u"rightButtons")
        self.rightButtons.setMinimumSize(QSize(0, 28))
        self.rightButtons.setFrameShape(QFrame.Shape.NoFrame)
        self.rightButtons.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_2 = QHBoxLayout(self.rightButtons)
        self.horizontalLayout_2.setSpacing(5)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.settingsTopBtn = QPushButton(self.rightButtons)
        self.settingsTopBtn.setObjectName(u"settingsTopBtn")
        self.settingsTopBtn.setMinimumSize(QSize(28, 28))
        self.settingsTopBtn.setMaximumSize(QSize(28, 28))
        self.settingsTopBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        icon = QIcon()
        icon.addFile(u":/icons/images/icons/icon_settings.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.settingsTopBtn.setIcon(icon)
        self.settingsTopBtn.setIconSize(QSize(20, 20))

        self.horizontalLayout_2.addWidget(self.settingsTopBtn)

        self.minimizeAppBtn = QPushButton(self.rightButtons)
        self.minimizeAppBtn.setObjectName(u"minimizeAppBtn")
        self.minimizeAppBtn.setMinimumSize(QSize(28, 28))
        self.minimizeAppBtn.setMaximumSize(QSize(28, 28))
        self.minimizeAppBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        icon1 = QIcon()
        icon1.addFile(u":/icons/images/icons/icon_minimize.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.minimizeAppBtn.setIcon(icon1)
        self.minimizeAppBtn.setIconSize(QSize(20, 20))

        self.horizontalLayout_2.addWidget(self.minimizeAppBtn)

        self.maximizeRestoreAppBtn = QPushButton(self.rightButtons)
        self.maximizeRestoreAppBtn.setObjectName(u"maximizeRestoreAppBtn")
        self.maximizeRestoreAppBtn.setMinimumSize(QSize(28, 28))
        self.maximizeRestoreAppBtn.setMaximumSize(QSize(28, 28))
        font1 = QFont()
        font1.setFamilies([u"Segoe UI"])
        font1.setPointSize(10)
        font1.setBold(False)
        font1.setItalic(False)
        font1.setStyleStrategy(QFont.PreferDefault)
        self.maximizeRestoreAppBtn.setFont(font1)
        self.maximizeRestoreAppBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        icon2 = QIcon()
        icon2.addFile(u":/icons/images/icons/icon_maximize.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.maximizeRestoreAppBtn.setIcon(icon2)
        self.maximizeRestoreAppBtn.setIconSize(QSize(20, 20))

        self.horizontalLayout_2.addWidget(self.maximizeRestoreAppBtn)

        self.closeAppBtn = QPushButton(self.rightButtons)
        self.closeAppBtn.setObjectName(u"closeAppBtn")
        self.closeAppBtn.setMinimumSize(QSize(28, 28))
        self.closeAppBtn.setMaximumSize(QSize(28, 28))
        self.closeAppBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        icon3 = QIcon()
        icon3.addFile(u":/icons/images/icons/icon_close.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.closeAppBtn.setIcon(icon3)
        self.closeAppBtn.setIconSize(QSize(20, 20))

        self.horizontalLayout_2.addWidget(self.closeAppBtn)


        self.horizontalLayout.addWidget(self.rightButtons, 0, Qt.AlignmentFlag.AlignRight)


        self.gridLayout_9.addWidget(self.contentTopBg, 0, 0, 1, 1)

        self.contentBottom = QFrame(self.contentBox)
        self.contentBottom.setObjectName(u"contentBottom")
        self.contentBottom.setFrameShape(QFrame.Shape.NoFrame)
        self.contentBottom.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_13 = QVBoxLayout(self.contentBottom)
        self.verticalLayout_13.setSpacing(0)
        self.verticalLayout_13.setObjectName(u"verticalLayout_13")
        self.verticalLayout_13.setContentsMargins(0, 0, 0, 0)
        self.content = QFrame(self.contentBottom)
        self.content.setObjectName(u"content")
        self.content.setFrameShape(QFrame.Shape.NoFrame)
        self.content.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_4 = QHBoxLayout(self.content)
        self.horizontalLayout_4.setSpacing(0)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.pagesContainer = QFrame(self.content)
        self.pagesContainer.setObjectName(u"pagesContainer")
        sizePolicy.setHeightForWidth(self.pagesContainer.sizePolicy().hasHeightForWidth())
        self.pagesContainer.setSizePolicy(sizePolicy)
        self.pagesContainer.setStyleSheet(u"")
        self.pagesContainer.setFrameShape(QFrame.Shape.NoFrame)
        self.pagesContainer.setFrameShadow(QFrame.Shadow.Raised)
        self.gridLayout_10 = QGridLayout(self.pagesContainer)
        self.gridLayout_10.setObjectName(u"gridLayout_10")
        self.stackedWidget = QStackedWidget(self.pagesContainer)
        self.stackedWidget.setObjectName(u"stackedWidget")
        sizePolicy.setHeightForWidth(self.stackedWidget.sizePolicy().hasHeightForWidth())
        self.stackedWidget.setSizePolicy(sizePolicy)
        self.stackedWidget.setStyleSheet(u"background: transparent;")
        self.home = QWidget()
        self.home.setObjectName(u"home")
        self.home.setStyleSheet(u"\n"
"background-position: center;\n"
"background-repeat: no-repeat;")
        self.gridLayout_8 = QGridLayout(self.home)
        self.gridLayout_8.setObjectName(u"gridLayout_8")
        self.l2 = QLabel(self.home)
        self.l2.setObjectName(u"l2")
        sizePolicy.setHeightForWidth(self.l2.sizePolicy().hasHeightForWidth())
        self.l2.setSizePolicy(sizePolicy)
        self.l2.setMinimumSize(QSize(190, 300))
        self.l2.setMaximumSize(QSize(16777215, 350))
        self.l2.setStyleSheet(u"#l2{\n"
"	border-image: url(:/images/Image/ee83464f3f84b24f86a954999f3ff7ab6fb8005cd98ee96f8.JPG);\n"
"border-radius:15px;\n"
"}")

        self.gridLayout_8.addWidget(self.l2, 1, 0, 1, 1)

        self.l4 = QLabel(self.home)
        self.l4.setObjectName(u"l4")
        sizePolicy.setHeightForWidth(self.l4.sizePolicy().hasHeightForWidth())
        self.l4.setSizePolicy(sizePolicy)
        self.l4.setMinimumSize(QSize(190, 300))
        self.l4.setMaximumSize(QSize(16777215, 350))
        self.l4.setStyleSheet(u"#l4{\n"
"	\n"
"	\n"
"	border-image: url(:/images/Image/7fd3217b2e03a765ed551ff9aa149f008cf921b56a55e2742.JPG);\n"
"     border-radius:15px;\n"
"}")

        self.gridLayout_8.addWidget(self.l4, 1, 2, 1, 1)

        self.l5 = QLabel(self.home)
        self.l5.setObjectName(u"l5")
        sizePolicy.setHeightForWidth(self.l5.sizePolicy().hasHeightForWidth())
        self.l5.setSizePolicy(sizePolicy)
        self.l5.setMinimumSize(QSize(190, 300))
        self.l5.setMaximumSize(QSize(16777215, 350))
        self.l5.setStyleSheet(u"#l5{\n"
"	\n"
"	border-image: url(:/images/Image/3fdfc568bc62da7aa00574091187940536766d8a3744ae922.JPG);\n"
"     border-radius:15px;\n"
"}")

        self.gridLayout_8.addWidget(self.l5, 1, 3, 1, 1)

        self.l3 = QLabel(self.home)
        self.l3.setObjectName(u"l3")
        sizePolicy.setHeightForWidth(self.l3.sizePolicy().hasHeightForWidth())
        self.l3.setSizePolicy(sizePolicy)
        self.l3.setMinimumSize(QSize(190, 300))
        self.l3.setMaximumSize(QSize(16777215, 350))
        self.l3.setStyleSheet(u"#l3{\n"
"	\n"
"	border-image: url(:/images/Image/faccce0fbe2116cc9b495b199267469b531aeaae9d22b9db4.JPG);\n"
"     border-radius:15px;\n"
"}")

        self.gridLayout_8.addWidget(self.l3, 1, 1, 1, 1)

        self.l1 = QLabel(self.home)
        self.l1.setObjectName(u"l1")
        sizePolicy.setHeightForWidth(self.l1.sizePolicy().hasHeightForWidth())
        self.l1.setSizePolicy(sizePolicy)
        self.l1.setMinimumSize(QSize(0, 300))
        self.l1.setStyleSheet(u"#l1{\n"
"	border-image: url(:/images/Image/OIP-C.png);\n"
"border-radius:15px;\n"
"}")

        self.gridLayout_8.addWidget(self.l1, 0, 0, 1, 4)

        self.stackedWidget.addWidget(self.home)
        self.widgets = QWidget()
        self.widgets.setObjectName(u"widgets")
        self.widgets.setStyleSheet(u"b")
        self.verticalLayout = QVBoxLayout(self.widgets)
        self.verticalLayout.setSpacing(10)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(10, 10, 10, 10)
        self.row_2 = QFrame(self.widgets)
        self.row_2.setObjectName(u"row_2")
        self.row_2.setMinimumSize(QSize(0, 150))
        self.row_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.row_2.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_19 = QVBoxLayout(self.row_2)
        self.verticalLayout_19.setObjectName(u"verticalLayout_19")
        self.row_1 = QFrame(self.row_2)
        self.row_1.setObjectName(u"row_1")
        self.row_1.setFrameShape(QFrame.Shape.StyledPanel)
        self.row_1.setFrameShadow(QFrame.Shadow.Raised)
        self.gridLayout_5 = QGridLayout(self.row_1)
        self.gridLayout_5.setObjectName(u"gridLayout_5")
        self.frame_div_content_1 = QFrame(self.row_1)
        self.frame_div_content_1.setObjectName(u"frame_div_content_1")
        self.frame_div_content_1.setMinimumSize(QSize(0, 110))
        self.frame_div_content_1.setMaximumSize(QSize(16777215, 110))
        self.frame_div_content_1.setFrameShape(QFrame.Shape.NoFrame)
        self.frame_div_content_1.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_17 = QVBoxLayout(self.frame_div_content_1)
        self.verticalLayout_17.setSpacing(0)
        self.verticalLayout_17.setObjectName(u"verticalLayout_17")
        self.verticalLayout_17.setContentsMargins(0, 0, 0, 0)
        self.frame_title_wid_1 = QFrame(self.frame_div_content_1)
        self.frame_title_wid_1.setObjectName(u"frame_title_wid_1")
        self.frame_title_wid_1.setMaximumSize(QSize(16777215, 35))
        self.frame_title_wid_1.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_title_wid_1.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_18 = QVBoxLayout(self.frame_title_wid_1)
        self.verticalLayout_18.setObjectName(u"verticalLayout_18")
        self.labelBoxBlenderInstalation = QLabel(self.frame_title_wid_1)
        self.labelBoxBlenderInstalation.setObjectName(u"labelBoxBlenderInstalation")
        sizePolicy4 = QSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Preferred)
        sizePolicy4.setHorizontalStretch(0)
        sizePolicy4.setVerticalStretch(0)
        sizePolicy4.setHeightForWidth(self.labelBoxBlenderInstalation.sizePolicy().hasHeightForWidth())
        self.labelBoxBlenderInstalation.setSizePolicy(sizePolicy4)
        font2 = QFont()
        font2.setFamilies([u"Microsoft YaHei UI"])
        font2.setPointSize(12)
        font2.setBold(True)
        font2.setItalic(False)
        self.labelBoxBlenderInstalation.setFont(font2)
        self.labelBoxBlenderInstalation.setStyleSheet(u"font: 700 12pt \"Microsoft YaHei UI\";")

        self.verticalLayout_18.addWidget(self.labelBoxBlenderInstalation)


        self.verticalLayout_17.addWidget(self.frame_title_wid_1)

        self.frame_content_wid_1 = QFrame(self.frame_div_content_1)
        self.frame_content_wid_1.setObjectName(u"frame_content_wid_1")
        self.frame_content_wid_1.setFrameShape(QFrame.Shape.NoFrame)
        self.frame_content_wid_1.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_9 = QHBoxLayout(self.frame_content_wid_1)
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.gridLayout = QGridLayout()
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(-1, -1, -1, 0)
        self.path = QLineEdit(self.frame_content_wid_1)
        self.path.setObjectName(u"path")
        self.path.setMinimumSize(QSize(0, 30))
        self.path.setStyleSheet(u"background-color: rgb(33, 37, 43);")

        self.gridLayout.addWidget(self.path, 0, 0, 1, 1)

        self.p8 = QPushButton(self.frame_content_wid_1)
        self.p8.setObjectName(u"p8")
        self.p8.setMinimumSize(QSize(150, 30))
        self.p8.setFont(font)
        self.p8.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.p8.setStyleSheet(u"background-color: rgb(52, 59, 72);")
        icon4 = QIcon()
        icon4.addFile(u":/icons/images/icons/cil-folder-open.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.p8.setIcon(icon4)

        self.gridLayout.addWidget(self.p8, 0, 1, 1, 1)


        self.horizontalLayout_9.addLayout(self.gridLayout)


        self.verticalLayout_17.addWidget(self.frame_content_wid_1)


        self.gridLayout_5.addWidget(self.frame_div_content_1, 0, 0, 1, 2)

        self.frame_5 = QFrame(self.row_1)
        self.frame_5.setObjectName(u"frame_5")
        self.frame_5.setMinimumSize(QSize(0, 100))
        self.frame_5.setMaximumSize(QSize(16777215, 16777215))
        self.frame_5.setStyleSheet(u"")
        self.frame_5.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_5.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_16 = QVBoxLayout(self.frame_5)
        self.verticalLayout_16.setObjectName(u"verticalLayout_16")
        self.tb1 = QTextEdit(self.frame_5)
        self.tb1.setObjectName(u"tb1")
        sizePolicy1.setHeightForWidth(self.tb1.sizePolicy().hasHeightForWidth())
        self.tb1.setSizePolicy(sizePolicy1)
        self.tb1.setMaximumSize(QSize(1200, 160))
        self.tb1.setStyleSheet(u" border: 2px solid rgb(71, 71, 71);")
        self.tb1.setReadOnly(True)

        self.verticalLayout_16.addWidget(self.tb1)


        self.gridLayout_5.addWidget(self.frame_5, 1, 1, 1, 1)


        self.verticalLayout_19.addWidget(self.row_1)


        self.verticalLayout.addWidget(self.row_2)

        self.row_3 = QFrame(self.widgets)
        self.row_3.setObjectName(u"row_3")
        self.row_3.setMinimumSize(QSize(0, 150))
        self.row_3.setFrameShape(QFrame.Shape.StyledPanel)
        self.row_3.setFrameShadow(QFrame.Shadow.Raised)
        self.gridLayout_3 = QGridLayout(self.row_3)
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.label = QLabel(self.row_3)
        self.label.setObjectName(u"label")
        sizePolicy5 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy5.setHorizontalStretch(0)
        sizePolicy5.setVerticalStretch(0)
        sizePolicy5.setHeightForWidth(self.label.sizePolicy().hasHeightForWidth())
        self.label.setSizePolicy(sizePolicy5)
        self.label.setMaximumSize(QSize(16777215, 35))
        self.label.setStyleSheet(u"font: 700 12pt \"Microsoft YaHei UI\";")
        self.label.setTextFormat(Qt.TextFormat.PlainText)
        self.label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.label.setWordWrap(False)

        self.gridLayout_3.addWidget(self.label, 1, 0, 1, 1)

        self.frame_2 = QFrame(self.row_3)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setMaximumSize(QSize(16777215, 75))
        self.frame_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_2.setFrameShadow(QFrame.Shadow.Raised)
        self.gridLayout_4 = QGridLayout(self.frame_2)
        self.gridLayout_4.setObjectName(u"gridLayout_4")
        self.p10 = QPushButton(self.frame_2)
        self.p10.setObjectName(u"p10")
        self.p10.setMinimumSize(QSize(0, 30))
        self.p10.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.p10.setStyleSheet(u"background-color: rgb(52, 59, 72);\n"
"gridline-color: rgb(253, 253, 253);")
        icon5 = QIcon(QIcon.fromTheme(QIcon.ThemeIcon.FolderOpen))
        self.p10.setIcon(icon5)

        self.gridLayout_4.addWidget(self.p10, 0, 2, 1, 1)

        self.frame_3 = QFrame(self.frame_2)
        self.frame_3.setObjectName(u"frame_3")
        self.frame_3.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_3.setFrameShadow(QFrame.Shadow.Raised)

        self.gridLayout_4.addWidget(self.frame_3, 1, 0, 1, 1)

        self.frame_4 = QFrame(self.frame_2)
        self.frame_4.setObjectName(u"frame_4")
        self.frame_4.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_4.setFrameShadow(QFrame.Shadow.Raised)

        self.gridLayout_4.addWidget(self.frame_4, 2, 0, 1, 1)

        self.wz = QLineEdit(self.frame_2)
        self.wz.setObjectName(u"wz")
        self.wz.setMinimumSize(QSize(0, 30))
        self.wz.setStyleSheet(u"background-color: rgb(33, 37, 43);")

        self.gridLayout_4.addWidget(self.wz, 0, 0, 1, 1)

        self.p9 = QPushButton(self.frame_2)
        self.p9.setObjectName(u"p9")
        self.p9.setMinimumSize(QSize(0, 30))
        self.p9.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.p9.setStyleSheet(u"background-color: rgb(52, 59, 72);")
        icon6 = QIcon(QIcon.fromTheme(QIcon.ThemeIcon.MailSend))
        self.p9.setIcon(icon6)

        self.gridLayout_4.addWidget(self.p9, 0, 1, 1, 1)


        self.gridLayout_3.addWidget(self.frame_2, 2, 0, 1, 1)

        self.frame = QFrame(self.row_3)
        self.frame.setObjectName(u"frame")
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_21 = QVBoxLayout(self.frame)
        self.verticalLayout_21.setObjectName(u"verticalLayout_21")
        self.label_3 = QLabel(self.frame)
        self.label_3.setObjectName(u"label_3")
        sizePolicy5.setHeightForWidth(self.label_3.sizePolicy().hasHeightForWidth())
        self.label_3.setSizePolicy(sizePolicy5)
        self.label_3.setMaximumSize(QSize(16777215, 35))
        self.label_3.setTextFormat(Qt.TextFormat.PlainText)
        self.label_3.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.label_3.setWordWrap(False)

        self.verticalLayout_21.addWidget(self.label_3)

        self.px = QProgressBar(self.frame)
        self.px.setObjectName(u"px")
        self.px.setValue(0)

        self.verticalLayout_21.addWidget(self.px)

        self.label_2 = QLabel(self.frame)
        self.label_2.setObjectName(u"label_2")
        sizePolicy5.setHeightForWidth(self.label_2.sizePolicy().hasHeightForWidth())
        self.label_2.setSizePolicy(sizePolicy5)
        self.label_2.setMaximumSize(QSize(16777215, 35))
        self.label_2.setTextFormat(Qt.TextFormat.PlainText)
        self.label_2.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.label_2.setWordWrap(False)

        self.verticalLayout_21.addWidget(self.label_2)

        self.textEdit_3 = QTextEdit(self.frame)
        self.textEdit_3.setObjectName(u"textEdit_3")
        self.textEdit_3.setMaximumSize(QSize(16777215, 30))
        self.textEdit_3.setSizeIncrement(QSize(0, 30))
        self.textEdit_3.setStyleSheet(u" border: 2px solid rgb(71, 71, 71);")
        self.textEdit_3.setReadOnly(True)

        self.verticalLayout_21.addWidget(self.textEdit_3)


        self.gridLayout_3.addWidget(self.frame, 3, 0, 1, 1)


        self.verticalLayout.addWidget(self.row_3)

        self.stackedWidget.addWidget(self.widgets)
        self.dynamic = QWidget()
        self.dynamic.setObjectName(u"dynamic")
        self.stackedWidget.addWidget(self.dynamic)
        self.report = QWidget()
        self.report.setObjectName(u"report")
        self.gridLayout_7 = QGridLayout(self.report)
        self.gridLayout_7.setObjectName(u"gridLayout_7")
        self.llb = QLabel(self.report)
        self.llb.setObjectName(u"llb")
        sizePolicy6 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Minimum)
        sizePolicy6.setHorizontalStretch(0)
        sizePolicy6.setVerticalStretch(0)
        sizePolicy6.setHeightForWidth(self.llb.sizePolicy().hasHeightForWidth())
        self.llb.setSizePolicy(sizePolicy6)
        self.llb.setMinimumSize(QSize(60, 60))
        self.llb.setMaximumSize(QSize(60, 60))
        self.llb.setStyleSheet(u"#llb{\n"
"	font: 700 14pt \"\u5fae\u8f6f\u96c5\u9ed1\";\n"
"     border-radius:10px;\n"
"	background-color: rgb(40, 40, 40);\n"
"}")
        self.llb.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.gridLayout_7.addWidget(self.llb, 0, 0, 1, 1)

        self.ll1 = QLabel(self.report)
        self.ll1.setObjectName(u"ll1")
        sizePolicy7 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy7.setHorizontalStretch(0)
        sizePolicy7.setVerticalStretch(0)
        sizePolicy7.setHeightForWidth(self.ll1.sizePolicy().hasHeightForWidth())
        self.ll1.setSizePolicy(sizePolicy7)
        self.ll1.setMinimumSize(QSize(0, 0))
        self.ll1.setMaximumSize(QSize(60, 60))
        self.ll1.setStyleSheet(u"#ll1{\n"
"background-color:rgb(245, 245, 245);\n"
"border-radius:30px;\n"
"\n"
"}")

        self.gridLayout_7.addWidget(self.ll1, 0, 1, 1, 1)

        self.p11 = QPushButton(self.report)
        self.p11.setObjectName(u"p11")
        sizePolicy7.setHeightForWidth(self.p11.sizePolicy().hasHeightForWidth())
        self.p11.setSizePolicy(sizePolicy7)
        self.p11.setMinimumSize(QSize(60, 45))
        self.p11.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.p11.setStyleSheet(u"#p11{background-color: rgb(40, 40, 40);}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"#p11:pressed {\n"
"    \n"
"   \n"
"	background-color: rgb(179, 241, 255);\n"
"    padding-top:10px;\n"
"    padding-left:10px;\n"
"}\n"
"")

        self.gridLayout_7.addWidget(self.p11, 0, 2, 1, 1)

        self.p12 = QPushButton(self.report)
        self.p12.setObjectName(u"p12")
        sizePolicy7.setHeightForWidth(self.p12.sizePolicy().hasHeightForWidth())
        self.p12.setSizePolicy(sizePolicy7)
        self.p12.setMinimumSize(QSize(60, 45))
        self.p12.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.p12.setStyleSheet(u"#p12{background-color: rgb(40, 40, 40);}\n"
"#p12:pressed {\n"
"    \n"
"   \n"
"	background-color: rgb(179, 241, 255);\n"
"    padding-top:10px;\n"
"    padding-left:10px;\n"
"}\n"
"")

        self.gridLayout_7.addWidget(self.p12, 0, 3, 1, 1)

        self.horizontalSpacer_12 = QSpacerItem(368, 20, QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Minimum)

        self.gridLayout_7.addItem(self.horizontalSpacer_12, 0, 4, 1, 1)

        self.p15 = QPushButton(self.report)
        self.p15.setObjectName(u"p15")
        sizePolicy7.setHeightForWidth(self.p15.sizePolicy().hasHeightForWidth())
        self.p15.setSizePolicy(sizePolicy7)
        self.p15.setMinimumSize(QSize(60, 45))
        self.p15.setMaximumSize(QSize(60, 45))
        self.p15.setSizeIncrement(QSize(60, 60))
        self.p15.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.p15.setStyleSheet(u"#p15{background-color: rgb(40, 40, 40);}\n"
"#p15:pressed {\n"
"    \n"
"   \n"
"	background-color: rgb(179, 241, 255);\n"
"    padding-top:10px;\n"
"    padding-left:10px;\n"
"}\n"
"")

        self.gridLayout_7.addWidget(self.p15, 0, 5, 1, 1)

        self.p14 = QPushButton(self.report)
        self.p14.setObjectName(u"p14")
        self.p14.setMinimumSize(QSize(60, 45))
        self.p14.setMaximumSize(QSize(60, 45))
        self.p14.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.p14.setStyleSheet(u"#p14{background-color: rgb(40, 40, 40);}\n"
"#p14:pressed {\n"
"    \n"
"   \n"
"	background-color: rgb(179, 241, 255);\n"
"    padding-top:10px;\n"
"    padding-left:10px;\n"
"}\n"
"")

        self.gridLayout_7.addWidget(self.p14, 0, 6, 1, 1)

        self.js = QTextEdit(self.report)
        self.js.setObjectName(u"js")
        self.js.setStyleSheet(u"#te1{\n"
"	color: rgb(8, 8, 8);\n"
"	font: 700 16pt \"\u5fae\u8f6f\u96c5\u9ed1\";\n"
"text-align:left;\n"
"\n"
"}")
        self.js.setLineWrapMode(QTextEdit.LineWrapMode.WidgetWidth)
        self.js.setReadOnly(True)

        self.gridLayout_7.addWidget(self.js, 1, 0, 1, 7)

        self.stackedWidget.addWidget(self.report)
        self.recommend = QWidget()
        self.recommend.setObjectName(u"recommend")
        self.gridLayout_6 = QGridLayout(self.recommend)
        self.gridLayout_6.setObjectName(u"gridLayout_6")
        self.label_6 = QLabel(self.recommend)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setMinimumSize(QSize(61, 61))
        self.label_6.setMaximumSize(QSize(61, 61))
        self.label_6.setStyleSheet(u"border-image: url(:/images/Image/AiFresh.png);")

        self.gridLayout_6.addWidget(self.label_6, 0, 0, 1, 1)

        self.label_16 = QLabel(self.recommend)
        self.label_16.setObjectName(u"label_16")
        sizePolicy7.setHeightForWidth(self.label_16.sizePolicy().hasHeightForWidth())
        self.label_16.setSizePolicy(sizePolicy7)
        self.label_16.setMinimumSize(QSize(110, 0))

        self.gridLayout_6.addWidget(self.label_16, 0, 1, 1, 1)

        self.pushButton_5 = QPushButton(self.recommend)
        self.pushButton_5.setObjectName(u"pushButton_5")
        sizePolicy7.setHeightForWidth(self.pushButton_5.sizePolicy().hasHeightForWidth())
        self.pushButton_5.setSizePolicy(sizePolicy7)
        self.pushButton_5.setMinimumSize(QSize(75, 24))

        self.gridLayout_6.addWidget(self.pushButton_5, 0, 2, 1, 1)

        self.horizontalSpacer = QSpacerItem(280, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_6.addItem(self.horizontalSpacer, 0, 3, 1, 1)

        self.label_12 = QLabel(self.recommend)
        self.label_12.setObjectName(u"label_12")
        self.label_12.setMinimumSize(QSize(61, 61))
        self.label_12.setMaximumSize(QSize(61, 61))
        self.label_12.setStyleSheet(u"border-image: url(:/images/Image/Mori Journal.png);")

        self.gridLayout_6.addWidget(self.label_12, 0, 4, 1, 1)

        self.label_28 = QLabel(self.recommend)
        self.label_28.setObjectName(u"label_28")
        sizePolicy7.setHeightForWidth(self.label_28.sizePolicy().hasHeightForWidth())
        self.label_28.setSizePolicy(sizePolicy7)
        self.label_28.setMinimumSize(QSize(110, 0))

        self.gridLayout_6.addWidget(self.label_28, 0, 5, 1, 1)

        self.pushButton_14 = QPushButton(self.recommend)
        self.pushButton_14.setObjectName(u"pushButton_14")
        sizePolicy7.setHeightForWidth(self.pushButton_14.sizePolicy().hasHeightForWidth())
        self.pushButton_14.setSizePolicy(sizePolicy7)
        self.pushButton_14.setMinimumSize(QSize(75, 24))

        self.gridLayout_6.addWidget(self.pushButton_14, 0, 7, 1, 2)

        self.label_7 = QLabel(self.recommend)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setMinimumSize(QSize(61, 61))
        self.label_7.setMaximumSize(QSize(61, 61))
        self.label_7.setStyleSheet(u"border-image: url(:/images/Image/Compass.png);")

        self.gridLayout_6.addWidget(self.label_7, 1, 0, 1, 1)

        self.label_23 = QLabel(self.recommend)
        self.label_23.setObjectName(u"label_23")
        sizePolicy7.setHeightForWidth(self.label_23.sizePolicy().hasHeightForWidth())
        self.label_23.setSizePolicy(sizePolicy7)
        self.label_23.setMinimumSize(QSize(110, 0))

        self.gridLayout_6.addWidget(self.label_23, 1, 1, 1, 1)

        self.pushButton_6 = QPushButton(self.recommend)
        self.pushButton_6.setObjectName(u"pushButton_6")
        sizePolicy7.setHeightForWidth(self.pushButton_6.sizePolicy().hasHeightForWidth())
        self.pushButton_6.setSizePolicy(sizePolicy7)
        self.pushButton_6.setMinimumSize(QSize(75, 24))

        self.gridLayout_6.addWidget(self.pushButton_6, 1, 2, 1, 1)

        self.horizontalSpacer_2 = QSpacerItem(280, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_6.addItem(self.horizontalSpacer_2, 1, 3, 1, 1)

        self.label_22 = QLabel(self.recommend)
        self.label_22.setObjectName(u"label_22")
        self.label_22.setMinimumSize(QSize(61, 61))
        self.label_22.setMaximumSize(QSize(61, 61))
        self.label_22.setStyleSheet(u"border-image: url(:/images/Image/NetEase News.png);")

        self.gridLayout_6.addWidget(self.label_22, 1, 4, 1, 1)

        self.label_30 = QLabel(self.recommend)
        self.label_30.setObjectName(u"label_30")
        sizePolicy7.setHeightForWidth(self.label_30.sizePolicy().hasHeightForWidth())
        self.label_30.setSizePolicy(sizePolicy7)
        self.label_30.setMinimumSize(QSize(110, 0))

        self.gridLayout_6.addWidget(self.label_30, 1, 5, 1, 1)

        self.pushButton_13 = QPushButton(self.recommend)
        self.pushButton_13.setObjectName(u"pushButton_13")
        sizePolicy7.setHeightForWidth(self.pushButton_13.sizePolicy().hasHeightForWidth())
        self.pushButton_13.setSizePolicy(sizePolicy7)
        self.pushButton_13.setMinimumSize(QSize(75, 24))

        self.gridLayout_6.addWidget(self.pushButton_13, 1, 7, 1, 2)

        self.label_8 = QLabel(self.recommend)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setMinimumSize(QSize(61, 61))
        self.label_8.setMaximumSize(QSize(61, 61))
        self.label_8.setStyleSheet(u"border-image: url(:/images/Image/DWG FastView.png);")

        self.gridLayout_6.addWidget(self.label_8, 2, 0, 1, 1)

        self.label_24 = QLabel(self.recommend)
        self.label_24.setObjectName(u"label_24")
        sizePolicy7.setHeightForWidth(self.label_24.sizePolicy().hasHeightForWidth())
        self.label_24.setSizePolicy(sizePolicy7)
        self.label_24.setMinimumSize(QSize(110, 0))

        self.gridLayout_6.addWidget(self.label_24, 2, 1, 1, 1)

        self.pushButton_8 = QPushButton(self.recommend)
        self.pushButton_8.setObjectName(u"pushButton_8")
        sizePolicy7.setHeightForWidth(self.pushButton_8.sizePolicy().hasHeightForWidth())
        self.pushButton_8.setSizePolicy(sizePolicy7)
        self.pushButton_8.setMinimumSize(QSize(75, 24))

        self.gridLayout_6.addWidget(self.pushButton_8, 2, 2, 1, 1)

        self.horizontalSpacer_3 = QSpacerItem(280, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_6.addItem(self.horizontalSpacer_3, 2, 3, 1, 1)

        self.label_21 = QLabel(self.recommend)
        self.label_21.setObjectName(u"label_21")
        self.label_21.setMinimumSize(QSize(61, 61))
        self.label_21.setMaximumSize(QSize(61, 61))
        self.label_21.setStyleSheet(u"border-image: url(:/images/Image/Pitu.png);")

        self.gridLayout_6.addWidget(self.label_21, 2, 4, 1, 1)

        self.label_31 = QLabel(self.recommend)
        self.label_31.setObjectName(u"label_31")
        sizePolicy7.setHeightForWidth(self.label_31.sizePolicy().hasHeightForWidth())
        self.label_31.setSizePolicy(sizePolicy7)
        self.label_31.setMinimumSize(QSize(110, 0))

        self.gridLayout_6.addWidget(self.label_31, 2, 5, 1, 2)

        self.pushButton_15 = QPushButton(self.recommend)
        self.pushButton_15.setObjectName(u"pushButton_15")
        sizePolicy7.setHeightForWidth(self.pushButton_15.sizePolicy().hasHeightForWidth())
        self.pushButton_15.setSizePolicy(sizePolicy7)
        self.pushButton_15.setMinimumSize(QSize(75, 24))

        self.gridLayout_6.addWidget(self.pushButton_15, 2, 7, 1, 2)

        self.label_10 = QLabel(self.recommend)
        self.label_10.setObjectName(u"label_10")
        self.label_10.setMinimumSize(QSize(61, 61))
        self.label_10.setMaximumSize(QSize(61, 61))
        self.label_10.setStyleSheet(u"border-image: url(:/images/Image/FiiNote.png);")

        self.gridLayout_6.addWidget(self.label_10, 3, 0, 1, 1)

        self.label_25 = QLabel(self.recommend)
        self.label_25.setObjectName(u"label_25")
        sizePolicy7.setHeightForWidth(self.label_25.sizePolicy().hasHeightForWidth())
        self.label_25.setSizePolicy(sizePolicy7)
        self.label_25.setMinimumSize(QSize(110, 0))

        self.gridLayout_6.addWidget(self.label_25, 3, 1, 1, 1)

        self.pushButton_7 = QPushButton(self.recommend)
        self.pushButton_7.setObjectName(u"pushButton_7")
        sizePolicy7.setHeightForWidth(self.pushButton_7.sizePolicy().hasHeightForWidth())
        self.pushButton_7.setSizePolicy(sizePolicy7)
        self.pushButton_7.setMinimumSize(QSize(75, 24))

        self.gridLayout_6.addWidget(self.pushButton_7, 3, 2, 1, 1)

        self.horizontalSpacer_4 = QSpacerItem(283, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_6.addItem(self.horizontalSpacer_4, 3, 3, 1, 1)

        self.label_20 = QLabel(self.recommend)
        self.label_20.setObjectName(u"label_20")
        self.label_20.setMinimumSize(QSize(61, 61))
        self.label_20.setMaximumSize(QSize(61, 61))
        self.label_20.setStyleSheet(u"border-image: url(:/images/Image/QQ.png);")

        self.gridLayout_6.addWidget(self.label_20, 3, 4, 1, 1)

        self.label_32 = QLabel(self.recommend)
        self.label_32.setObjectName(u"label_32")
        sizePolicy7.setHeightForWidth(self.label_32.sizePolicy().hasHeightForWidth())
        self.label_32.setSizePolicy(sizePolicy7)
        self.label_32.setMinimumSize(QSize(110, 0))

        self.gridLayout_6.addWidget(self.label_32, 3, 5, 1, 3)

        self.pushButton_16 = QPushButton(self.recommend)
        self.pushButton_16.setObjectName(u"pushButton_16")
        sizePolicy7.setHeightForWidth(self.pushButton_16.sizePolicy().hasHeightForWidth())
        self.pushButton_16.setSizePolicy(sizePolicy7)
        self.pushButton_16.setMinimumSize(QSize(75, 24))

        self.gridLayout_6.addWidget(self.pushButton_16, 3, 8, 1, 1)

        self.label_11 = QLabel(self.recommend)
        self.label_11.setObjectName(u"label_11")
        self.label_11.setMinimumSize(QSize(61, 61))
        self.label_11.setMaximumSize(QSize(61, 61))
        self.label_11.setStyleSheet(u"border-image: url(:/images/Image/HryFine.png);")

        self.gridLayout_6.addWidget(self.label_11, 4, 0, 1, 1)

        self.label_66 = QLabel(self.recommend)
        self.label_66.setObjectName(u"label_66")

        self.gridLayout_6.addWidget(self.label_66, 4, 1, 1, 1)

        self.pushButton_10 = QPushButton(self.recommend)
        self.pushButton_10.setObjectName(u"pushButton_10")
        sizePolicy7.setHeightForWidth(self.pushButton_10.sizePolicy().hasHeightForWidth())
        self.pushButton_10.setSizePolicy(sizePolicy7)
        self.pushButton_10.setMinimumSize(QSize(75, 24))

        self.gridLayout_6.addWidget(self.pushButton_10, 4, 2, 1, 1)

        self.horizontalSpacer_5 = QSpacerItem(280, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_6.addItem(self.horizontalSpacer_5, 4, 3, 1, 1)

        self.label_19 = QLabel(self.recommend)
        self.label_19.setObjectName(u"label_19")
        self.label_19.setMinimumSize(QSize(61, 61))
        self.label_19.setMaximumSize(QSize(61, 61))
        self.label_19.setStyleSheet(u"border-image: url(:/images/Image/QQ\u97f3\u4e50.png);")

        self.gridLayout_6.addWidget(self.label_19, 4, 4, 1, 1)

        self.label_33 = QLabel(self.recommend)
        self.label_33.setObjectName(u"label_33")
        sizePolicy7.setHeightForWidth(self.label_33.sizePolicy().hasHeightForWidth())
        self.label_33.setSizePolicy(sizePolicy7)
        self.label_33.setMinimumSize(QSize(110, 0))

        self.gridLayout_6.addWidget(self.label_33, 4, 5, 1, 2)

        self.pushButton_18 = QPushButton(self.recommend)
        self.pushButton_18.setObjectName(u"pushButton_18")
        sizePolicy7.setHeightForWidth(self.pushButton_18.sizePolicy().hasHeightForWidth())
        self.pushButton_18.setSizePolicy(sizePolicy7)
        self.pushButton_18.setMinimumSize(QSize(75, 24))

        self.gridLayout_6.addWidget(self.pushButton_18, 4, 7, 1, 2)

        self.label_9 = QLabel(self.recommend)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setMinimumSize(QSize(61, 61))
        self.label_9.setMaximumSize(QSize(61, 61))
        self.label_9.setStyleSheet(u"border-image: url(:/images/Image/Ifeng_News.png);")

        self.gridLayout_6.addWidget(self.label_9, 5, 0, 1, 1)

        self.label_26 = QLabel(self.recommend)
        self.label_26.setObjectName(u"label_26")
        sizePolicy7.setHeightForWidth(self.label_26.sizePolicy().hasHeightForWidth())
        self.label_26.setSizePolicy(sizePolicy7)
        self.label_26.setMinimumSize(QSize(110, 0))

        self.gridLayout_6.addWidget(self.label_26, 5, 1, 1, 1)

        self.pushButton_11 = QPushButton(self.recommend)
        self.pushButton_11.setObjectName(u"pushButton_11")
        sizePolicy7.setHeightForWidth(self.pushButton_11.sizePolicy().hasHeightForWidth())
        self.pushButton_11.setSizePolicy(sizePolicy7)
        self.pushButton_11.setMinimumSize(QSize(75, 24))

        self.gridLayout_6.addWidget(self.pushButton_11, 5, 2, 1, 1)

        self.horizontalSpacer_6 = QSpacerItem(280, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_6.addItem(self.horizontalSpacer_6, 5, 3, 1, 1)

        self.label_18 = QLabel(self.recommend)
        self.label_18.setObjectName(u"label_18")
        self.label_18.setMinimumSize(QSize(61, 61))
        self.label_18.setMaximumSize(QSize(61, 61))
        self.label_18.setStyleSheet(u"border-image: url(:/images/Image/Migu Video.png);")

        self.gridLayout_6.addWidget(self.label_18, 5, 4, 1, 1)

        self.label_34 = QLabel(self.recommend)
        self.label_34.setObjectName(u"label_34")
        sizePolicy7.setHeightForWidth(self.label_34.sizePolicy().hasHeightForWidth())
        self.label_34.setSizePolicy(sizePolicy7)
        self.label_34.setMinimumSize(QSize(110, 0))

        self.gridLayout_6.addWidget(self.label_34, 5, 5, 1, 2)

        self.pushButton_17 = QPushButton(self.recommend)
        self.pushButton_17.setObjectName(u"pushButton_17")
        sizePolicy7.setHeightForWidth(self.pushButton_17.sizePolicy().hasHeightForWidth())
        self.pushButton_17.setSizePolicy(sizePolicy7)
        self.pushButton_17.setMinimumSize(QSize(75, 24))

        self.gridLayout_6.addWidget(self.pushButton_17, 5, 7, 1, 2)

        self.label_14 = QLabel(self.recommend)
        self.label_14.setObjectName(u"label_14")
        self.label_14.setMinimumSize(QSize(61, 61))
        self.label_14.setMaximumSize(QSize(61, 61))
        self.label_14.setStyleSheet(u"border-image: url(:/images/Image/LOFTER.png);")

        self.gridLayout_6.addWidget(self.label_14, 6, 0, 1, 1)

        self.label_27 = QLabel(self.recommend)
        self.label_27.setObjectName(u"label_27")
        sizePolicy7.setHeightForWidth(self.label_27.sizePolicy().hasHeightForWidth())
        self.label_27.setSizePolicy(sizePolicy7)
        self.label_27.setMinimumSize(QSize(110, 0))

        self.gridLayout_6.addWidget(self.label_27, 6, 1, 1, 1)

        self.pushButton_9 = QPushButton(self.recommend)
        self.pushButton_9.setObjectName(u"pushButton_9")
        sizePolicy7.setHeightForWidth(self.pushButton_9.sizePolicy().hasHeightForWidth())
        self.pushButton_9.setSizePolicy(sizePolicy7)
        self.pushButton_9.setMinimumSize(QSize(75, 24))

        self.gridLayout_6.addWidget(self.pushButton_9, 6, 2, 1, 1)

        self.horizontalSpacer_7 = QSpacerItem(280, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_6.addItem(self.horizontalSpacer_7, 6, 3, 1, 1)

        self.label_15 = QLabel(self.recommend)
        self.label_15.setObjectName(u"label_15")
        self.label_15.setMinimumSize(QSize(61, 61))
        self.label_15.setMaximumSize(QSize(61, 61))
        self.label_15.setStyleSheet(u"border-image: url(:/images/Image/\u533b\u751f\u5708.png);")

        self.gridLayout_6.addWidget(self.label_15, 6, 4, 1, 1)

        self.label_35 = QLabel(self.recommend)
        self.label_35.setObjectName(u"label_35")
        sizePolicy7.setHeightForWidth(self.label_35.sizePolicy().hasHeightForWidth())
        self.label_35.setSizePolicy(sizePolicy7)
        self.label_35.setMinimumSize(QSize(110, 0))

        self.gridLayout_6.addWidget(self.label_35, 6, 5, 1, 1)

        self.pushButton_19 = QPushButton(self.recommend)
        self.pushButton_19.setObjectName(u"pushButton_19")
        sizePolicy7.setHeightForWidth(self.pushButton_19.sizePolicy().hasHeightForWidth())
        self.pushButton_19.setSizePolicy(sizePolicy7)
        self.pushButton_19.setMinimumSize(QSize(75, 24))

        self.gridLayout_6.addWidget(self.pushButton_19, 6, 6, 1, 3)

        self.label_13 = QLabel(self.recommend)
        self.label_13.setObjectName(u"label_13")
        self.label_13.setMinimumSize(QSize(61, 61))
        self.label_13.setMaximumSize(QSize(61, 61))
        self.label_13.setStyleSheet(u"border-image: url(:/images/Image/\u60e0\u519c\u7f51.png);")

        self.gridLayout_6.addWidget(self.label_13, 7, 0, 1, 1)

        self.label_29 = QLabel(self.recommend)
        self.label_29.setObjectName(u"label_29")
        sizePolicy7.setHeightForWidth(self.label_29.sizePolicy().hasHeightForWidth())
        self.label_29.setSizePolicy(sizePolicy7)
        self.label_29.setMinimumSize(QSize(110, 0))

        self.gridLayout_6.addWidget(self.label_29, 7, 1, 1, 1)

        self.pushButton_12 = QPushButton(self.recommend)
        self.pushButton_12.setObjectName(u"pushButton_12")
        sizePolicy7.setHeightForWidth(self.pushButton_12.sizePolicy().hasHeightForWidth())
        self.pushButton_12.setSizePolicy(sizePolicy7)
        self.pushButton_12.setMinimumSize(QSize(75, 24))

        self.gridLayout_6.addWidget(self.pushButton_12, 7, 2, 1, 1)

        self.horizontalSpacer_8 = QSpacerItem(280, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_6.addItem(self.horizontalSpacer_8, 7, 3, 1, 1)

        self.label_17 = QLabel(self.recommend)
        self.label_17.setObjectName(u"label_17")
        self.label_17.setMinimumSize(QSize(61, 61))
        self.label_17.setMaximumSize(QSize(61, 61))
        self.label_17.setStyleSheet(u"border-image: url(:/images/Image/\u8292\u679cTV.png);")

        self.gridLayout_6.addWidget(self.label_17, 7, 4, 1, 1)

        self.label_36 = QLabel(self.recommend)
        self.label_36.setObjectName(u"label_36")
        sizePolicy7.setHeightForWidth(self.label_36.sizePolicy().hasHeightForWidth())
        self.label_36.setSizePolicy(sizePolicy7)
        self.label_36.setMinimumSize(QSize(110, 0))

        self.gridLayout_6.addWidget(self.label_36, 7, 5, 1, 1)

        self.pushButton_20 = QPushButton(self.recommend)
        self.pushButton_20.setObjectName(u"pushButton_20")
        sizePolicy7.setHeightForWidth(self.pushButton_20.sizePolicy().hasHeightForWidth())
        self.pushButton_20.setSizePolicy(sizePolicy7)
        self.pushButton_20.setMinimumSize(QSize(75, 24))

        self.gridLayout_6.addWidget(self.pushButton_20, 7, 6, 1, 3)

        self.stackedWidget.addWidget(self.recommend)
        self.history = QWidget()
        self.history.setObjectName(u"history")
        self.gridLayout_2 = QGridLayout(self.history)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.horizontalSpacer_11 = QSpacerItem(65, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_2.addItem(self.horizontalSpacer_11, 0, 5, 1, 1)

        self.horizontalSpacer_13 = QSpacerItem(66, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_2.addItem(self.horizontalSpacer_13, 0, 7, 1, 1)

        self.horizontalSpacer_9 = QSpacerItem(66, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_2.addItem(self.horizontalSpacer_9, 0, 1, 1, 1)

        self.horizontalSpacer_10 = QSpacerItem(66, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_2.addItem(self.horizontalSpacer_10, 0, 3, 1, 1)

        self.wp1 = QPushButton(self.history)
        self.wp1.setObjectName(u"wp1")
        self.wp1.setMinimumSize(QSize(100, 45))
        self.wp1.setMaximumSize(QSize(100, 45))
        self.wp1.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.wp1.setStyleSheet(u"#wp1{background-color: rgb(40, 40, 40);}\n"
"#wp1:pressed {\n"
"	\n"
"    \n"
"   \n"
"	background-color: rgb(179, 241, 255);\n"
"    padding-top:10px;\n"
"    padding-left:10px;\n"
"}\n"
"")

        self.gridLayout_2.addWidget(self.wp1, 0, 0, 1, 1)

        self.wp2 = QPushButton(self.history)
        self.wp2.setObjectName(u"wp2")
        self.wp2.setMinimumSize(QSize(100, 45))
        self.wp2.setMaximumSize(QSize(100, 45))
        self.wp2.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.wp2.setStyleSheet(u"#wp2{background-color: rgb(40, 40, 40);}\n"
"#wp2:pressed {\n"
"    \n"
"   \n"
"	background-color: rgb(179, 241, 255);\n"
"    padding-top:10px;\n"
"    padding-left:10px;\n"
"}\n"
"")

        self.gridLayout_2.addWidget(self.wp2, 0, 2, 1, 1)

        self.db = QPushButton(self.history)
        self.db.setObjectName(u"db")
        self.db.setMinimumSize(QSize(100, 45))
        self.db.setMaximumSize(QSize(100, 45))
        self.db.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.db.setStyleSheet(u"#db{background-color: rgb(40, 40, 40);}\n"
"#db:pressed {\n"
"    \n"
"   \n"
"	background-color: rgb(179, 241, 255);\n"
"    padding-top:10px;\n"
"    padding-left:10px;\n"
"}\n"
"")

        self.gridLayout_2.addWidget(self.db, 0, 8, 1, 1)

        self.wp3 = QPushButton(self.history)
        self.wp3.setObjectName(u"wp3")
        self.wp3.setMinimumSize(QSize(100, 45))
        self.wp3.setMaximumSize(QSize(100, 45))
        self.wp3.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.wp3.setStyleSheet(u"#wp3{background-color: rgb(40, 40, 40);}\n"
"#wp3:pressed {\n"
"    \n"
"   \n"
"	background-color: rgb(179, 241, 255);\n"
"    padding-top:10px;\n"
"    padding-left:10px;\n"
"}\n"
"")

        self.gridLayout_2.addWidget(self.wp3, 0, 4, 1, 1)

        self.dh = QPushButton(self.history)
        self.dh.setObjectName(u"dh")
        self.dh.setMinimumSize(QSize(100, 45))
        self.dh.setMaximumSize(QSize(100, 45))
        self.dh.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.dh.setStyleSheet(u"#dh{background-color: rgb(40, 40, 40);}\n"
"#dh:pressed {\n"
"    \n"
"   \n"
"	background-color: rgb(179, 241, 255);\n"
"    padding-top:10px;\n"
"    padding-left:10px;\n"
"}\n"
"")

        self.gridLayout_2.addWidget(self.dh, 0, 6, 1, 1)

        self.ss1 = QStackedWidget(self.history)
        self.ss1.setObjectName(u"ss1")
        sizePolicy.setHeightForWidth(self.ss1.sizePolicy().hasHeightForWidth())
        self.ss1.setSizePolicy(sizePolicy)
        self.ls = QWidget()
        self.ls.setObjectName(u"ls")
        self.gridLayout_11 = QGridLayout(self.ls)
        self.gridLayout_11.setObjectName(u"gridLayout_11")
        self.tw1 = QTableWidget(self.ls)
        if (self.tw1.columnCount() < 9):
            self.tw1.setColumnCount(9)
        __qtablewidgetitem = QTableWidgetItem()
        self.tw1.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tw1.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tw1.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tw1.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tw1.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.tw1.setHorizontalHeaderItem(5, __qtablewidgetitem5)
        __qtablewidgetitem6 = QTableWidgetItem()
        self.tw1.setHorizontalHeaderItem(6, __qtablewidgetitem6)
        __qtablewidgetitem7 = QTableWidgetItem()
        self.tw1.setHorizontalHeaderItem(7, __qtablewidgetitem7)
        __qtablewidgetitem8 = QTableWidgetItem()
        self.tw1.setHorizontalHeaderItem(8, __qtablewidgetitem8)
        self.tw1.setObjectName(u"tw1")
        self.tw1.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.tw1.setStyleSheet(u"border-radius:15px;\n"
"")

        self.gridLayout_11.addWidget(self.tw1, 0, 0, 1, 1)

        self.ss1.addWidget(self.ls)
        self.black_page = QWidget()
        self.black_page.setObjectName(u"black_page")
        self.tw2 = QTableWidget(self.black_page)
        if (self.tw2.columnCount() < 9):
            self.tw2.setColumnCount(9)
        __qtablewidgetitem9 = QTableWidgetItem()
        self.tw2.setHorizontalHeaderItem(0, __qtablewidgetitem9)
        __qtablewidgetitem10 = QTableWidgetItem()
        self.tw2.setHorizontalHeaderItem(1, __qtablewidgetitem10)
        __qtablewidgetitem11 = QTableWidgetItem()
        self.tw2.setHorizontalHeaderItem(2, __qtablewidgetitem11)
        __qtablewidgetitem12 = QTableWidgetItem()
        self.tw2.setHorizontalHeaderItem(3, __qtablewidgetitem12)
        __qtablewidgetitem13 = QTableWidgetItem()
        self.tw2.setHorizontalHeaderItem(4, __qtablewidgetitem13)
        __qtablewidgetitem14 = QTableWidgetItem()
        self.tw2.setHorizontalHeaderItem(5, __qtablewidgetitem14)
        __qtablewidgetitem15 = QTableWidgetItem()
        self.tw2.setHorizontalHeaderItem(6, __qtablewidgetitem15)
        __qtablewidgetitem16 = QTableWidgetItem()
        self.tw2.setHorizontalHeaderItem(7, __qtablewidgetitem16)
        __qtablewidgetitem17 = QTableWidgetItem()
        self.tw2.setHorizontalHeaderItem(8, __qtablewidgetitem17)
        self.tw2.setObjectName(u"tw2")
        self.tw2.setGeometry(QRect(0, 0, 961, 641))
        self.ss1.addWidget(self.black_page)
        self.white_page = QWidget()
        self.white_page.setObjectName(u"white_page")
        self.tw3 = QTableWidget(self.white_page)
        if (self.tw3.columnCount() < 9):
            self.tw3.setColumnCount(9)
        __qtablewidgetitem18 = QTableWidgetItem()
        self.tw3.setHorizontalHeaderItem(0, __qtablewidgetitem18)
        __qtablewidgetitem19 = QTableWidgetItem()
        self.tw3.setHorizontalHeaderItem(1, __qtablewidgetitem19)
        __qtablewidgetitem20 = QTableWidgetItem()
        self.tw3.setHorizontalHeaderItem(2, __qtablewidgetitem20)
        __qtablewidgetitem21 = QTableWidgetItem()
        self.tw3.setHorizontalHeaderItem(3, __qtablewidgetitem21)
        __qtablewidgetitem22 = QTableWidgetItem()
        self.tw3.setHorizontalHeaderItem(4, __qtablewidgetitem22)
        __qtablewidgetitem23 = QTableWidgetItem()
        self.tw3.setHorizontalHeaderItem(5, __qtablewidgetitem23)
        __qtablewidgetitem24 = QTableWidgetItem()
        self.tw3.setHorizontalHeaderItem(6, __qtablewidgetitem24)
        __qtablewidgetitem25 = QTableWidgetItem()
        self.tw3.setHorizontalHeaderItem(7, __qtablewidgetitem25)
        __qtablewidgetitem26 = QTableWidgetItem()
        self.tw3.setHorizontalHeaderItem(8, __qtablewidgetitem26)
        self.tw3.setObjectName(u"tw3")
        self.tw3.setGeometry(QRect(0, 0, 971, 641))
        self.ss1.addWidget(self.white_page)

        self.gridLayout_2.addWidget(self.ss1, 1, 0, 1, 9)

        self.stackedWidget.addWidget(self.history)

        self.gridLayout_10.addWidget(self.stackedWidget, 0, 0, 1, 1)


        self.horizontalLayout_4.addWidget(self.pagesContainer)

        self.extraRightBox = QFrame(self.content)
        self.extraRightBox.setObjectName(u"extraRightBox")
        self.extraRightBox.setMinimumSize(QSize(0, 0))
        self.extraRightBox.setMaximumSize(QSize(0, 16777215))
        self.extraRightBox.setFrameShape(QFrame.Shape.NoFrame)
        self.extraRightBox.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_7 = QVBoxLayout(self.extraRightBox)
        self.verticalLayout_7.setSpacing(0)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.verticalLayout_7.setContentsMargins(0, 0, 0, 0)
        self.themeSettingsTopDetail = QFrame(self.extraRightBox)
        self.themeSettingsTopDetail.setObjectName(u"themeSettingsTopDetail")
        self.themeSettingsTopDetail.setMaximumSize(QSize(16777215, 3))
        self.themeSettingsTopDetail.setFrameShape(QFrame.Shape.NoFrame)
        self.themeSettingsTopDetail.setFrameShadow(QFrame.Shadow.Raised)

        self.verticalLayout_7.addWidget(self.themeSettingsTopDetail)

        self.contentSettings = QFrame(self.extraRightBox)
        self.contentSettings.setObjectName(u"contentSettings")
        self.contentSettings.setFrameShape(QFrame.Shape.NoFrame)
        self.contentSettings.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_6 = QVBoxLayout(self.contentSettings)
        self.verticalLayout_6.setSpacing(0)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.verticalLayout_6.setContentsMargins(0, 0, 0, 0)
        self.topMenus = QFrame(self.contentSettings)
        self.topMenus.setObjectName(u"topMenus")
        self.topMenus.setMaximumSize(QSize(16777215, 135))
        self.topMenus.setFrameShape(QFrame.Shape.NoFrame)
        self.topMenus.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_2 = QVBoxLayout(self.topMenus)
        self.verticalLayout_2.setSpacing(0)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.change_hei = QPushButton(self.topMenus)
        self.change_hei.setObjectName(u"change_hei")
        sizePolicy1.setHeightForWidth(self.change_hei.sizePolicy().hasHeightForWidth())
        self.change_hei.setSizePolicy(sizePolicy1)
        self.change_hei.setMinimumSize(QSize(0, 45))
        self.change_hei.setFont(font)
        self.change_hei.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.change_hei.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.change_hei.setStyleSheet(u"background-image: url(:/icons/images/icons/cil-moon.png);")

        self.verticalLayout_2.addWidget(self.change_hei)

        self.fk = QPushButton(self.topMenus)
        self.fk.setObjectName(u"fk")
        sizePolicy1.setHeightForWidth(self.fk.sizePolicy().hasHeightForWidth())
        self.fk.setSizePolicy(sizePolicy1)
        self.fk.setMinimumSize(QSize(0, 45))
        self.fk.setFont(font)
        self.fk.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.fk.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.fk.setStyleSheet(u"background-image: url(:/icons/images/icons/cil-meh.png);")

        self.verticalLayout_2.addWidget(self.fk)


        self.verticalLayout_6.addWidget(self.topMenus)


        self.verticalLayout_7.addWidget(self.contentSettings)


        self.horizontalLayout_4.addWidget(self.extraRightBox)


        self.verticalLayout_13.addWidget(self.content)

        self.bottomBar = QFrame(self.contentBottom)
        self.bottomBar.setObjectName(u"bottomBar")
        self.bottomBar.setMinimumSize(QSize(0, 22))
        self.bottomBar.setMaximumSize(QSize(16777215, 22))
        self.bottomBar.setFrameShape(QFrame.Shape.NoFrame)
        self.bottomBar.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_5 = QHBoxLayout(self.bottomBar)
        self.horizontalLayout_5.setSpacing(0)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.horizontalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.creditsLabel = QLabel(self.bottomBar)
        self.creditsLabel.setObjectName(u"creditsLabel")
        self.creditsLabel.setMaximumSize(QSize(16777215, 16))
        font3 = QFont()
        font3.setFamilies([u"Segoe UI"])
        font3.setBold(False)
        font3.setItalic(False)
        self.creditsLabel.setFont(font3)
        self.creditsLabel.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_5.addWidget(self.creditsLabel)

        self.version = QLabel(self.bottomBar)
        self.version.setObjectName(u"version")
        self.version.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_5.addWidget(self.version)

        self.frame_size_grip = QFrame(self.bottomBar)
        self.frame_size_grip.setObjectName(u"frame_size_grip")
        self.frame_size_grip.setMinimumSize(QSize(20, 0))
        self.frame_size_grip.setMaximumSize(QSize(20, 16777215))
        self.frame_size_grip.setFrameShape(QFrame.Shape.NoFrame)
        self.frame_size_grip.setFrameShadow(QFrame.Shadow.Raised)

        self.horizontalLayout_5.addWidget(self.frame_size_grip)


        self.verticalLayout_13.addWidget(self.bottomBar)


        self.gridLayout_9.addWidget(self.contentBottom, 1, 0, 1, 1)


        self.horizontalLayout_6.addWidget(self.contentBox)

        self.extraLeftBox = QFrame(self.bgApp)
        self.extraLeftBox.setObjectName(u"extraLeftBox")
        self.extraLeftBox.setMinimumSize(QSize(0, 0))
        self.extraLeftBox.setMaximumSize(QSize(0, 16777215))
        self.extraLeftBox.setFrameShape(QFrame.Shape.NoFrame)
        self.extraLeftBox.setFrameShadow(QFrame.Shadow.Raised)
        self.extraColumLayout = QVBoxLayout(self.extraLeftBox)
        self.extraColumLayout.setSpacing(0)
        self.extraColumLayout.setObjectName(u"extraColumLayout")
        self.extraColumLayout.setContentsMargins(0, 0, 0, 0)
        self.extraTopBg = QFrame(self.extraLeftBox)
        self.extraTopBg.setObjectName(u"extraTopBg")
        self.extraTopBg.setMinimumSize(QSize(0, 50))
        self.extraTopBg.setMaximumSize(QSize(16777215, 50))
        self.extraTopBg.setFrameShape(QFrame.Shape.NoFrame)
        self.extraTopBg.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_5 = QVBoxLayout(self.extraTopBg)
        self.verticalLayout_5.setSpacing(0)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.verticalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.extraTopLayout = QGridLayout()
        self.extraTopLayout.setObjectName(u"extraTopLayout")
        self.extraTopLayout.setHorizontalSpacing(10)
        self.extraTopLayout.setVerticalSpacing(0)
        self.extraTopLayout.setContentsMargins(10, -1, 10, -1)
        self.extraIcon = QFrame(self.extraTopBg)
        self.extraIcon.setObjectName(u"extraIcon")
        self.extraIcon.setMinimumSize(QSize(20, 0))
        self.extraIcon.setMaximumSize(QSize(20, 20))
        self.extraIcon.setFrameShape(QFrame.Shape.NoFrame)
        self.extraIcon.setFrameShadow(QFrame.Shadow.Raised)

        self.extraTopLayout.addWidget(self.extraIcon, 0, 0, 1, 1)

        self.extraLabel = QLabel(self.extraTopBg)
        self.extraLabel.setObjectName(u"extraLabel")
        self.extraLabel.setMinimumSize(QSize(150, 0))

        self.extraTopLayout.addWidget(self.extraLabel, 0, 1, 1, 1)

        self.extraCloseColumnBtn = QPushButton(self.extraTopBg)
        self.extraCloseColumnBtn.setObjectName(u"extraCloseColumnBtn")
        self.extraCloseColumnBtn.setMinimumSize(QSize(28, 28))
        self.extraCloseColumnBtn.setMaximumSize(QSize(28, 28))
        self.extraCloseColumnBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.extraCloseColumnBtn.setIcon(icon3)
        self.extraCloseColumnBtn.setIconSize(QSize(20, 20))

        self.extraTopLayout.addWidget(self.extraCloseColumnBtn, 0, 2, 1, 1)


        self.verticalLayout_5.addLayout(self.extraTopLayout)


        self.extraColumLayout.addWidget(self.extraTopBg)

        self.extraContent = QFrame(self.extraLeftBox)
        self.extraContent.setObjectName(u"extraContent")
        self.extraContent.setFrameShape(QFrame.Shape.NoFrame)
        self.extraContent.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_12 = QVBoxLayout(self.extraContent)
        self.verticalLayout_12.setSpacing(0)
        self.verticalLayout_12.setObjectName(u"verticalLayout_12")
        self.verticalLayout_12.setContentsMargins(0, 0, 0, 0)
        self.extraTopMenu = QFrame(self.extraContent)
        self.extraTopMenu.setObjectName(u"extraTopMenu")
        self.extraTopMenu.setFrameShape(QFrame.Shape.NoFrame)
        self.extraTopMenu.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_11 = QVBoxLayout(self.extraTopMenu)
        self.verticalLayout_11.setSpacing(0)
        self.verticalLayout_11.setObjectName(u"verticalLayout_11")
        self.verticalLayout_11.setContentsMargins(0, 0, 0, 0)

        self.verticalLayout_12.addWidget(self.extraTopMenu, 0, Qt.AlignmentFlag.AlignTop)

        self.extraCenter = QFrame(self.extraContent)
        self.extraCenter.setObjectName(u"extraCenter")
        self.extraCenter.setFrameShape(QFrame.Shape.NoFrame)
        self.extraCenter.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_10 = QVBoxLayout(self.extraCenter)
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.textEdit = QTextEdit(self.extraCenter)
        self.textEdit.setObjectName(u"textEdit")
        self.textEdit.setMinimumSize(QSize(222, 0))
        self.textEdit.setStyleSheet(u"background: transparent;")
        self.textEdit.setFrameShape(QFrame.Shape.NoFrame)
        self.textEdit.setTabChangesFocus(False)
        self.textEdit.setReadOnly(True)

        self.verticalLayout_10.addWidget(self.textEdit)


        self.verticalLayout_12.addWidget(self.extraCenter)

        self.extraBottom = QFrame(self.extraContent)
        self.extraBottom.setObjectName(u"extraBottom")
        self.extraBottom.setFrameShape(QFrame.Shape.NoFrame)
        self.extraBottom.setFrameShadow(QFrame.Shadow.Raised)

        self.verticalLayout_12.addWidget(self.extraBottom)


        self.extraColumLayout.addWidget(self.extraContent)


        self.horizontalLayout_6.addWidget(self.extraLeftBox)


        self.gridLayout_12.addWidget(self.bgApp, 0, 0, 1, 1)

        MainWindow.setCentralWidget(self.styleSheet)

        self.retranslateUi(MainWindow)

        self.stackedWidget.setCurrentIndex(5)
        self.ss1.setCurrentIndex(2)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"\u5bd2\u71d5", None))
        self.HY.setText(QCoreApplication.translate("MainWindow", u"\u667a\u80fd\u53cd\u8bc8APP\u5206\u6790\u7cfb\u7edf", None))
        self.toggleButton.setText(QCoreApplication.translate("MainWindow", u"\u76ee\u5f55", None))
        self.btn_home.setText(QCoreApplication.translate("MainWindow", u"\u9996\u9875", None))
        self.btn_widgets.setText(QCoreApplication.translate("MainWindow", u"\u9759\u6001\u5206\u6790", None))
        self.btn_new.setText(QCoreApplication.translate("MainWindow", u"\u52a8\u6001\u5206\u6790", None))
        self.btn_save.setText(QCoreApplication.translate("MainWindow", u"\u8f6f\u4ef6\u63a8\u8350", None))
        self.pushButton.setText(QCoreApplication.translate("MainWindow", u"\u5206\u6790\u62a5\u544a", None))
        self.toggleLeftBox.setText(QCoreApplication.translate("MainWindow", u"Left Box", None))
        self.titleRightInfo.setText(QCoreApplication.translate("MainWindow", u"HY", None))
#if QT_CONFIG(tooltip)
        self.settingsTopBtn.setToolTip(QCoreApplication.translate("MainWindow", u"Settings", None))
#endif // QT_CONFIG(tooltip)
        self.settingsTopBtn.setText("")
#if QT_CONFIG(tooltip)
        self.minimizeAppBtn.setToolTip(QCoreApplication.translate("MainWindow", u"Minimize", None))
#endif // QT_CONFIG(tooltip)
        self.minimizeAppBtn.setText("")
#if QT_CONFIG(tooltip)
        self.maximizeRestoreAppBtn.setToolTip(QCoreApplication.translate("MainWindow", u"Maximize", None))
#endif // QT_CONFIG(tooltip)
        self.maximizeRestoreAppBtn.setText("")
#if QT_CONFIG(tooltip)
        self.closeAppBtn.setToolTip(QCoreApplication.translate("MainWindow", u"Close", None))
#endif // QT_CONFIG(tooltip)
        self.closeAppBtn.setText("")
        self.l2.setText("")
        self.l4.setText("")
        self.l5.setText("")
        self.l3.setText("")
        self.l1.setText("")
        self.labelBoxBlenderInstalation.setText(QCoreApplication.translate("MainWindow", u"\u672c\u5730APK\u5206\u6790", None))
        self.path.setText("")
        self.path.setPlaceholderText(QCoreApplication.translate("MainWindow", u"apk\u5730\u5740\u663e\u793a", None))
        self.p8.setText(QCoreApplication.translate("MainWindow", u"\u70b9\u51fb\u9009\u62e9\u6587\u4ef6", None))
        self.tb1.setHtml(QCoreApplication.translate("MainWindow", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Segoe UI'; font-size:10pt; font-weight:400; font-style:normal;\">\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><br /></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><br /></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom"
                        ":0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:18pt; font-weight:700;\">                                              \u8bf7\u62d6\u5165APK</span></p></body></html>", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"\u7f51\u7edc\u5206\u6790", None))
        self.p10.setText(QCoreApplication.translate("MainWindow", u"\u70b9\u51fb\u9009\u62e9\u4e8c\u7ef4\u7801", None))
        self.wz.setInputMask("")
        self.wz.setText("")
        self.wz.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u8bf7\u8f93\u5165\u6b63\u786e\u7f51\u5740", None))
        self.p9.setText(QCoreApplication.translate("MainWindow", u"\u4e0a\u4f20\u7f51\u7ad9\u5730\u5740", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"\u4e0b\u8f7d\u8fdb\u5ea6", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"\u4e0b\u8f7d\u7ed3\u679c", None))
        self.llb.setText(QCoreApplication.translate("MainWindow", u"\u62a5\u544a", None))
        self.ll1.setText("")
        self.p11.setText(QCoreApplication.translate("MainWindow", u"\u52a0\u5165\u767d\u540d\u5355", None))
        self.p12.setText(QCoreApplication.translate("MainWindow", u"\u52a0\u5165\u9ed1\u540d\u5355", None))
        self.p15.setText(QCoreApplication.translate("MainWindow", u"\u6253\u5f00PDF", None))
        self.p14.setText(QCoreApplication.translate("MainWindow", u"\u5bfc\u51fa\u62a5\u544a", None))
        self.js.setHtml(QCoreApplication.translate("MainWindow", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Segoe UI'; font-size:10pt; font-weight:400; font-style:normal;\">\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'\u5fae\u8f6f\u96c5\u9ed1'; font-size:16pt; font-weight:700;\">\u62a5\u544a</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Microsoft YaHei UI'; font-size:9pt;\"><br /></p></body></html>", None))
        self.label_6.setText("")
        self.label_16.setText(QCoreApplication.translate("MainWindow", u"AiFresh", None))
        self.pushButton_5.setText(QCoreApplication.translate("MainWindow", u"\u67e5\u770b", None))
        self.label_12.setText("")
        self.label_28.setText(QCoreApplication.translate("MainWindow", u"Mori Journal", None))
        self.pushButton_14.setText(QCoreApplication.translate("MainWindow", u"\u67e5\u770b", None))
        self.label_7.setText("")
        self.label_23.setText(QCoreApplication.translate("MainWindow", u"Compass", None))
        self.pushButton_6.setText(QCoreApplication.translate("MainWindow", u"\u67e5\u770b", None))
        self.label_22.setText("")
        self.label_30.setText(QCoreApplication.translate("MainWindow", u"NetEase News", None))
        self.pushButton_13.setText(QCoreApplication.translate("MainWindow", u"\u67e5\u770b", None))
        self.label_8.setText("")
        self.label_24.setText(QCoreApplication.translate("MainWindow", u"DWG FastView", None))
        self.pushButton_8.setText(QCoreApplication.translate("MainWindow", u"\u67e5\u770b", None))
        self.label_21.setText("")
        self.label_31.setText(QCoreApplication.translate("MainWindow", u"Pitu", None))
        self.pushButton_15.setText(QCoreApplication.translate("MainWindow", u"\u67e5\u770b", None))
        self.label_10.setText("")
        self.label_25.setText(QCoreApplication.translate("MainWindow", u"FiiNote", None))
        self.pushButton_7.setText(QCoreApplication.translate("MainWindow", u"\u67e5\u770b", None))
        self.label_20.setText("")
        self.label_32.setText(QCoreApplication.translate("MainWindow", u"QQ", None))
        self.pushButton_16.setText(QCoreApplication.translate("MainWindow", u"\u67e5\u770b", None))
        self.label_11.setText("")
        self.label_66.setText(QCoreApplication.translate("MainWindow", u"HryFine", None))
        self.pushButton_10.setText(QCoreApplication.translate("MainWindow", u"\u67e5\u770b", None))
        self.label_19.setText("")
        self.label_33.setText(QCoreApplication.translate("MainWindow", u"QQ\u97f3\u4e50", None))
        self.pushButton_18.setText(QCoreApplication.translate("MainWindow", u"\u67e5\u770b", None))
        self.label_9.setText("")
        self.label_26.setText(QCoreApplication.translate("MainWindow", u"Ifeng_News", None))
        self.pushButton_11.setText(QCoreApplication.translate("MainWindow", u"\u67e5\u770b", None))
        self.label_18.setText("")
        self.label_34.setText(QCoreApplication.translate("MainWindow", u"\u4f18\u9177\u89c6\u9891", None))
        self.pushButton_17.setText(QCoreApplication.translate("MainWindow", u"\u67e5\u770b", None))
        self.label_14.setText("")
        self.label_27.setText(QCoreApplication.translate("MainWindow", u"LOFTER", None))
        self.pushButton_9.setText(QCoreApplication.translate("MainWindow", u"\u67e5\u770b", None))
        self.label_15.setText("")
        self.label_35.setText(QCoreApplication.translate("MainWindow", u"\u533b\u751f\u5708", None))
        self.pushButton_19.setText(QCoreApplication.translate("MainWindow", u"\u67e5\u770b", None))
        self.label_13.setText("")
        self.label_29.setText(QCoreApplication.translate("MainWindow", u"\u60e0\u519c", None))
        self.pushButton_12.setText(QCoreApplication.translate("MainWindow", u"\u67e5\u770b", None))
        self.label_17.setText("")
        self.label_36.setText(QCoreApplication.translate("MainWindow", u"\u8292\u679cTV", None))
        self.pushButton_20.setText(QCoreApplication.translate("MainWindow", u"\u67e5\u770b", None))
        self.wp1.setText(QCoreApplication.translate("MainWindow", u"\u5386\u53f2", None))
        self.wp2.setText(QCoreApplication.translate("MainWindow", u"\u6211\u7684\u9ed1\u540d\u5355", None))
        self.db.setText(QCoreApplication.translate("MainWindow", u"\u5bfc\u51fa\u6211\u7684\u767d\u540d\u5355", None))
        self.wp3.setText(QCoreApplication.translate("MainWindow", u"\u6211\u7684\u767d\u540d\u5355", None))
        self.dh.setText(QCoreApplication.translate("MainWindow", u"\u5bfc\u51fa\u6211\u7684\u9ed1\u540d\u5355", None))
        ___qtablewidgetitem = self.tw1.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("MainWindow", u"APP\u540d", None));
        ___qtablewidgetitem1 = self.tw1.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("MainWindow", u"\u7c7b\u578b", None));
        ___qtablewidgetitem2 = self.tw1.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("MainWindow", u"md5\u503c", None));
        ___qtablewidgetitem3 = self.tw1.horizontalHeaderItem(7)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("MainWindow", u"\u65f6\u95f4", None));
        ___qtablewidgetitem4 = self.tw1.horizontalHeaderItem(8)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("MainWindow", u"\u65e5\u671f", None));
        ___qtablewidgetitem5 = self.tw2.horizontalHeaderItem(0)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("MainWindow", u"\u9ed1\u540d\u5355Name", None));
        ___qtablewidgetitem6 = self.tw2.horizontalHeaderItem(1)
        ___qtablewidgetitem6.setText(QCoreApplication.translate("MainWindow", u"md5\u503c", None));
        ___qtablewidgetitem7 = self.tw2.horizontalHeaderItem(6)
        ___qtablewidgetitem7.setText(QCoreApplication.translate("MainWindow", u"\u65f6\u95f4", None));
        ___qtablewidgetitem8 = self.tw2.horizontalHeaderItem(7)
        ___qtablewidgetitem8.setText(QCoreApplication.translate("MainWindow", u"\u65e5\u671f", None));
        ___qtablewidgetitem9 = self.tw2.horizontalHeaderItem(8)
        ___qtablewidgetitem9.setText(QCoreApplication.translate("MainWindow", u"\u64cd\u4f5c", None));
        ___qtablewidgetitem10 = self.tw3.horizontalHeaderItem(0)
        ___qtablewidgetitem10.setText(QCoreApplication.translate("MainWindow", u"\u767d\u540d\u5355Name", None));
        ___qtablewidgetitem11 = self.tw3.horizontalHeaderItem(1)
        ___qtablewidgetitem11.setText(QCoreApplication.translate("MainWindow", u"md5\u503c", None));
        ___qtablewidgetitem12 = self.tw3.horizontalHeaderItem(6)
        ___qtablewidgetitem12.setText(QCoreApplication.translate("MainWindow", u"\u65f6\u95f4", None));
        ___qtablewidgetitem13 = self.tw3.horizontalHeaderItem(7)
        ___qtablewidgetitem13.setText(QCoreApplication.translate("MainWindow", u"\u65e5\u671f", None));
        ___qtablewidgetitem14 = self.tw3.horizontalHeaderItem(8)
        ___qtablewidgetitem14.setText(QCoreApplication.translate("MainWindow", u"\u64cd\u4f5c", None));
        self.change_hei.setText(QCoreApplication.translate("MainWindow", u"\u6a21\u5f0f\u5207\u6362", None))
        self.fk.setText(QCoreApplication.translate("MainWindow", u"\u95ee\u9898\u53cd\u9988", None))
        self.creditsLabel.setText(QCoreApplication.translate("MainWindow", u"By:lx", None))
        self.version.setText(QCoreApplication.translate("MainWindow", u"deep_eye21", None))
        self.extraLabel.setText(QCoreApplication.translate("MainWindow", u"Left Box", None))
#if QT_CONFIG(tooltip)
        self.extraCloseColumnBtn.setToolTip(QCoreApplication.translate("MainWindow", u"Close left box", None))
#endif // QT_CONFIG(tooltip)
        self.extraCloseColumnBtn.setText("")
        self.textEdit.setHtml(QCoreApplication.translate("MainWindow", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Segoe UI'; font-size:10pt; font-weight:400; font-style:normal;\">\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Microsoft YaHei UI'; font-size:14pt; font-weight:700; color:#756487;\">\u5bd2\u71d5</span></p>\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Microsoft YaHei UI'; font-size:14pt; font-weight:700; color:#756487;\">\u4e00\u4e2a\u6709\u7406"
                        "\u60f3\u7684\u56e2\u961f</span></p>\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Microsoft YaHei UI'; font-size:14pt; font-weight:700; color:#756487;\">\u961f\u957f\uff1a\u5218\u68a6\u8c6a</span></p>\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-family:'Microsoft YaHei UI'; font-size:14pt; font-weight:700; color:#756487;\">\u6307\u5bfc\u6559\u5e08\uff1a\u7f57\u5927\u6656</span></p>\n"
"<p align=\"center\" style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Microsoft YaHei UI'; font-size:9pt;\"><br /></p></body></html>", None))
    # retranslateUi

