#-*-coding:utf-8-*-
import re
import os
import time
import threading
import pyperclip
import webbrowser
from tkinter import *
from tkinter import ttk
from GUI_tools import ToolTip
from tkinter import messagebox
from tkinter.filedialog import *
from auto_operate_util import My_Util
from process_result import Process_result
from adb_install_apks_main import Auto_Process_Apks


class App:
    def __init__(self):
        self.u=My_Util()
        self.a_=Auto_Process_Apks()
        self.set_window_start_flag=True
        #程序运行标志
        self.FLAG=True
        #程序启动标志
        self.START_FLAG=True
        #生成报告
        self.s_check1_state=True
        #自动关闭
        self.s_check2_state=True
        #自动触发流量
        self.s_check3_state=True
        #动作事件存储列表
        self.s_check4_state=False
        #用户拥有自定义触发动作
        self.user_action_FLAG=False
        self.action_list=[]
        self.u.make_dir('./record')
        self.u.make_dir('./logs')
        self.u.make_dir('./urls')
        self.u.make_dir('./report')
        self.time_string = self.u.get_time_string().replace(' ', '_').replace(':', '_')
        self.exception_file = f'./logs/log_{ self.time_string}.txt'
        self.record_file = './record/record_{}.txt'.format( self.time_string)
        self.urls_file = './urls/urls_{}.txt'.format( self.time_string.split('_')[0])
        self.report_path = './report'
        self.root=Tk()
        self.create_window()
        self.create_widgets()
        self.set_widgets()
        self.place_widgets()
        self.root.mainloop()

    def create_window(self):
        self.root.title('寒燕动态检测')
        self.root.resizable(0,0)
        width=830
        height=600
        left=(self.root.winfo_screenwidth()-width)/2
        top=(self.root.winfo_screenheight()-height)/2
        self.root.geometry('%dx%d+%d+%d'%(width,height,left,top))

    def create_widgets(self):
        self.btn1=ttk.Button(self.root,text='开始测试 (F10)')
        self.btn2=ttk.Button(self.root,text='停止测试 (F12)')
        self.btn3=ttk.Button(self.root,text='打开测试报告目录')
        self.btn4=ttk.Button(self.root,text='打开测试记录目录')
        self.btn5=ttk.Button(self.root,text='打开url抓取目录')
        self.btn6=ttk.Button(self.root,text='打开异常日志目录')
        self.treeview=ttk.Treeview(self.root)
        self.scrollbar_v=Scrollbar(self.root,)
        self.status_label=ttk.Label(self.root,text='这里显示事件')
        self.m=Menu()
        self.root['menu']=self.m
        self.m2=Menu(self.treeview,tearoff=False)
        self.l1_var=StringVar()
        self.l1=ttk.Label(self.root,textvariable=self.l1_var)
        self.progressbar=ttk.Progressbar(self.root)
        self.l2_var=StringVar()
        self.l2=ttk.Label(self.root,textvariable=self.l2_var,text='progress')

    def set_widgets(self):
        self.btn1.config(command=lambda :self.thread_it(self.do_start_test))
        self.btn2.config(state=DISABLED,command=lambda :self.thread_it(self.do_stop_test))
        self.btn3.config(command=lambda :os.startfile(os.path.abspath('./report')))
        self.btn4.config(command=lambda :os.startfile(os.path.abspath('./record')))
        self.btn5.config(command=lambda :os.startfile(os.path.abspath('./urls')))
        self.btn6.config(command=lambda :os.startfile(os.path.abspath('./logs')))
        self.scrollbar_v.config(orient=VERTICAL,command=self.treeview.yview)
        self.treeview['yscrollcommand']=self.scrollbar_v.set
        columns=('no','event','time')
        self.treeview.config(show='headings',columns=columns,selectmode=BROWSE,displaycolumns ='#all')
        self.treeview.column("no", anchor="center",minwidth=40,width=80, stretch=NO)
        self.treeview.column("event", anchor="center",minwidth=400,width=550, stretch=NO)
        self.treeview.column("time", anchor="center",minwidth=40,width=152, stretch=NO)
        self.treeview.heading("no", text="编号")
        self.treeview.heading("event", text="事件")
        self.treeview.heading("time", text="时间")

        self.status_var=StringVar()
        self.status_label.config(textvariable=self.status_var)

        self.s1=Menu(self.m,tearoff=False)
        self.s2=Menu(self.m,tearoff=False)
        self.s3=Menu(self.m,tearoff=False)
        self.s4=Menu(self.m,tearoff=False)
        self.s5=Menu(self.m,tearoff=False)
        self.m.add_cascade(label='开始',menu=self.s1)
        self.m.add_cascade(label='操作',menu=self.s2)
        self.m.add_cascade(label='查看',menu=self.s3)
        self.m.add_cascade(label='设置',menu=self.s4)
        self.m.add_cascade(label='关于',menu=self.s5)
        self.s3.add_command(label='查看本机IP',command=self.show_local_ip)
        self.s3.add_command(label='打开测试报告目录',command=lambda :os.startfile(os.path.abspath('./report')))
        self.s3.add_command(label='打开url抓取目录',command=lambda :os.startfile(os.path.abspath('./urls')))
        self.s3.add_command(label='打开测试记录目录',command=lambda :os.startfile(os.path.abspath('./record')))
        self.s3.add_command(label='打开异常日志目录',command=lambda :os.startfile(os.path.abspath('./logs')))
       
        self.s1.add_separator()
        self.s1.add_command(label='退出',command=self.quit_window)
        self.s4.add_command(label='首选设置',command=self.open_set_window)
        self.s4.add_separator()

        self.progressbar.config(maximum=100,value=0)
        self.l1_var.set('当前未运行')
        self.l2_var.set('0.00%')

        self.top_most_var=IntVar()
        #这里只能使用checkbutton用于开关
        self.s4.add_checkbutton(label='窗口置顶',variable=self.top_most_var,command=self.do_top_most)
        self.s2.add_command(label='开始测试 (F10)',command=lambda :self.thread_it(self.do_start_test))
        self.s2.add_separator()
        self.s2.add_command(label='停止测试 (F12)',command=lambda :self.thread_it(self.do_stop_test))
        self.s2.add_separator()
        self.s2.add_command(label='启动mitmdump',command=lambda :os.startfile('quick_start.bat'))
        self.s2.add_command(label='手动生成报告',command=self.open_write_by_hand_window)
        self.s2.entryconfig('停止测试 (F12)', state=DISABLED)
        self.s4_radio=Menu(self.s4,tearoff=False)
        self.s4.add_cascade(label='“事件”列位置',menu=self.s4_radio)
        self.event_location={'左':'w','中':'center','右':'e'}
        self.s4_radio_var=IntVar()
        self.s4_radio_var.set(1)
        for i,key in enumerate(self.event_location.keys()):
            self.s4_radio.add_radiobutton(label=key,variable=self.s4_radio_var,command=self.event_loaction_selected,value=i)
        themes=['default','clam', 'alt', 'classic','winnative']

        s4_sub = Menu(self.s4, tearoff=0)
     
        self.themevar=StringVar()
        for i,t in enumerate(themes):
            s4_sub.add_radiobutton(label=t,variable=self.themevar,command=lambda:self.thread_it(self.change_theme),value=t)
        self.m2.add_command(label='复制事件',command=self.copy_event)
        self.s4.add_command(label='设置请求域名过滤白名单',command=self.open_white_domain_list_window)
        self.s4.add_command(label='自定义流量触发动作',command=self.open_action_tigger_window)


        
        self.root.protocol('WM_DELETE_WINDOW',self.quit_window)
        self.root.bind('<F10>', self.do_start_test)
        self.root.bind('<Escape>', self.escape)
        self.treeview.bind('<Button-3>',self.do_copy_event)

    def place_widgets(self):
        self.btn1.place(x=20,y=20)
        self.btn2.place(x=150,y=20)
        self.btn3.place(x=280,y=20)
        self.btn4.place(x=425,y=20)
        self.btn5.place(x=565,y=20)
        self.btn6.place(x=695,y=20)
        self.treeview.place(x=20,y=55,width=800,height=500)
        self.scrollbar_v.place(x=803,y=55,height=500)
        self.l1.place(x=20,y=565)
        self.progressbar.place(x=93,y=565,width=680)
        self.l2.place(x=385,y=566,height=18)

    def open_white_domain_list_window(self):
        if self.u.chek_request_white_domain_txt():
            self.open_white_domain_list_window = Toplevel()
            self.open_white_domain_list_window.resizable(0, 0)
            width = 400
            height = 150
            left = (self.open_white_domain_list_window.winfo_screenwidth() - width) / 2
            top = (self.open_white_domain_list_window.winfo_screenheight() - height) / 2
            self.open_white_domain_list_window.geometry('%dx%d+%d+%d' % (width, height, left, top))
            self.open_white_domain_list_window.title('域名过滤白名单设置')
            self.white_list = [line.strip() for line in open('request_white_domain.txt', 'r', encoding='utf-8').readlines()]
            self.w_l1_var=StringVar()
            self.w_l1=ttk.Label(self.open_white_domain_list_window,textvariable= self.w_l1_var)
            self.w_l1_var.set(f'已存在白名单域名（{len(self.white_list)}个）')
            self.w_combobox=ttk.Combobox(self.open_white_domain_list_window,value=self.white_list,justify='center',)
            self.w_combobox.current(0)
            self.w_btn1=ttk.Button(self.open_white_domain_list_window,text='添加',command=self.do_add_white_url)
            ToolTip(self.w_btn1,text='添加一个新域名到白名单')
            self.w_btn2=ttk.Button(self.open_white_domain_list_window,text='删除',command=self.do_remove_white_url)
            ToolTip(self.w_btn2,text='从白名单删除一个域名')
            self.w_btn3=ttk.Button(self.open_white_domain_list_window,text='批量导入',command=self.do_import_white_url)
            ToolTip(self.w_btn3,text='从TXT文本文件中批量导入域名')
            self.w_l2_var=StringVar()
            self.w_l2=ttk.Label(self.open_white_domain_list_window,textvariable=self.w_l2_var)
            self.w_l2_var.set('向下拉列表框添加/删除/导入白名单域名，用于过滤抓包请求的url')
            self.w_l1.place(x=120,y=10)
            self.w_combobox.place(x=120,y=40)
            self.w_btn1.place(x=50,y=80)
            self.w_btn2.place(x=290,y=80)
            self.w_btn3.place(x=170,y=80)
            self.w_l2.place(x=10,y=120)
        else:
            messagebox.showwarning('警告','本地缺少request_white_domain.txt文件，请检查！')

    def write_to_white_url(self,white_list):
        try:
            aim_txt_file='request_white_domain.txt'
            os.remove(aim_txt_file)
            with open(aim_txt_file,'a',encoding='utf-8')as f:
                for white_url in white_list:
                    f.write(white_url+'\n')
        except PermissionError:
            messagebox.showwarning('警告','此文件禁止导入！')

    def do_add_white_url(self):
        new_white_url=self.w_combobox.get()
        if new_white_url in self.white_list:
            messagebox.showwarning('警告','此域名已经在白名单中，请勿重复添加！')
        else:
            if '.' in new_white_url:
                if re.match('^([a-z0-9]+(-[a-z0-9]+)*\.)+[a-z0-9]{2,}$', new_white_url):
                    self.white_list.append(new_white_url)
                    self.write_to_white_url(self.white_list)
                    self.w_combobox.config(value=self.white_list)
                    self.w_l1_var.set(f'已存在白名单域名（{len(self.white_list)}个）')
                    self.w_l2_var.set('成功加入1个url到白名单中！')
            else:
                messagebox.showwarning('警告', '添加域名不合法')

    def do_remove_white_url(self):
        current_white_url=self.w_combobox.get()
        try:
            self.white_list.remove(current_white_url)
            self.write_to_white_url(self.white_list)
            self.w_combobox.config(value=self.white_list)
            self.w_combobox.current(0)
            self.w_l1_var.set(f'已存在白名单域名（{len(self.white_list)}个）')
            self.w_l2_var.set('成功从白名单中移除1个域名！')
        except ValueError:
            messagebox.showwarning('警告', '所选域名不在白名单中！')
        except TclError:
            messagebox.showwarning('警告', '白名单中没有可选择的域名了！')

    def do_import_white_url(self):
        file = askopenfilename(title='选择要导入的TXT格式文件',initialdir='./',filetypes=[('TXT', '*.txt')])
        with open(file,'r',encoding='utf-8')as f:
            new_import_domains=f.readlines()
            new_domain_list=[]
            for domain in new_import_domains:
                domain=domain.strip()
                if not  domain in self.white_list:
                    if '.' in domain:
                        if re.match('^([a-z0-9]+(-[a-z0-9]+)*\.)+[a-z0-9]{2,}$', domain):
                            new_domain_list.append(domain)
                        else:
                            pass
            self.white_list.extend(new_domain_list)
            self.write_to_white_url(self.white_list)
            self.w_combobox.config(value=self.white_list)
            self.w_combobox.current(0)
            self.w_l1_var.set(f'已存在白名单域名（{len(self.white_list)}个）')
            self.w_l2_var.set(f'成功导入{len(new_domain_list)}个域名！')

    def show_local_ip(self):
        local_ip=self.u.get_local_ip()
        if local_ip!="127.0.0.1":
            pyperclip.copy(local_ip)
            messagebox.showinfo('提示', f'本机IP为：{local_ip}\n已成功复制到剪切板！')
        else:
            messagebox.showwarning("警告","请先连接到互联网，再使用本软件！")

    def pre_start_check(self):
        try:
            #启动之前再检查要测试的APK路径
            if not isinstance(self.apk_path,str):
                pass
            else:
                #检查是否安装了mitmproxy
                if self.a_.check_mitmproxy():
                    four_rely_file_list=self.a_.check_four_file()
                    #检查本地四个依赖是否存在
                    if len(four_rely_file_list)==0:
                        devices_=self.a_.get_devices()
                        #检查是否有可用设备
                        if len(devices_)!=0:
                            self.crawl_packet_time = self.s_spin1_var.get()
                            self.a_.set_sleep_time(self.crawl_packet_time)
                            self.a_.set_device(self.s_combobox_var.get())
                            #检查域名过滤白名单是否存在
                            if self.u.chek_request_white_domain_txt():
                                #检查流量触发checkbutton是否选中
                                device_wm_size=self.a_.get_device_wm_size()
                                if device_wm_size:
                                    #检查分辨率是否符合要求
                                    if device_wm_size=='1080x1920':
                                        #检查quick_start.bat是否存在
                                        if os.path.isfile('quick_start.bat'):
                                            if not os.path.isfile(self.urls_file):
                                                if self.s_check4_var.get()==True:
                                                    if len(self.action_list)!=0:
                                                        self.user_actions=self.a_.change_actions(self.action_list)
                                                        self.user_action_FLAG=True
                                                        self.insert_to_treeview(f'自定义触发动作编译成功!')
                                                    else:
                                                        messagebox.showerror('警告',
                                                                             f'自定义动作事件为空，请检查！')
                                                        self.insert_to_treeview(
                                                            f'自定义动作事件为空，请检查！')
                                                        return False
                                                if self.a_.judge_desk_status() is True:
                                                    return True
                                                else:
                                                    messagebox.showerror('警告',
                                                                         '请先解锁模拟器到桌面')
                                                    self.insert_to_treeview(
                                                        '请先解锁模拟器到桌面')
                                            else:
                                                messagebox.showerror('警告',
                                                                     f'{os.path.abspath(self.urls_file)}已存在，请先手动删除后再启动!')
                                                self.insert_to_treeview(
                                                    f'{os.path.abspath(self.urls_file)}已存在，请先手动删除后再启动!')
                                        else:
                                            messagebox.showerror('警告',
                                                                 f'软件根目录缺少quick_start.bat！')
                                            self.insert_to_treeview(
                                                f'软件根目录缺少quick_start.bat！')
                                    else:
                                        messagebox.showerror('警告', f'当前分辨率为{device_wm_size}，若要触发流量，请将分辨率设置为：1080x1920！')
                                        self.insert_to_treeview(f'当前分辨率为{device_wm_size}，若要触发流量，请将分辨率设置为：1080x1920！')
                                else:
                                    messagebox.showerror('警告', '未检测到可用设备！')
                                    self.insert_to_treeview('未检测到可用设备！')
                            else:
                                messagebox.showerror('错误', '本地缺少request_white_domain.txt，无法启动!')
                                self.insert_to_treeview('本地缺少request_white_domain.txt，无法启动!')
                        else:
                            messagebox.showerror('错误', '未检测到可用设备，无法启动!')
                            self.insert_to_treeview(f'未检测到可用设备，无法启动!')
                            self.open_set_window()
                    else:
                        lack_relys='\t'.join(four_rely_file_list)
                        messagebox.showerror('错误',f'软件根目录缺少{lack_relys}依赖文件，无法启动!')
                        self.insert_to_treeview(f'软件根目录缺少{lack_relys}依赖文件，无法启动!')
                else:
                    messagebox.showwarning('警告', '请先安装mitmproxy，并且进行相关设置！')
                    self.insert_to_treeview('请先安装mitmproxy，并且进行相关设置！')
        except AttributeError:
            messagebox.showwarning('警告', '请设置APK所在目录!')
            self.insert_to_treeview('请设置APK所在目录!')
            self.open_set_window()

    def do_start_test(self,*args):
        if self.START_FLAG:
            if self.pre_start_check():
                #启动quick_statrt.bat
                os.startfile('quick_start.bat')
                time.sleep(1)
                self.p = Process_result( self.time_string,self.report_path)
                self.insert_to_treeview('检查通过，开始测试.......')
                self.test_start_time=time.time()
                apks = self.a_.get_apks(self.apk_path)
                self.apk_nums=len(apks)
                self.insert_to_treeview(f'读取到{self.apk_nums}个安装包.......')
                self.START_FLAG=False
                self.s2.entryconfig('开始测试 (F10)', state=DISABLED)
                self.btn1.config(state=DISABLED)
                self.s2.entryconfig('停止测试 (F12)', state=NORMAL)
                self.btn2.config(state=NORMAL)
                self.root.bind('<F10>', '')
                self.root.bind('<F12>', self.do_stop_test)
                self.l1_var.set('测试进度：')
                for i, apk_abs_path in enumerate(apks):
                    if self.FLAG:
                        apk_name = apk_abs_path.split('\\')[-1]
                        #每个APP安装之前都先回到桌面
                        self.a_.do_back_home()
                        self.insert_to_treeview(f'尝试安装[{apk_name}].......')
                        if self.a_.do_install(apk_abs_path) is True:
                            self.insert_to_treeview(f'[{apk_name}]安装成功！')
                            pkg_name = self.a_.get_pkgName(apk_abs_path)
                            # 安装成功并且获取到了包名
                            if pkg_name:
                                # 抓取流量
                                self.insert_to_treeview(f'[{apk_name}]已经打开,开始抓包.......')
                                if self.s_check3_state:
                                    self.insert_to_treeview(f'开始执行自动触发动作，用以产生流量.......')
                                    self.a_.do_open_app(pkg_name,random_click='1')
                                elif self.user_action_FLAG:
                                    self.insert_to_treeview(f'开始执行用户自定义触发动作，用以产生流量.......')
                                    self.a_.do_open_app(pkg_name, random_click='2',user_actions=self.user_actions)
                                else:
                                    self.insert_to_treeview(f'不执行任何动作.......')
                                    self.a_.do_open_app(pkg_name, random_click='0')
                                self.insert_to_treeview(f'[{apk_name}]抓包完成.......')
                                # 是否还在桌面
                                # 是否卸载成功
                                if self.a_.uninstall_app(pkg_name) is True:
                                    self.insert_to_treeview(f'[{apk_name}]成功卸载.......')
                                    self.insert_to_treeview(f'[{apk_name}]正常测试完成.......')
                                else:
                                    self.u.save_exception(self.exception_file, '[未能成功卸载]', apk_name, apk_abs_path)
                                    self.insert_to_treeview(f'[{apk_name}]未能成功卸载')
                                    self.a_.clean_app(pkg_name)
                                    self.insert_to_treeview(f'[{apk_name}]数据已在后台清除')
                                if self.a_.get_webbroswer_status():
                                    self.a_.clean_webbroswer()
                                    self.insert_to_treeview(f'检测到浏览器正在后台运行，现已关闭......')
                            else:
                                self.u.save_exception(self.exception_file, '[安装包已损坏]', apk_name, apk_abs_path)
                                self.insert_to_treeview(f'获取[{apk_name}]包名失败，已跳过此应用！')
                        else:
                            self.u.save_exception(self.exception_file, '[无法安装]', apk_name, apk_abs_path)
                            self.insert_to_treeview(f'[{apk_name}]未能成功安装')
                        self.apk_left_nums=self.apk_nums-i-1
                        #更新进度条
                        progress='%.2f'%((1-(self.apk_left_nums/self.apk_nums))*100)
                        self.progressbar['value']=progress
                        self.l2_var.set(progress+'%')
                        self.insert_to_treeview(f'第[{i+1}]个APP测试完成，剩余[{self.apk_left_nums}]个APP未测试.......')
                        # 无论是否安装都写一行150**
                        self.u.do_write(self.urls_file)
                        record = [str(i + 1), apk_name, apk_abs_path, self.u.get_time_string()]
                        self.u.do_record(self.record_file, record)
                    else:
                        self.progressbar['value'] = 0
                        break
                if self.apk_left_nums==0:
                    self.insert_to_treeview('--------------------------------------所有APP已经测试完成--------------------------------------')
                    if self.s_check2_state==True:
                        self.a_.kill_program('cmd.exe')
                        self.insert_to_treeview('--------------------------------------mitmdump已关闭--------------------------------------')
                        self.a_.kill_program('Nox.exe')
                        self.a_.kill_program('NoxVMHandle.exe')
                        self.insert_to_treeview('--------------------------------------模拟器已关闭--------------------------------------')
                    self.test_end_time=time.time()
                    self.yield_report_start_time=time.time()
                    self.yield_report(self.urls_file,self.record_file)
                    self.yield_report_end_time = time.time()
                    self.insert_to_treeview(
                        f'--------------------------------------本次测试结束，一共消耗了:{self.u.conut_cost_time(self.test_start_time,self.test_end_time)}--------------------------------------')
                    self.insert_to_treeview(
                        f'--------------------------------------报告生成结束，一共消耗了:{self.u.conut_cost_time(self.yield_report_start_time,self.yield_report_end_time)}--------------------------------------')
                    self.set_can_start_flag()
        else:
            messagebox.showwarning('警告','程序已经启动，请勿重新启动！')

    def yield_report(self,urls_file,recod_file):
        urls = self.p.read_urls(urls_file)
        domain_ip_item=self.p.process_urls(urls)
        url_nums=len(urls)-1
        recod_content = self.p.read_recod(recod_file)
        self.insert_to_treeview('--------------------------------------开始生成TXT报告--------------------------------------')
        headers=['应用名','版本','域名','IP地址','filesha256','包名','文件路径','文件名','time_string']
        self.insert_to_treeview('\t'.join(headers))
        self.p.do_yield_report(headers)
        data_list=[]
        try:
            self.progressbar['value'] = 0
            self.l1_var.set('报告生成进度')
            self.progressbar.place(x=100, y=565, width=680)
            num=0
            for index, record_ in enumerate(recod_content):
                apk_name = record_.split('\t')[1].strip()
                apk_path = record_.split('\t')[2].strip()
                apk_dir = os.path.dirname(apk_path) #2021-11-08略作调整
                time_str = record_.split('\t')[-1].strip()
                apk_sha256 = self.p.get_sha256(apk_path)
                app_name, app_pkg_name, app_version = self.p.get2_infos(apk_path)
                domain_ips = domain_ip_item[index]
                if domain_ips != None:
                    for domain, server_ip in domain_ips.items():
                        data = [app_name, app_version, domain, server_ip, apk_sha256, app_pkg_name, apk_dir, apk_name,
                                time_str]
                        data_list.append(data)
                        self.insert_to_treeview('\t'.join(data))
                        self.p.do_yield_report(data)
                else:
                    data = [app_name, app_version, "没有测试出域名", "没有测试出IP", apk_sha256, app_pkg_name, apk_dir, apk_name,
                            time_str]
                    data_list.append(data)
                    self.insert_to_treeview('\t'.join(data))
                    self.p.do_yield_report(data)
                num += 1
                progress = '%.2f' % ((num/ url_nums) * 100)
                self.progressbar['value'] = progress
                self.l2_var.set(progress + '%')
        except:
            pass
        self.insert_to_treeview('--------------------------------------TXT报告生成成功--------------------------------------')
        try:
            #生成Excel表格Flag
            if self.s_check1_state==True:
                self.insert_to_treeview(
                    '--------------------------------------Excel报告开始生成--------------------------------------')
                self.p.write_to_excel(excel_path=self.p.excel_path,all_data=data_list)
                self.insert_to_treeview(
                    '--------------------------------------Excel报告生成成功--------------------------------------')
        except AttributeError:
            if  self.h_check1_var.get()=='1':
                self.insert_to_treeview(
                    '--------------------------------------Excel报告开始生成--------------------------------------')
                self.p.write_to_excel(excel_path=self.p.excel_path, all_data=data_list)
                self.insert_to_treeview(
                    '--------------------------------------Excel报告生成成功--------------------------------------')

    def set_can_start_flag(self):
        """
        设置开始测试
        :return:
        """
        self.FLAG=True
        self.btn2.config(state=DISABLED)
        self.s2.entryconfig('停止测试 (F12)', state=DISABLED)
        self.btn1.config(state=NORMAL)
        self.s2.entryconfig('开始测试 (F10)', state=NORMAL)
        self.root.unbind('<F12>')
        self.root.bind('<F10>',self.do_start_test)

    def set_can_stop_flag(self):
        """
        设置停止测试触发
        :return:
        """
        self.FLAG=False
        #电完停止按钮，程序又能重新运行了
        self.START_FLAG=True
        self.btn1.config(state=NORMAL)
        self.s2.entryconfig('停止测试 (F12)', state=DISABLED)
        self.btn2.config(state=DISABLED)
        self.s2.entryconfig('开始测试 (F10)', state=NORMAL)
        self.root.unbind('<F10>')
        self.root.bind('<F12>',self.do_stop_test)

    def do_stop_test(self):
        self.set_can_stop_flag()
        self.insert_to_treeview(f'--------------------------------------正在停止程序，请耐心等待!--------------------------------------')
        if self.progressbar['value']!=0:
            self.progressbar['value']=0
            self.l2_var.set('0.00%')

    def wait_for_stop(self):
        if self.progressbar['value'] != 0:
            self.progressbar['value'] = 0
            self.l2_var.set('0.00%')

    def event_loaction_selected(self):
        """
        “事件”列 所在位置设置
        :return:
        """
        index=self.s4_radio_var.get()
        location=[lo for lo in self.event_location.values()][index]
        self.treeview.column("event", anchor=location)

    def change_theme(self,):
        '''
        更换主题
        :return:
        '''
        theme=self.themevar.get()
        style = ttk.Style(self.root)
        style.theme_use(theme)

    def do_copy_event(self,event):
        """
        显示“复制事件”菜单
        :param event:
        :return:
        """
        self.m2.post(event.x_root, event.y_root)

    def copy_event(self):
        """
        复制事件
        :return:
        """
        try:
            curr_index = self.treeview.index(self.treeview.focus())
            event=[ self.treeview.item(item,"values") for item in self.treeview.get_children()][curr_index][1]
            pyperclip.copy(event)
            messagebox.showinfo('提示','选中事件已成功复制到剪切板！')
        except (AttributeError,IndexError):
            messagebox.showwarning('警告','请先选择事件！')

    def insert_to_treeview(self,content):
        """
        向Treeview中写入事件，并加入当前时间
        :param content:
        :return:
        """

        timestring=self.u.get_time_string()
        item_num=len(list(self.treeview.get_children()))
        self.treeview.insert('','end',values=(item_num+1,content,timestring))
        #每次插入treeview都会将滚动条移动至最下
        self.treeview.yview_moveto(1)

    def do_install_mitmproxy(self):
        """
        安装mitmproxy引导事件
        :return:
        """
        try:
            import mitmproxy
            messagebox.showinfo('提示','mitmproxy已经安装，无需重复安装!')
        except ImportError:
            self.u.do_cmd('pip install mitmproxy')

    def do_top_most(self):
        if self.top_most_var.get()==1:
            self.root.wm_attributes('-topmost',1)
        else:
            self.root.wm_attributes('-topmost', 0)

    #____“设置”窗口____
    def open_set_window(self):
        self.root.attributes("-disabled", 1)
        self.set_window=Toplevel()
        self.set_window.resizable(0,0)
        width=435
        height=300
        left=(self.set_window.winfo_screenwidth()-width)/2
        top=(self.set_window.winfo_screenheight()-height)/2
        self.set_window.geometry('%dx%d+%d+%d'%(width,height,left,top))
        self.set_window.title('首选设置')
        self.set_window.protocol("WM_DELETE_WINDOW",self.set_window_cancle)
        self.s_l1=ttk.Label(self.set_window,text='依赖所在目录：')
        self.s_e1_var=StringVar()
        self.s_e1=ttk.Entry(self.set_window,textvariable=self.s_e1_var)
        self.s_e1_var.set('软件所在的根目录')
        self.s_btn1=ttk.Button(self.set_window,text='选择目录')
        self.s_e1.config(state=DISABLED)
        self.s_btn1.config(state=DISABLED)

        self.s_l3=ttk.Label(self.set_window,text='选择设备：')
        self.s_combobox_var=StringVar()
        self.s_combobox=ttk.Combobox(self.set_window,justify='center',state='readonly',textvariable=self.s_combobox_var)
        self.s_btn3=ttk.Button(self.set_window,text='重新检测',command=self.re_check_devices)

        self.s_l4=ttk.Label(self.set_window,text='抓包时常(单位:秒)：')
        self.s_spin1_var=IntVar()
        self.s_spin1_var.set(30)
        s_spin1_validatecommand=self.set_window.register(self.s_spin1_update)
        self.s_spin1=ttk.Spinbox(self.set_window,from_=0,to_=3000,justify='center',increment=5,textvariable=self.s_spin1_var,validate='focusout',
              validatecommand=(s_spin1_validatecommand, '%P',))
        #循环不阻塞验证spinbox输入合法性
        self.s_spin1.after_idle(lambda: self.s_spin1.config(validate='focusout'))
        self.s_e2_var=StringVar()
        self.s_l2=ttk.Label(self.set_window,text='测试App所在目录：')
        self.s_e2=ttk.Entry(self.set_window,textvariable=self.s_e2_var)
        self.s_btn2=ttk.Button(self.set_window,text='选择目录',command=self.set_apks_dir)

        self.s_check1_var=StringVar(value='1')
        self.s_check1=ttk.Checkbutton(self.set_window,text='生成Excel报告',variable=self.s_check1_var)

        self.s_check2_var=StringVar(value='1')
        self.s_check2=ttk.Checkbutton(self.set_window,text='自动关闭模拟器/mitmproxy',variable=self.s_check2_var,command=self.show_s_check2_info)
        ToolTip(self.s_check1,text='勾选了此选项，软件会在APP自动测试结束后，自动生成Excel格式报告！')
        ToolTip(self.s_check2,text='勾选了此选项就不支持多开，请慎重考虑！')

        self.s_check3_var=BooleanVar(value=True)
        self.s_check3=ttk.Checkbutton(self.set_window,text='自动触发流量',variable=self.s_check3_var,command=self.show_wm_info)
        ToolTip(self.s_check3,text='勾选了此选项，软件会自动触发流量！')

        self.s_check4_var = BooleanVar(value=False)
        self.s_check4 = ttk.Checkbutton(self.set_window, text='使用自定义流量触发', variable=self.s_check4_var,
                                        command=self.s_check4_check)
        ToolTip(self.s_check4,'使用自定义流量触发')

        self.s_btn4=ttk.Button(self.set_window,text='保存',command=self.save_set)
        self.s_btn5=ttk.Button(self.set_window,command=self.set_window_cancle)

        now_devices=self.a_.get_devices()
        if len(now_devices)==0:
            self.s_combobox.config(value='未发现设备',foreground= 'red')
            ToolTip(self.s_combobox,text=f'未发现设备，请先打开设备，再点[重新检测]')
        else:
            self.s_combobox.config(value=now_devices,foreground= 'black')
            ToolTip(self.s_combobox,text=f'检测到{len(now_devices)}个可用设备')
        self.s_combobox.current(0)

        if self.set_window_start_flag is True:
            self.s_btn5.config(text='取消')
        else:
            self.s_btn5.config(text='放弃更改')

        try:
            if isinstance(self.apk_path,str):
                self.s_e2_var.set(self.apk_path)
        except AttributeError:
            pass
        try:
            if isinstance(self.crawl_packet_time,int):
                self.s_spin1_var.set(self.crawl_packet_time)
        except AttributeError:
            pass

        if self.s_check1_state:
            self.s_check1_var.set('1')
        else:
            self.s_check1_var.set('0')

        if self.s_check2_state:
            self.s_check2_var.set('1')
        else:
            self.s_check2_var.set('0')

        if self.s_check3_state:
            self.s_check3_var.set(True)
        else:
            self.s_check3_var.set(False)

        if self.user_action_FLAG==True:
            self.s_check4_var.set(True)
        else:
            self.s_check4_var.set(False)

        self.s_l1.place(x=10,y=30)
        self.s_e1.place(x=140,y=30)
        self.s_btn1.place(x=300,y=30)

        self.s_l2.place(x=10,y=80)
        self.s_e2.place(x=140,y=80)
        self.s_btn2.place(x=300,y=80)

        self.s_l3.place(x=10,y=130)
        self.s_combobox.place(x=140,y=130,width=145)
        self.s_btn3.place(x=300,y=130)

        self.s_l4.place(x=10,y=180)
        self.s_spin1.place(x=140,y=180,width=145)

        self.s_check1.place(x=10,y=220)
        self.s_check2.place(x=120,y=220)
        self.s_check3.place(x=300,y=220)
        self.s_check4.place(x=300,y=180)

        self.s_btn4.place(x=50,y=255)
        self.s_btn5.place(x=250,y=255)

    def show_wm_info(self):
        if self.s_check3_var.get() == True:
            if self.s_check4_var.get()==True:
                self.s_check3_var.set(False)
                messagebox.showwarning('警告', '选中此选项，就不能使用自定义触发流量动作！')
            else:
                messagebox.showinfo('提示', '请务必将模拟器设置为[手机版]且分辨率为[1080x1920]!')
        else:
            pass

    def set_apks_dir(self):
        """
        检查所设置目录是否存在.APK文件
        :return:
        """
        while True:
            self.file = askdirectory(title='App所在目录',initialdir='./')
            self.s_e2_var.set(self.file)
            apk_path = os.path.abspath(self.s_e2_var.get())
            if not re.match('\s',apk_path):
                if any([file for file in os.listdir(apk_path) if file.endswith('.apk') ]):
                    #messagebox.showinfo('提示','App目录设置成功')
                    self.s_e2_var.set(apk_path)
                    break
                #用户未选择目录
                elif apk_path==os.path.abspath('./'):
                    break
                else:
                    messagebox.showwarning('警告','此文件夹不存在安卓App(.apk)文件，请重新选择！')
                    continue
            else:
                messagebox.showwarning('警告', '不支持含有空格、tab字符的文件路径，请重新选择！')
                continue

    def save_set(self):
        """
        保存按钮触发
        :return:
        """
        if self.s_e2_var.get()!='' and self.s_spin1_var!='' :
            if not self.s_combobox_var.get()=='未发现设备':
                self.apk_path=self.s_e2_var.get()
                if self.s_check1_var.get()!='1':
                    self.s_check1_state=False
                else:
                    self.s_check1_state=True
                if self.s_check2_var.get()!='1':
                    self.s_check2_state=False
                else:
                    self.s_check2_state=True

                if self.s_check3_var.get()!=True:
                    self.s_check3_state=False
                else:
                    self.s_check3_state=True

                if self.s_check4_var.get() == True:
                    if len(self.action_list) != 0:
                        self.crawl_packet_time = self.s_spin1_var.get()
                        self.user_action_FLAG=True
                        messagebox.showinfo('提示', '保存设置成功！')
                        self.s_e2.config(state="readonly")
                        self.set_window_start_flag = False
                        self.set_window.destroy()
                    else:
                        messagebox.showerror('警告',
                                             f'自定义动作事件为空，请检查！')
                        self.insert_to_treeview(
                            f'自定义动作事件为空，请检查！')
                else:
                    messagebox.showinfo('提示', '保存设置成功！')
                    self.crawl_packet_time = self.s_spin1_var.get()
                    self.s_e2.config(state="readonly")
                    self.set_window_start_flag = False
                    self.set_window.destroy()
                    self.root.attributes("-disabled", 0)

            else:
                messagebox.showwarning('警告', '请选择设备！')
        else:
            self.apk_path =None
            self.s_spin1_var.set(30)
            messagebox.showwarning('警告','请设置正确的目录！')

    def set_window_cancle(self):
        """
        取消 按钮触发
        :return:
        """
        if self.s_btn5['text']=='取消':
            self.apk_path = None
            self.set_window.destroy()
        else:
            self.set_window.destroy()
        self.root.attributes("-disabled", 0)

    def re_check_devices(self):
        now_devices=self.a_.get_devices()
        if len(now_devices)==0:
            self.s_combobox.config(value='未发现设备',foreground= 'red')
            messagebox.showwarning('警告','未发现设备')
            self.insert_to_treeview('未发现设备')
            ToolTip(self.s_combobox,text='未发现设备，请先打开设备，再点[重新检测]')
        else:
            self.s_combobox.config(value=now_devices,foreground= 'black')
            ToolTip(self.s_combobox,text=f'检测到{len(now_devices)}个可用设备')
        self.s_combobox.current(0)

    def s_spin1_update(self,value):
        #这里必须设置返回值，要不然只改变一次数值
        if value.isdigit():
            if int(value)>self.s_spin1['to']:
                self.s_spin1_var.set(30)
                return True
        else:
            self.s_spin1_var.set(30)
            return False

    def show_s_check2_info(self):
        if self.s_check2_var.get()=='1':
            messagebox.showinfo('提示','勾选了此项，本软件就不支持多开了！')

    #____手动生成报告窗口____
    def open_write_by_hand_window(self):
        self.hand_window = Toplevel()
        self.hand_window.resizable(0, 0)
        width = 650
        height = 200
        left = (self.hand_window.winfo_screenwidth() - width) / 2
        top = (self.hand_window.winfo_screenheight() - height) / 2
        self.hand_window.geometry('%dx%d+%d+%d' % (width, height, left, top))
        self.hand_window.title('手动生成报告')
        self.hand_window.bind("WM_DELETE_WINDOW", self.set_window_cancle)

        self.h_e1_var=StringVar()
        self.h_l1=ttk.Label(self.hand_window,text='urls文件所在路径：')
        self.h_e1=ttk.Entry(self.hand_window,textvariable=self.h_e1_var)
        self.h_btn1=ttk.Button(self.hand_window,text='选择',command=self.h_set_urls_dir)

        self.h_e2_var=StringVar()
        self.h_l2=ttk.Label(self.hand_window,text='record文件所在路径：')
        self.h_e2=ttk.Entry(self.hand_window,textvariable=self.h_e2_var)
        self.h_btn2=ttk.Button(self.hand_window,text='选择',command=self.h_set_record_dir)

        self.h_btn3=ttk.Button(self.hand_window,text='开始生成',command=lambda :self.thread_it(self.h_handle_yield_report))
        self.h_btn4=ttk.Button(self.hand_window,text='取消',command=lambda :self.hand_window.destroy())

        self.h_check1_var=StringVar(value='1')
        self.h_check1=ttk.Checkbutton(self.hand_window,text='生成Excel报告',variable=self.h_check1_var)
        ToolTip(self.h_check1,text='勾选了此选项，软件会自动生成Excel报告')

        self.h_l2.place(x=5,y=20)
        self.h_e2.place(x=135,y=20,width=370)
        self.h_btn2.place(x=520,y=20)

        self.h_l1.place(x=17,y=70)
        self.h_e1.place(x=135,y=70,width=370)
        self.h_btn1.place(x=520,y=70)

        self.h_check1.place(x=250,y=110)

        self.h_btn3.place(x=100,y=140)
        self.h_btn4.place(x=400,y=140)

    def h_set_urls_dir(self):
        """
        检查所设置目录是否存在.APK文件
        :return:
        """
        file = askopenfilename(title='选择要合并的urls_文件',initialdir='./',filetypes=[('TXT', '*.txt')])
        self.h_e1_var.set(file)
        urls_dir = os.path.abspath(self.h_e1_var.get())
        self.h_e1_var.set(urls_dir)

    def h_set_record_dir(self):
        """
        检查所设置目录是否存在.APK文件
        :return:
        """
        file = askopenfilename(title='择要合并的record_文件',initialdir='./',filetypes=[('TXT', '*.txt')])
        self.h_e2_var.set(file)
        record_dir = os.path.abspath(self.h_e2_var.get())
        self.h_e2_var.set(record_dir)

    def h_handle_yield_report(self):
        urls_file=self.h_e1_var.get()
        record_file=self.h_e2_var.get()
        if urls_file!='' and record_file!='':
            self.h_btn3.config(state=DISABLED)
            time_string = self.u.get_time_string().replace(' ', '_').replace(':', '_')
            self.p=Process_result(time_string,test_report_dir='./report')
            self.thread_it(self.yield_report(urls_file,record_file))
            self.h_btn3.config(state=NORMAL)
            self.hand_window.destroy()
        else:
            messagebox.showwarning('警告','请选择正确的文件！')

    #____“自定义触发事件”窗口____
    def open_action_tigger_window(self):
        #临时存储动作事件
        self.tigger_window = Toplevel()
        self.tigger_window.resizable(0, 0)
        width = 385
        height = 300
        left = (self.tigger_window.winfo_screenwidth() - width) / 2
        top = (self.tigger_window.winfo_screenheight() - height) / 2
        self.tigger_window.geometry('%dx%d+%d+%d' % (width, height, left, top))
        self.tigger_window.title('自定义流量触发动作')
        self.t_l1=ttk.Label(self.tigger_window,text='动作')
        self.t_l2=ttk.Label(self.tigger_window,text='坐标(x,y)')
        self.t_combobox=ttk.Combobox(self.tigger_window,value=['点击','滑动'],state='readonly',justify='center')
        self.t_combobox.current(0)
        self.t_l4=ttk.Label(self.tigger_window,text='x1')
        self.t_l5=ttk.Label(self.tigger_window,text='y1')
        self.t_l6=ttk.Label(self.tigger_window,text='x2')
        self.t_l7=ttk.Label(self.tigger_window,text='y2')
        self.t_entry0_check = self.tigger_window.register(self.s_e0_check)  # 需要将函数包装一下，必要的
        self.t_entry1_check = self.tigger_window.register(self.s_e1_check)  # 需要将函数包装一下，必要的

        self.t_e0_var = StringVar()
        self.t_e0 = ttk.Entry(self.tigger_window, textvariable=self.t_e0_var,justify='center',validate = "focusout",validatecommand = (self.t_entry0_check, '%P'))
        self.t_e0.after_idle(lambda: self.t_e0.config(validate='focusout'))
        self.t_e1_var = StringVar()
        self.t_e1 = ttk.Entry(self.tigger_window, textvariable=self.t_e1_var,justify='center',validate = "key",validatecommand = (self.t_entry1_check, '%P'))
        self.t_e2_var = StringVar()
        self.t_e2 = ttk.Entry(self.tigger_window, textvariable=self.t_e2_var,justify='center',validate = "key",validatecommand = (self.t_entry1_check, '%P'))
        self.t_e3_var = StringVar()
        self.t_e3 = ttk.Entry(self.tigger_window, textvariable=self.t_e3_var,justify='center',validate = "key",validatecommand = (self.t_entry1_check, '%P'))
        self.t_e4_var = StringVar()
        self.t_e4 = ttk.Entry(self.tigger_window, textvariable=self.t_e4_var,justify='center',validate = "key",validatecommand = (self.t_entry1_check, '%P'))

        self.t_l3=ttk.Label(self.tigger_window,text='动作事件预览')
        self.t_listbox=Listbox(self.tigger_window)
        self.t_scrollbar_v=Scrollbar(self.t_listbox,orient=VERTICAL,command=self.t_listbox.yview)
        self.t_listbox['yscrollcommand']=self.t_scrollbar_v.set
        self.t_btn1=ttk.Button(self.tigger_window,text='添加',command=self.t_add_action)
        self.t_btn2=ttk.Button(self.tigger_window,text='删除',command=self.t_remove_action)
        self.t_btn3=ttk.Button(self.tigger_window,text='保存',command=self.t_do_save_action)
        self.t_btn4=ttk.Button(self.tigger_window,text='退出',command=self.t_do_cancle)
        self.t_combobox.bind('<<ComboboxSelected>>',self.swith_coordinate)

        if self.s_check4_state ==True:
            for a in self.action_list:
                action=''.join(re.findall('\[(.*?)\]',a))
                if action=='点击':
                    coordinate= re.findall('(\d+),(\d+)',a)
                    x=coordinate[0][0]
                    y=coordinate[0][1]
                    self.t_listbox.insert(END, f'[点击]   ({int(x)},{int(y)})')
                elif action=='滑动':
                    coordinates = re.findall('从\((\d+),(\d+)\)到\((\d+),(\d+)\)', a)
                    x1=coordinates[0][0]
                    y1=coordinates[0][1]
                    x2=coordinates[0][2]
                    y2=coordinates[0][3]
                    self.t_listbox.insert(END, f'[滑动]   从({int(x1)},{int(y1)})到({int(x2)},{int(y2)})')
        else:
            pass
        self.t_e0.place(x=230, y=30, width=80)
        self.t_l1.place(x=30,y=10)
        self.t_l2.place(x=245,y=10)

        self.t_combobox.place(x=10,y=30,width=80)
        self.t_l3.place(x=10,y=60)
        self.t_listbox.place(x=10,y=80,height=200,width=180)
        self.t_scrollbar_v.place(x=160,y=0,height=197)
        self.t_btn1.place(x=230,y=80)
        self.t_btn2.place(x=230,y=135)
        self.t_btn3.place(x=230,y=190)
        self.t_btn4.place(x=230,y=245)

    def swith_coordinate(self,event):
        #Combobox值改变触发函数
        if self.t_combobox.get()=='点击':
            # comboboxselected触发事件
            self.t_e1.place_forget()
            self.t_e2.place_forget()
            self.t_e3.place_forget()
            self.t_e4.place_forget()
            self.t_e1_var.set('')
            self.t_e2_var.set('')
            self.t_e3_var.set('')
            self.t_e4_var.set('')
            self.t_l4.place_forget()
            self.t_l5.place_forget()
            self.t_l6.place_forget()
            self.t_l7.place_forget()
            self.t_l2.place(x=245, y=10)
            self.t_e0.place(x=230, y=30, width=80)
        elif self.t_combobox.get()=='滑动':
            self.t_l2.place_forget()
            self.t_e0.place_forget()
            self.t_e0_var.set('')
            self.t_l4.place(x=130, y=10)
            self.t_l5.place(x=200, y=10)
            self.t_l6.place(x=270, y=10)
            self.t_l7.place(x=340, y=10)
            self.t_e1.place(x=110,y=30,width=60)
            self.t_e2.place(x=180,y=30,width=60)
            self.t_e3.place(x=250,y=30,width=60)
            self.t_e4.place(x=320,y=30,width=60)

    def s_e0_check(self,content):
        if re.match('^\d{0,4},\d{0,4}$',content) or content == "":
            return True
        else:
            messagebox.showwarning('警告','请输入类似于100,200的正确的坐标！')
            self.t_e0_var.set('')
            return False

    def s_e1_check(self,content):
        # 如果不加上==""的话，就会发现删不完。总会剩下一个数字 isdigit函数：isdigit函数方法检测字符串是否只由数字组成。
        if re.match('\d{0,4}$',content) or content == "":
            return True
        else:
            return False

    def t_add_action(self):
        action=self.t_combobox.get()
        if action=='点击':
            try:
                coordinate=self.t_e0_var.get()
                x,y=coordinate.split(',')
                if x!='' and y!='':
                    self.t_listbox.insert(END,f'[点击]   ({int(x)},{int(y)})')
                else:
                    messagebox.showerror('警告','输入坐标不完整，请检查！')
            except ValueError:
                messagebox.showerror('警告', '输入坐标不完整，请检查！')
        elif  action=='滑动':
            x1=self.t_e1_var.get()
            y1=self.t_e2_var.get()
            x2=self.t_e3_var.get()
            y2=self.t_e4_var.get()
            if x1!='' and y1!='' and x2!='' and y2!='':
                self.t_listbox.insert(END,f'[滑动]   从({int(x1)},{int(y1)})到({int(x2)},{int(y2)})')
            else:
                messagebox.showerror('警告','输入坐标不完整，请检查！')
        else:
            pass
        self.t_listbox.yview_moveto(1)

    def t_do_save_action(self):
        all_actions=[action for action in self.t_listbox.get(0,END)]
        if len(all_actions)!=0:
            self.s_check4_state=True
            self.action_list=all_actions
            self.tigger_window.destroy()
        else:
            messagebox.showwarning('警告','保存动作不能为空！')

    def t_remove_action(self):
        try:
            current_index=self.t_listbox.curselection()[0]
            self.action_list.pop(current_index)
            self.t_listbox.delete(current_index)
        except IndexError :
            messagebox.showwarning('警告','请先选中要删除的动作！')

    def t_do_cancle(self):
        if len(self.action_list)==0:
            self.tigger_window.destroy()
        else:
            ret=messagebox.askyesno('退出','确定不保存事件就退出吗？')
            if ret:
                self.action_list.clear()
                self.tigger_window.destroy()

    def s_check4_check(self):
        if self.s_check4_var.get()==True:
            if self.s_check3_var.get()==True:
                messagebox.showwarning('警告','选中此选项，就不能选自动触发流量！')
                self.s_check4_var.set(False)
            else:
                self.open_action_tigger_window()
        else:
            pass
    def escape(self,event):
        self.quit_window()

    def quit_window(self):
        ret=messagebox.askyesno('退出','是否要退出？')
        if ret:
            self.root.destroy()

    def thread_it(self,func,*args):
        t=threading.Thread(target=func,args=args)
        t.setDaemon(True)
        t.start()

if __name__ == '__main__':
    a=App()