from PySide6.QtWidgets import QApplication,QWidget,QLineEdit,QVBoxLayout,QPushButton,QLabel,QStackedWidget,QMainWindow,QFileDialog,QTextEdit, QSystemTrayIcon, QMenu, QTableWidgetItem,QMessageBox
from PySide6.QtCore import *
from PySide6.QtGui import QPixmap, QPainter, QFontMetrics,QIcon,QAction,QColor
from PySide6.QtCore import QTimer
import sys
from Ui_jz import Ui_Form 
# from Ui_deep_eye20 import Ui_MainWindow
# from pyzbar.pyzbar import decode
from reportlab.lib.units import cm
from reportlab.platypus import Image as RLImage
from PIL import Image as PILImage
import json
from fpdf import FPDF
import time
import pandas as pd
from reportlab.pdfbase import pdfmetrics   # 注册字体
from reportlab.pdfbase.ttfonts import TTFont # 字体类
from reportlab.platypus import Table, SimpleDocTemplate, Paragraph, Image  # 报告内容相关类
from reportlab.lib.pagesizes import letter  # 页面的标志尺寸(8.5*inch, 11*inch)
from reportlab.lib.styles import getSampleStyleSheet  # 文本样式
from reportlab.lib import colors  # 颜色模块
from reportlab.graphics.charts.barcharts import VerticalBarChart  # 图表类
from reportlab.graphics.charts.legends import Legend  # 图例类
from reportlab.graphics.shapes import Drawing  # 绘图工具
from reportlab.lib.units import cm  # 单位：cm
import subprocess
import os
import re
from PySide6.QtCore import QDateTime
import subprocess
import sys
from PIL import Image, ImageDraw
sys.path.append('D:/rjb/deep_eye/hy/code/apk-analysis/notebooks/core')
sys.path.append('D:/rjb/deep_eye/model_LearnModel')
import requests
import uuid
import importlib.util
import os
import tools
import globals
from result  import getResult, get_data
# 直接导入 pipeline 模块中的 handle 函数
from pipeline import handle
from pyzbar.pyzbar import decode
from PIL import Image

import sys
import os
import time

import psutil

# IMPORT / GUI AND MODULES AND WIDGETS
# ///////////////////////////////////////////////////////////////
from modules import *
from widgets import *
from PySide6.QtCharts import QChart, QLineSeries, QValueAxis
def show_error(message):
        # 创建一个QMessageBox对象
        error_dialog = QMessageBox()
        error_dialog.setIcon(QMessageBox.Critical)  # 设置图标为Critical
       
        error_dialog.setWindowIcon(QIcon('./Image/loga22.png')) 
        error_dialog.setText(message)  # 设置显示的错误信息
        error_dialog.setWindowTitle("Error")  # 设置窗口标题
        error_dialog.exec_()
def show_fk(message):
        # 创建一个QMessageBox对象
        error_dialog = QMessageBox()
        error_dialog.setIcon(QMessageBox.Question)  # 设置图标为Critical
       
        error_dialog.setWindowIcon(QIcon('./Image/loga22.png')) 
        error_dialog.setText(message)  # 设置显示的错误信息
        error_dialog.setWindowTitle("Question")  # 设置窗口标题
        error_dialog.exec_()


os.environ["QT_FONT_DPI"] = "96"  # FIX Problem for High DPI and Scale above 100%

# SET AS GLOBAL WIDGETS
# ///////////////////////////////////////////////////////////////
widgets = None


class NewThread(QThread):
    # 自定义信号声明
    # 使用自定义信号和UI主线程通讯，参数是发送信号时附带参数的数据类型，可以是str、int、list等
    finishSignal = Signal(str)

    # 带一个参数t
    def __init__(self, parent=None):
        super(NewThread, self).__init__(parent)

    # run函数是子线程中的操作，线程启动后开始执行
    if os.path.exists(f'./computer_info.csv'):
        pass
    else:
        with open(r'./computer_info.csv', 'w') as f:
            pass

    def run(self):
        timer = 0
        while True:
            timer += 1
            cpu_percent = psutil.cpu_percent(interval=1)
            cpu_info = cpu_percent
            virtual_memory = psutil.virtual_memory()
            memory_percent = virtual_memory.percent
            with open(r'./computer_info.csv', 'a') as f:
                f.write(f"{timer},{cpu_info},{memory_percent}\n")
            time.sleep(2)
            # 发射自定义信号
            # 通过emit函数将参数i传递给主线程，触发自定义信号
            self.finishSignal.emit("1")  # 注意这里与_signal = pyqtSignal(str)中的类型相同


class MainWindow(QMainWindow):
    def __init__(self):
        QMainWindow.__init__(self)

        # SET AS GLOBAL WIDGETS
        # ///////////////////////////////////////////////////////////////
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        global widgets
        widgets = self.ui

        # USE CUSTOM TITLE BAR | USE AS "False" FOR MAC OR LINUX
        # ///////////////////////////////////////////////////////////////
        Settings.ENABLE_CUSTOM_TITLE_BAR = True

        # APP NAME
        # ///////////////////////////////////////////////////////////////
        title = "H Y"
        description = "反诈APP分析系统"
        # APPLY TEXTS
        self.setWindowTitle(title)
        widgets.titleRightInfo.setText(description)
        self.tray_icon = QSystemTrayIcon(self)
        self.icon = QIcon('./Image/logo.jpg')  # 确保 sq.png 在当前目录下
        self.tray_icon.setIcon(self.icon)

    # 创建一个上下文菜单
        self.context_menu = QMenu()

    # 添加一个退出的菜单项
        self.exit_action = QAction('退出', self)
        self.open_action = QAction('打开',self)
        self.context_menu.addAction(self.open_action)
        self.context_menu.addAction(self.exit_action)
    

    # 将托盘图标和上下文菜单关联
        self.tray_icon.setContextMenu(self.context_menu)

    # 显示托盘图标
        self.tray_icon.show()

    # 连接信号和槽函数
        self.exit_action.triggered.connect(self.exit_app)
        self.open_action.triggered.connect(self.open_app)
#导航栏
          
       
        # TOGGLE MENU
        # ///////////////////////////////////////////////////////////////
        widgets.toggleButton.clicked.connect(lambda: UIFunctions.toggleMenu(self, True))

        # SET UI DEFINITIONS
        # ///////////////////////////////////////////////////////////////
        UIFunctions.uiDefinitions(self)

        # QTableWidget PARAMETERS
        # ///////////////////////////////////////////////////////////////
      
        # BUTTONS CLICK
        # ///////////////////////////////////////////////////////////////
        self.ui.p8.clicked.connect(self.ui.js.clear)
        self.ui.p9.clicked.connect(self.ui.js.clear)
        self.ui.p10.clicked.connect(self.ui.js.clear)
        # LEFT MENUS
        widgets.btn_home.clicked.connect(self.buttonClick)
        widgets.btn_widgets.clicked.connect(self.buttonClick)
        widgets.btn_new.clicked.connect(self.buttonClick)
        widgets.btn_save.clicked.connect(self.buttonClick)
        widgets.pr1.clicked.connect(self.buttonClick)
        widgets.p8.clicked.connect(self.doc)
        widgets.p9.clicked.connect(self.pp9)
        widgets.p9.clicked.connect(self.start_progress)
        widgets.p10.clicked.connect(self.pngandjpg)
        widgets.p10.clicked.connect(self.start_progress)
        self.ui.fk.clicked.connect(self.show_fkqq)
        self.ui.p11.clicked.connect(self.white)
        self.ui.p12.clicked.connect(self.black)
        self.ui.p15.clicked.connect(self.pp15)
        self.ui.p14.clicked.connect(self.ddjson)
        self.ui.p14.clicked.connect(self.showLoadingWindow)
        widgets.wp1.clicked.connect(self.buttonClick)
        widgets.wp2.clicked.connect(self.buttonClick)
        widgets.wp3.clicked.connect(self.buttonClick)
        self.ui.db.clicked.connect(self.showLoadingWindow)
        self.ui.dh.clicked.connect(self.showLoadingWindow)
        self.ui.db.clicked.connect(self.black_export_specific_rows_to_excel)
        self.ui.dh.clicked.connect(self.white_export_specific_rows_to_excel)
        widgets.change_hei.clicked.connect(self.buttonClick)
        widgets.pushButton.clicked.connect(self.buttonClick)
        self.ui.btn_new.clicked.connect(self.run_dt)
        
        
        

        self.progress_bar = self.findChild(QProgressBar, "px")
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_progress)
        
        # 初始化进度值
        self.progress_value = 0
        # 初始化进度值
       
        #  新增切换皮肤功能
        self.pblist = ["./Image/sq.png","./Image/zp.png","./Image/sh.png","./Image/SG.png","./Image/white1.png"]
        base_path = r'D:\rjb\code'
        dynamic_part = r'037a90603dd0a06f629d71db29171e5b'
        self.set_label_style(self.ui.ll1, self.pblist[4])
        # 动态更改图片地址
        
        
        def json_file(informfile):
            with open(informfile, 'r', encoding='utf-8') as file:
             inform = json.load(file)
             return inform
        informfile=fr'{base_path}\{dynamic_part}\features\static.json'                   
        inform=json_file(informfile)
        name =inform["app_name"]     

    
        def openCloseLeftBox():
            UIFunctions.toggleLeftBox(self, True)
 
        widgets.toggleLeftBox.clicked.connect(openCloseLeftBox)
        widgets.extraCloseColumnBtn.clicked.connect(openCloseLeftBox)

        # EXTRA RIGHT BOX
        def openCloseRightBox():
            UIFunctions.toggleRightBox(self, True)

        widgets.settingsTopBtn.clicked.connect(openCloseRightBox)

        # SHOW APP
        # ///////////////////////////////////////////////////////////////
        self.show()

        # SET CUSTOM THEME
        # ///////////////////////////////////////////////////////////////
        # 路径冻结，防止打包成exe后路径错乱
        if getattr(sys, 'frozen', False):
            absPath = os.path.dirname(os.path.abspath(sys.executable))
        elif __file__:
            absPath = os.path.dirname(os.path.abspath(__file__))
        useCustomTheme = False
        self.useCustomTheme = useCustomTheme
        self.absPath = absPath
        themeFile = os.path.abspath(os.path.join(absPath, "themes\py_dracula_light.qss"))
        # SET THEME AND HACKS
        if useCustomTheme:
            # LOAD AND APPLY STYLE
            UIFunctions.theme(self, themeFile, True)

       

        # SET HOME PAGE AND SELECT MENU
        # ///////////////////////////////////////////////////////////////
        widgets.stackedWidget.setCurrentWidget(widgets.home)
        widgets.btn_home.setStyleSheet(UIFunctions.selectMenu(widgets.btn_home.styleSheet()))
    
    # BUTTONS CLICK
    # Post here your functions for clicked buttons
    # ///////////////////////////////////////////////////////////////
    def run_dt(self):
           subprocess.Popen('D:\\夜神模拟器\\Nox\\bin\\Nox.exe') 
           subprocess.run(['python','Auto_Test-GUI.py']) 
    
    def show_fkqq(self):
         show_fk("有问题请反馈到：lmh456456456@qq.com 感谢您的反馈，我们会继续改进，谢谢！")
    def pp5(self):
       widgets.stackedWidget.setCurrentWidget(widgets.btn_new)
    def exit_app(self):
        # 退出应用程序 
        QApplication.instance().quit()  
    def open_app(self):
        self.showNormal()
    def buttonClick(self):
        # GET BUTTON CLICKED
        btn = self.sender()
        btnName = btn.objectName()

        # SHOW HOME PAGE
        if btnName == "btn_home":
            widgets.stackedWidget.setCurrentWidget(widgets.home)
            UIFunctions.resetStyle(self, btnName)
            btn.setStyleSheet(UIFunctions.selectMenu(btn.styleSheet()))

        # SHOW WIDGETS PAGE
        if btnName == "btn_widgets":
            widgets.stackedWidget.setCurrentWidget(widgets.widgets)
            UIFunctions.resetStyle(self, btnName)
            btn.setStyleSheet(UIFunctions.selectMenu(btn.styleSheet()))

        # SHOW NEW PAGE
       

        if btnName == "btn_save":
            widgets.stackedWidget.setCurrentWidget(widgets.recommend)  # SET PAGE
            UIFunctions.resetStyle(self, btnName)  # RESET ANOTHERS BUTTONS SELECTED
            btn.setStyleSheet(UIFunctions.selectMenu(btn.styleSheet()))  # SELECT MENU
            
        if btnName == "pr1":
            widgets.stackedWidget.setCurrentWidget(widgets.history)  # SET PAGE
            UIFunctions.resetStyle(self, btnName)  # RESET ANOTHERS BUTTONS SELECTED
            btn.setStyleSheet(UIFunctions.selectMenu(btn.styleSheet()))  # SELECT MENU
        if btnName == "wp1":
            widgets.ss1.setCurrentWidget(widgets.ls)  # SET PAGE
            UIFunctions.resetStyle(self, btnName)  # RESET ANOTHERS BUTTONS SELECTED
            btn.setStyleSheet(UIFunctions.selectMenu(btn.styleSheet()))  # SELECT MENU
        if btnName == "wp2":
            widgets.ss1.setCurrentWidget(widgets.black_page)  # SET PAGE
            UIFunctions.resetStyle(self, btnName)  # RESET ANOTHERS BUTTONS SELECTED
            btn.setStyleSheet(UIFunctions.selectMenu(btn.styleSheet()))  # SELECT MENU
        if btnName == "wp3":
            widgets.ss1.setCurrentWidget(widgets.white_page)  # SET PAGE
            UIFunctions.resetStyle(self, btnName)  # RESET ANOTHERS BUTTONS SELECTED
            btn.setStyleSheet(UIFunctions.selectMenu(btn.styleSheet()))  # SELECT MENU
        if btnName == "pushButton":
             widgets.stackedWidget.setCurrentWidget(widgets.report)
             UIFunctions.resetStyle(self, btnName)
             btn.setStyleSheet(UIFunctions.selectMenu(btn.styleSheet()))
      
           

        if btnName == "change_hei":
            if self.useCustomTheme:
                themeFile = os.path.abspath(os.path.join(self.absPath, "themes\py_dracula_dark.qss"))
                UIFunctions.theme(self, themeFile, True)
                # SET HACKS
               
                self.useCustomTheme = False
            else:
                themeFile = os.path.abspath(os.path.join(self.absPath, "themes\py_dracula_light.qss"))
                UIFunctions.theme(self, themeFile, True)
                # SET HACKS
                
                self.useCustomTheme = True

        # SHOW NEW PAGE
        if btnName == "bth_h":
            widgets.stackedWidget.setCurrentWidget(widgets.recommend)  # SET PAGE
            UIFunctions.resetStyle(self, btnName)  # RESET ANOTHERS BUTTONS SELECTED
            btn.setStyleSheet(UIFunctions.selectMenu(btn.styleSheet()))  # SELECT MENU

            self.seriesS = QLineSeries()
            self.seriesL = QLineSeries()
            self.seriesS.setName("cpu")
            self.seriesL.setName("memory")

      
        print(f'Button "{btnName}" pressed!')

    # RESIZE EVENTS
    # ///////////////////////////////////////////////////////////////
    def resizeEvent(self, event):
        # Update Size Grips
        UIFunctions.resize_grips(self)

    # MOUSE CLICK EVENTS
    # ///////////////////////////////////////////////////////////////
    def mousePressEvent(self, event):
        # SET DRAG POS WINDOW
        self.dragPos = event.globalPos()

        # PRINT MOUSE EVENTS
        if event.buttons() == Qt.LeftButton:
            print('Mouse click: LEFT CLICK')
        if event.buttons() == Qt.RightButton:
            print('Mouse click: RIGHT CLICK')

    def doc(self):
            apk_path, _ = QFileDialog.getOpenFileName(self, '传入文件', 'D:\\', '所有文件(*.apk)')
            self.ui.path.setText(apk_path)
            self.showLoadingWindow()
            self.md5=tools.md5sum(apk_path)
            
            md5_file="D:\\rjb\\deep_eye\\zj_white【无apk】.xlsx"
            df = pd.read_excel(md5_file)
            
           
            if self.md5 in df['APP MD5'].values:
                return    self.prediction_ =="while",handle(apk_path),self.djls,self.lstianjia()
            else:
                 handle(apk_path)
                 doc_path=r"D:\rjb\output\results"
                 self.prediction_, self.confidence_ = getResult(get_data(fr'{doc_path}\{self.md5}\features\apk_feature.csv'))
                 self.time()
                 self.djls()
                 self.lstianjia()
                 self.pd =self.prediction_
                 self.bgt()
                 self.ajson()
            self.pp5
  

    
#静态分析文件拖入的函数
    def dragEnterEvent(self, event):
        # 检查拖放的数据是否是文件
        if event.mimeData().hasUrls():
            event.acceptProposedAction()
    def dropEvent(self, event):
        # 处理拖放操作
        file = event.mimeData().urls()[0].toLocalFile()
        if file:
           
            self.ui.path.setText(file)
            self.md5=tools.md5sum(file)
           
            md5_file="D:\\rjb\\deep_eye\\zj_white【无apk】.xlsx"
            df = pd.read_excel(md5_file)
            
           
            if self.md5 in df['APP MD5'].values:
                    return    self.prediction_ =="while",handle(file),self.djls,self.lstianjia()
            else:
                    handle(file)
                    self.showLoadingWindow()
                    doc_path=r"D:\rjb\output\results"
                    self.prediction_, self.confidence_ = getResult(get_data(fr'{doc_path}\{self.md5}\features\apk_feature.csv'))
                    self.time()
                    self.djls()
                    self.lstianjia()
                    self.pd =self.prediction_
                    self.bgt()
                    self.ajson()

            self.pp5()
       
    def pp9(self):
          
           save_path = 'D:/rjb/apk/' 
           url=self.ui.wz.text()
           try:
            # 发送HTTP GET请求
            response = requests.get(url, stream=True)
            response.raise_for_status()  # 检查请求是否成功

            filename = str(uuid.uuid1())
            save_path = save_path + filename + '.apk'
            
            # 打开文件并写入下载内容
            with open(save_path, 'wb') as file:
                for chunk in response.iter_content(chunk_size=8192):
                    file.write(chunk)
                print(f"APK文件已成功下载并保存到 {save_path}")
                self.pp5()

            
           except requests.exceptions.RequestException as e:
              
              show_error("网址错误！")
           self.md5=tools.md5sum(save_path)
           
           md5_file="D:\\rjb\\deep_eye\\zj_white【无apk】.xlsx"
           df = pd.read_excel(md5_file)
         
           
           if self.md5 in df['APP MD5'].values:
                return    self.prediction_ =="while",self.djls,self.lstianjia()
           else:
                 handle(save_path)
                 self.showLoadingWindow()
                 doc_path=r"D:\rjb\output\results"
                 self.prediction_, self.confidence_ = getResult(get_data(fr'{doc_path}\{self.md5}\features\apk_feature.csv'))
                 self.time()
                 self.djls()
                 self.lstianjia()
                 self.pd =self.prediction_
                 self.bgt()
                 self.ajson()

           self.pp5();
    def run_dt(self):
           subprocess.Popen('D:\\夜神模拟器\\Nox\\bin\\Nox.exe') 
           subprocess.run(['python','Auto_Test-GUI.py']) 

    def pp15(self):
       def open_pdf(pdf_filename, pdf_directory):
            # 构建PDF文件的完整路径
            pdf_path = os.path.join(pdf_directory, pdf_filename)
            
            # 检查PDF文件是否存在
            if not os.path.isfile(pdf_path):
                print(f"文件 {pdf_path} 未找到。")
                return
            
            # 跨平台打开PDF文件
            if os.name == 'nt':  # Windows系统
                os.startfile(pdf_path)  # Windows使用startfile
            else:
                opener = "open" if sys.platform == "darwin" else "xdg-open"
                subprocess.call([opener, pdf_path])
       pdf_directory = 'D:/rjb/deep_eye/report'
        # 确保 self.md5 是一个字符串，并且有 .pdf 扩展名
       
       pdf_filename = f"{self.md5}.pdf"
         

       open_pdf(pdf_filename, pdf_directory)
    
    def time(self):
            
        #时间
          current_datetime = QDateTime.currentDateTime()


          current_date = current_datetime.date()

       # 获取当前的时间
          current_time = current_datetime.time()

       # 使用特定的格式字符串来格式化日期和时间
          self.date_str = current_date.toString("yyyy-MM-dd")  # 格式化日期为 "年-月-日"
          self.time_str = current_time.toString("HH:mm:ss")    # 格式化时间为 "时:分:秒"
    def showLoadingWindow(self):
        self.loadingWindow = Loading(self)  # 创建Loading类的实例，并传递当前窗口作为父窗口
        self.loadingWindow.show()  # 显示Loading窗口
    def lstianjia(self):
            currentRowCount = self.ui.tw1.rowCount()
            # 插入新行
            self.ui.tw1.insertRow(currentRowCount)

            # 添加单元格内容
            for column in range(self.ui.tw1.columnCount()):
                item = None  # 初始化item为None
                if column == 0:  
                    item = QTableWidgetItem(self.name) 
                    item.setTextAlignment(Qt.AlignCenter)
                
                elif column == 1:  # 第二列显示固定文本
                    item = QTableWidgetItem(self.prediction_)
                if column ==2:
                    item =QTableWidgetItem(self.md5) 
                elif column == 7:  # 第八列显示时间字符串
                    item = QTableWidgetItem(self.time_str)
                elif column == 8:  # 第九列显示日期字符串
                    item = QTableWidgetItem(self.date_str)
                if item:  # 如果成功创建了item
                    item.setTextAlignment(Qt.AlignCenter)  # 设置文本对齐方式
                    self.ui.tw1.setItem(currentRowCount, column, item)  # 将item添加到表格中
    def black(self):
      
        currentRowCount = self.ui.tw2.rowCount()
        # 插入新行
        self.ui.tw2.insertRow(currentRowCount)
        delete_button = QPushButton('删除', self)
        delete_button.clicked.connect(lambda: self.delete_row2( currentRowCount))
        self.ui.tw2.setCellWidget( currentRowCount, 8, delete_button)


        # 添加单元格内容
        for column in range(self.ui.tw2.columnCount()):
            item = QTableWidgetItem()
            if column == 0: 
                item = QTableWidgetItem(self.name)  
                item.setTextAlignment(Qt.AlignCenter)
            if column == 1: 
                item = QTableWidgetItem(self.md5)  # 加1是因为行号通常从1开始
                item.setTextAlignment(Qt.AlignCenter)
            if column == 6:  # 第二列显示固定的文本
                item = QTableWidgetItem(self.time_str)
                item.setTextAlignment(Qt.AlignCenter)
            if column == 7:  # 第二列显示固定的文本
                item = QTableWidgetItem(self.date_str)
                item.setTextAlignment(Qt.AlignCenter)
            self.ui.tw2.setItem(currentRowCount, column, item)
            
    def white(self):
        currentRowCount = self.ui.tw3.rowCount()
        # 插入新行
        self.ui.tw3.insertRow(currentRowCount)
        delete_button = QPushButton('删除', self)
        delete_button.clicked.connect(lambda: self.delete_row3( currentRowCount))
        self.ui.tw3.setCellWidget( currentRowCount, 8, delete_button)

        # 添加单元格内容
        for column in range(self.ui.tw3.columnCount()):
            item = QTableWidgetItem()
            if column == 0:  
                item = QTableWidgetItem(self.name) 
                item.setTextAlignment(Qt.AlignCenter)
            if column == 1: 
                item = QTableWidgetItem(self.md5)  # 加1是因为行号通常从1开始
                item.setTextAlignment(Qt.AlignCenter)
            if column == 6:  # 第二列显示固定的文本
                item = QTableWidgetItem(self.time_str)
                item.setTextAlignment(Qt.AlignCenter)
            if column == 7:  # 第二列显示固定的文本
                item = QTableWidgetItem(self.date_str)
                item.setTextAlignment(Qt.AlignCenter)
            self.ui.tw3.setItem(currentRowCount, column, item)
    def delete_row2(self, row):
        # 删除指定的行
        self.ui.tw2.removeRow(row)

    def delete_row3(self, row):
        # 删除指定的行
        self.ui.tw3.removeRow(row)

    def black_export_specific_rows_to_excel(self):
        # 获取列的数量
        columnCount = self.ui.tw2.columnCount()

        # 初始化数据列表
        data = []

        # 指定要导出的行号
        rows_to_export = [0, 1, 2, 3, 4, 5, 6, 7, 8]  # 示例行号列表

        # 遍历指定的行
        for row in rows_to_export:
            row_data = []
            # 仅收集第一列、第六列和第七列的数据
            for column in [0, 6, 7]:  # 列索引，0-based
                item = self.ui.tw2.item(row, column)
                text = item.text() if item else ''
                row_data.append(text)
            data.append(row_data)

        # 将数据转换为 pandas DataFrame
        df = pd.DataFrame(data)

        # 设置固定的 Excel 文件名和路径
        excel_path = 'D:/rjb/deep_eye/report/黑.xlsx'

        # 导出到 Excel 文件
        df.to_excel(excel_path, index=False, header=None, engine='openpyxl')
        
    def white_export_specific_rows_to_excel(self):
        # 获取列的数量
        columnCount = self.ui.tw3.columnCount()

        # 初始化数据列表
        data = []

        # 指定要导出的行号
        rows_to_export = [0, 1, 2, 3, 4, 5, 6, 7, 8]  # 示例行号列表

        # 遍历指定的行
        for row in rows_to_export:
            row_data = []
            # 仅收集第一列、第六列和第七列的数据
            for column in [0, 6, 7]:  # 列索引，0-based
                item = self.ui.tw3.item(row, column)
                text = item.text() if item else ''
                row_data.append(text)
            data.append(row_data)

        # 将数据转换为 pandas DataFrame
        df = pd.DataFrame(data)

        # 设置固定的 Excel 文件名和路径
        excel_path = 'D:/rjb/deep_eye/report/白.xlsx'

        # 导出到 Excel 文件
        df.to_excel(excel_path, index=False, header=None, engine='openpyxl')

    def read_qc_code(self,img):
    
            barcodes = decode(img)
            
            urls = ""
            # 图片包含多个二维码，识别成功会返回多个链接
            for barcode in barcodes:
               url = barcode.data.decode("utf-8")
               urls += "\n" + url  # 使用 += 来追加字符串
               
            return urls.strip()   
    def djls(self):
           base_path = r'D:\rjb\output\results'
           dynamic_part = self.md5

       # file_path = fr'{base_path}\{dynamic_part}\endpoints\urls.txt'
       # extracted_urls = extract_urls_from_file(file_path)

           json_file=fr'{base_path}\{dynamic_part}\features\static.json'
           with open(json_file, 'r', encoding='utf-8') as file:
             data = json.load(file) 
           self.name=data["app_name"]

    def ajson(self):
         
        self.ui.js.setAlignment(Qt.AlignLeft)

        url_pattern = r'(https?://\S+|www\.\S+)'

                # 读取文件内容并提取 URL
        # def extract_urls_from_file(file_path):
        #             # 存储提取的 URL
        #             urls = []
                    
        #             # 使用 with 语句确保文件正确关闭
        #             with open(file_path, 'r', encoding='utf-8') as file:
        #                 # 读取文件的每一行
        #                 for line in file:
        #                     # 在当前行中查找所有匹配的 URL
        #                     found_urls = re.findall(url_pattern, line)
        #                     # 将找到的 URL 添加到列表中
        #                     urls.extend(found_urls)
                    
        #             return urls
         
             # 调用函数并打印结果
        base_path = r'D:\rjb\output\results'
        dynamic_part = self.md5

        file_path = fr'{base_path}\{dynamic_part}\endpoints\urls.txt'
        #extracted_urls = extract_urls_from_file(file_path)

        json_file=fr'{base_path}\{dynamic_part}\features\static.json'
        with open(json_file, 'r', encoding='utf-8') as file:
             data = json.load(file)
        str(self.confidence_)
        self.ui.js.append(("apk类型："+self.prediction_))
        self.ui.js.append(("apk 类型的置信度："+str(self.confidence_)))
        self.ui.js.append(("apk名称："+data["app_name"]))
        self.ui.js.append(("apk md5值："+data["md5"]))
       
        self.ui.js.append(("android_version_code："+data["android_version_code"]))
        self.ui.js.append(("android_version_name："+data["android_version_name"]))
      
        self.ui.js.append(("target_sdk_version："+data["target_sdk_version"]))
        self.ui.js.append(("signature_name："+data["signature_name"]))
      
        self.ui.js.append(("is_signed_with："+data["is_signed_with"]))
        for i in range(len(data["permissions"])):  # 使用range函数来生成索引
          self.ui.js.append("permissions: " + str(data["permissions"][i]))
        
        for i in range(len(data["providers"])):  # 使用range函数来生成索引
          self.ui.js.append("providers: " + str(data["providers"][i]))
       
        for i in range(len(data["receivers"])):  # 使用range函数来生成索引
          self.ui.js.append("receivers: " + str(data["receivers"][i]))
        
        for i in range(len(data["services"])):  # 使用range函数来生成索引
          self.ui.js.append("services: " + str(data["services"][i]))
  

        
    

        # self.js.append(("相关网址："+extracted_urls[0]))
        # self.js.append(("相关网址："+extracted_urls[1]))
        # self.js.append(("相关网址："+extracted_urls[2]))
        # self.js.append(("相关网址："+extracted_urls[3]))
        # self.js.append(("相关网址："+extracted_urls[4]))
        # self.js.append(("相关网址："+extracted_urls[5]))
        # self.js.append(("相关网址："+extracted_urls[6]))
        # self.js.append(("相关网址："+extracted_urls[7]))
        # self.js.append(("相关网址："+extracted_urls[8]))


     #圆形图片填充
    def set_label_style(self, label, image_path):
        # 动态设置 QSS 样式
        label.setStyleSheet(f"""
            QLabel#{label.objectName()} {{
                border-image: url({image_path}) 10 10 10 10 stretch stretch;
                border-radius: 30px;
                background-color:rgb(245, 245, 245);
            }}
        """)
    def ddjson(self):
            pdfmetrics.registerFont(TTFont('ya', 'yahei.ttf'))

            url_pattern = r'(https?://\S+|www\.\S+)'

            # 读取文件内容并提取 URL
            # def extract_urls_from_file(file_path):
            #     # 存储提取的 URL
            #     urls = []
                
            #     # 使用 with 语句确保文件正确关闭
            #     # with open(file_path, 'r', encoding='utf-8') as file:
            #     #     # 读取文件的每一行
            #     #     for line in file:
            #     #         # 在当前行中查找所有匹配的 URL
            #     #         found_urls = re.findall(url_pattern, line)
            #     #         # 将找到的 URL 添加到列表中
            #     #         urls.extend(found_urls)
                
            #     # return urls

            # 调用函数并打印结果
            base_path = r'D:\rjb\output\results'
            dynamic_part =self.md5

            file_path = fr'{base_path}\{dynamic_part}\endpoints\urls.txt'
           
#            extracted_urls = extract_urls_from_file(file_path)
            
            class Graphs:
                # 绘制标题
                @staticmethod
                def draw_title(title: str):
                    # 获取所有样式表
                    style = getSampleStyleSheet()
                    # 拿到标题样式
                    ct = style['Heading1']
                    # 单独设置样式相关属性
                    ct.fontName = 'ya'      # 字体名
                    ct.fontSize = 18            # 字体大小
                    ct.leading = 50             # 行间距
                    ct.textColor = colors.black     # 字体颜色
                    ct.alignment = 1    # 居中
                    ct.bold = True
                    # 创建标题对应的段落，并且返回
                    return Paragraph(title, ct)
                
            # 绘制小标题
                @staticmethod
                def draw_little_title(title: str):
                    # 获取所有样式表
                    style = getSampleStyleSheet()
                    # 拿到标题样式
                    ct = style['Normal']
                    # 单独设置样式相关属性
                    ct.fontName = 'ya'  # 字体名
                    ct.fontSize = 15  # 字体大小
                    ct.leading = 30  # 行间距
                    ct.textColor = colors.black  # 字体颜色
                    # 创建标题对应的段落，并且返回
                    return Paragraph(title, ct)
            
                # 绘制普通段落内容
                @staticmethod
                def draw_text(text: str):
                    # 获取所有样式表
                    style = getSampleStyleSheet()
                    # 获取普通样式
                    ct = style['Normal']
                    ct.fontName = 'ya'
                    ct.fontSize = 12
                    ct.wordWrap = 'CJK'     # 设置自动换行
                    ct.alignment = 0        # 左对齐
                    ct.firstLineIndent = 32     # 第一行开头空格
                    ct.leading = 25
                    return Paragraph(text, ct)
            
                # 绘制表格
                @staticmethod
                def draw_table(*args):
                    # 列宽度
                    col_width = [100,320]  # 第一列宽度为150，第二列宽度为200
                
                    style = [
                        ('TEXTWRAP', (0, 0), (-1, -1), True), 
                        ('FONTNAME', (0, 0), (-1, -1), 'ya'),  # 字体
                        ('FONTSIZE', (0, 0), (-1, 0), 12),  # 第一行的字体大小
                        ('FONTSIZE', (0, 1), (-1, -1), 8),  # 第二行到最后一行的字体大小
                        ('BACKGROUND', (0, 0), (-1, 0), '#d5dae6'),  # 设置第一行背景颜色
                        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),  # 第一行水平居中
                        ('ALIGN', (0, 1), (-1, -1), 'LEFT'),  # 第二行到最后一行左右左对齐
                        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),  # 所有表格上下居中对齐
                        ('TEXTCOLOR', (0, 0), (-1, -1), colors.darkslategray),  # 设置表格内文字颜色
                        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),  # 设置表格框线为grey色，线宽为0.5
                        # ('SPAN', (0, 1), (0, 2)),  # 合并第一列二三行
                        # ('SPAN', (0, 3), (0, 4)),  # 合并第一列三四行
                        # ('SPAN', (0, 5), (0, 6)),  # 合并第一列五六行
                        # ('SPAN', (0, 7), (0, 8)),  # 合并第一列五六行
                    ]
                

                    table = Table(args, colWidths=col_width, style=style)
                    return table
                
                # 创建图表
            
                @staticmethod
                
                def draw_img(path, width=2*cm, height=2*cm):
       
                    with PILImage.open(path) as pil_img:
                        pil_width, pil_height = pil_img.size

                        # 根据需要的比例调整图像大小
                        ratio = min(width / pil_width, height / pil_height)
                        new_size = (int(pil_width * ratio), int(pil_height * ratio))
                        resized_img = pil_img.resize(new_size, PILImage.LANCZOS)

                    # 将调整大小的图像保存到内存或临时文件
                    from io import BytesIO
                    buffered = BytesIO()
                    resized_img.save(buffered, format="PNG")  # 保存为PNG格式
                    buffered.seek(0)  # 重置指针到起始位置

                    # 使用reportlab的Image类从内存创建图像对象，并设置宽度和高度
                    rl_image = RLImage(buffered, width=width, height=height)
                    return rl_image
                   
            if __name__ == '__main__':
                # 创建内容对应的空列表
                pd=self.prediction_
                lx=''
                photo='123'
               
                if pd=='scam':
                    lx='诈骗软件'
                    photo='./Image/zp.png'
                if pd=="black":
                    lx='涉黑软件'  
                    photo='./Image/sh.png'
                if pd=="sex":
                    lx='色情软件'  
                    photo="./Image/sq.png"    
                if pd=="gamble":
                    lx='赌博软件'  
                    photo="D:/rjb/deep_eye/Image/SG.png"         
                if pd=="white":
                    lx="白色软件"
                    photo="./Image/white1.png"  
                # def extract_urls_from_file(file_path):
                #     # 存储提取的 URL
                #     urls = []
                    
                #     # 使用 with 语句确保文件正确关闭
                #     with open(file_path, 'r', encoding='utf-8') as file:
                #         # 读取文件的每一行
                #         for line in file:
                #             # 在当前行中查找所有匹配的 URL
                #             found_urls = re.findall(url_pattern, line)
                #             # 将找到的 URL 添加到列表中
                #             urls.extend(found_urls)
                    
                #     return urls

                content = list()
                content.append(Graphs.draw_img('./Image/loga22.png'))
                # 添加标题
                content.append(Graphs.draw_title('寒燕APK分析报告'))
            
                content.append(Graphs.draw_little_title('APK类型'))
                content.append(Graphs.draw_text(lx))
                content.append(Graphs.draw_img(photo))
                def read_json_file(filename):
                        with open(filename, 'r', encoding='utf-8') as file:
                         data1 = json.load(file)
                        return data1
                content.append(Graphs.draw_little_title('反编译时间'))
                text_file_path = fr'{base_path}\{dynamic_part}\time.txt'

                # 使用 with 语句打开文件，确保文件在使用后正确关闭
                with open(text_file_path, 'r', encoding='utf-8') as file:
                    # 读取文件的全部内容
                    textcontent = file.read()
                   
                content.append(Graphs.draw_text(textcontent+"秒"))
                json_file=fr'{base_path}\{dynamic_part}\features\static.json'   
                content.append(Graphs.draw_little_title('软件主要特征'))
                data1 = read_json_file(json_file)

                # file_path = fr'{base_path}\{dynamic_part}\endpoints\urls.txt'
           
                # extracted_urls = extract_urls_from_file(file_path)
                # 添加表格
                data = []

                # 添加固定特征的元组
                features = [
                    "app_name", "package", "md5", "app_icon",
                    "android_version_code", "android_version_name",
                    "min_sdk_version", "target_sdk_version", "is_signed_with"
                ]
                data.append(("apk类型：",self.prediction_))
                data.append(("apk 类型的置信度：",str(self.confidence_)))
                for feature in features:
                    data.append((feature, data1[feature],))

                # 添加权限的元组，使用enumerate确保不会超出索引
                if "permissions" in data1:
                    for i, permission in enumerate(data1["permissions"]):
                        data.append(('permissions', permission,))

                # 添加提供者、接收者和服务的元组
                for feature in ["providers", "receivers", "services"]:
                    if feature in data1:
                        for item in data1[feature]:
                            data.append((feature, item,))

                
               
            
                # data.append(("相关网址",  extracted_urls[0]))
                # data.append(("相关网址",  extracted_urls[1]))
                # data.append(("相关网址",  extracted_urls[2]))
                # data.append(("相关网址",  extracted_urls[3]))
                # data.append(("相关网址",  extracted_urls[4]))
                # data.append(("相关网址",   extracted_urls[5]))
                # data.append(("相关网址",  extracted_urls[6]))
                # data.append(("相关网址",  extracted_urls[7]))
                # data.append(("相关网址", extracted_urls[8]))

                
                content.append(Graphs.draw_table(*data))
            
                # 生成图表
                
                
                # 生成pdf文件
                pdf_path = 'D:\\rjb\\deep_eye\\report'
                pdf_name = self.md5
                
                # 确保生成的文件名是唯一的，例如通过添加时间戳
                unique_filename = f"{pdf_name}.pdf"

                # 完整的文件路径和文件名
                full_pdf_path = os.path.join(pdf_path, unique_filename)
                
                # 确保目录存在
                if not os.path.exists(pdf_path):
                    os.makedirs(pdf_path)
                
                # 创建文档
                doc = SimpleDocTemplate(full_pdf_path, pagesize=letter)
                
    # 构建文档内容
            doc.build(content)
    
    def  bgt(self):
                 if self.pd=="sex":
                      self.set_label_style(self.ui.ll1, self.pblist[0])
       
                    
                 if self.pd=="scam":
                        self.set_label_style(self.ui.ll1, self.pblist[1])
       
                 if self.pd=="black":
                        self.set_label_style(self.ui.ll1, self.pblist[2])
       
                 if self.pd=="gamble":
                         self.set_label_style(self.ui.ll1, self.pblist[3])
       
                 if self.pd=="white":
                       self.set_label_style(self.ui.ll1, self.pblist[4])
       

    
        
    def pngandjpg(self):
            photo, _ = QFileDialog.getOpenFileName(self, '传入图片', 'C:\\', '所有文件(*.png)')
            if photo:
               img = Image.open(photo)  # 传入修正后的文件路径
               url =self.read_qc_code(img)
               self.ui.wz.setText(url)
               save_path = 'D:/rjb/apk/' 
            try:
                # 发送HTTP GET请求
                response = requests.get(url, stream=True)
                response.raise_for_status()  # 检查请求是否成功

                filename = str(uuid.uuid1())
                save_path = save_path + filename + '.apk'
                
                # 打开文件并写入下载内容
                with open(save_path, 'wb') as file:
                    for chunk in response.iter_content(chunk_size=8192):
                        file.write(chunk)
                    print(f"APK文件已成功下载并保存到 {save_path}")
            except requests.exceptions.RequestException as e:
               print("失败")
            self.md5=tools.md5sum(save_path)
            
            md5_file="D:\\rjb\\deep_eye\\zj_white【无apk】.xlsx"
            df = pd.read_excel(md5_file)
            
            
            if self.md5 in df['APP MD5'].values:
                    return    self.prediction_ =="while",handle(save_path),self.djls,self.lstianjia()
            else:
                    handle(save_path)
                    
                    doc_path=r"D:\rjb\output\results"
                    self.prediction_, self.confidence_ = getResult(get_data(fr'{doc_path}\{self.md5}\features\apk_feature.csv'))
                    self.time()
                    self.djls()
                    self.lstianjia()
                    self.pd =self.prediction_
                    self.bgt()
                    self.ajson()

            self.pp5();
    def clear_computer_info(self):
        """
        清除设备表格信息
        :return:
        """
        # 更改设置的flag
        self.seriesS.clear()
        self.seriesL.clear()
        self.chart.addSeries(self.seriesS)
        self.chart.addSeries(self.seriesL)

    def open_guide_book(self):
        import webbrowser
        webbrowser.open("说明书" + '.docx')

    def open_web(self):
        import webbrowser
        webbrowser.open('www.baidu.com')

    def change_pic(self):
        url_list = [
            "./1.jpg",
            "./2.jpg",
            "./3.jpg",
            "./4.jpg",
            "./5.jpg",
        ]
        import random
        index = random.randint(0, 4)
        lb1 = widgets.label
        pix = QPixmap(url_list[index]).scaled(lb1.size(), aspectMode=Qt.KeepAspectRatio)
        lb1.setPixmap(pix)
        lb1.repaint()
    def start_progress(self):
                # 重置进度值
                self.progress_value = 0
                self.ui.textEdit_3.setText(" ")
                self.progress_bar.setValue(self.progress_value)
                
                # 启动计时器
                self.timer.start(300)  # 每 300 毫秒更新一次

    def update_progress(self):
                # 更新进度值
            self.progress_value += 1
            self.progress_bar.setValue(self.progress_value)
            
            # 如果进度达到 100，停止计时器
            if self.progress_value >= 100:
                self.timer.stop()
                self.ui.textEdit_3.setText("下载完成")
                self.showLoadingWindow()
                
            # EXTRA LEFT BOX
class Loading(QWidget, Ui_Form):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setupUi(self)  # 假设 Ui_Form 有一个 setupUi 方法来设置 UI
        self.setWindowFlag(Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_TranslucentBackground)

        self.progressBar.setValue(0)
        self.progressBar.setRange(0, 100)

        self.next_value = 0
        QTimer.singleShot(3000, self.openMainwindow)  # 3秒后打开主窗口

        self.increment_progress()

    def openMainwindow(self):
        self.close()  # 关闭加载窗口
        self.parent().show()  # 显示父窗口

    def increment_progress(self):
        if self.next_value <= 100:
            self.progressBar.setValue(self.next_value)
            self.next_value += 5
            QCoreApplication.processEvents()
            QTimer.singleShot(100, self.increment_progress)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setWindowIcon(QIcon("./Image/logo.jpg"))
    window = MainWindow()
    sys.exit(app.exec())
