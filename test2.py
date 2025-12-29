import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from modules.ui_main import Ui_MainWindow
from modules.resources_rc import *  # 导入编译后的资源模块

class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())