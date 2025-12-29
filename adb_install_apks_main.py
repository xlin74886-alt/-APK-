"""
首先要将adb所在目录加入系统环境变量
再将adb.exe AdbWinApi.dll   AdbWinUsbApi.all放入当前工作目录

安装———>打开———>抓包———>保存抓包———>关闭———>卸载
"""
import os
import time
import re
import subprocess
from auto_operate_util import My_Util
"""
本程序通过使用cmd中adb命令驱动夜神模拟器，执行APP安装打开卸载操作

6-29
难点

1.APP打开后，可能需要点击"同意协议"
*赌博软件不需要*
2.受1影响，难以触发流量
*产生SLEEP_TIME时长的流量*

6-30
异常
1.软件可以安装但是不能打开
*尝试打开后判断当前是否还在桌面的状态*
2.软件不能安装
解决*首次安装时，获取包名信息 7-01实现*

7-1
1.必须要保证测试APP安装在(973,664)坐标附近

7-6
1.使用　adb shell am start -n com.sy.a268/com.sy.a268.MainActivity 启动APK程序
2.抓包时，过滤掉Ip+Port情况

"""

class Auto_Process_Apks(object):

    def __init__(self):
        self.u=My_Util()

    def set_device(self,device):
        self.device=device

    #_____________________启动前检查_____________________
    def check_four_file(self):
        """
        启动前检查四个依赖
        :return: 缺少依赖的列表
        """
        rely_files=['aapt.exe','adb.exe','AdbWinApi.dll','AdbWinUsbApi.dll']
        work_dir=os.path.abspath('./')
        lack_rely_list=[]
        for rely_file in rely_files:
            file_abs_path=os.path.join(work_dir,rely_file)
            if os.path.isfile(file_abs_path):
                pass
            else:
                lack_rely_list.append(rely_file)
        return lack_rely_list

    def check_mitmproxy(self):
        """
        检查是否安装了mitmproxy
        :return:
        """
        try:
            import mitmproxy
            return True
        except ImportError:
            return False

    def get_devices(self):
        """
        获取现有设备
        :return:
        """
        check_devices_cmd='adb devices'
        execute_result=self.u.get_popen_result(check_devices_cmd)
        devices_list = []
        devices = re.findall(r"(.*?)	device",execute_result)
        if devices:
            devices_list.extend(devices)
            return devices_list
        else:
            return devices_list

    def get_device_wm_size(self):
        get_device_wm_size_cmd=f'adb -s {self.device} shell wm size'
        data=self.u.do_popen(get_device_wm_size_cmd)
        wm_size=re.findall('Physical size: (\d+x\d+)',''.join(data))
        if wm_size:
            device_wm_size=wm_size[0]
        else:
            device_wm_size=None
        return device_wm_size

    def get_apks(self,dir):
        """
        获取本地指定目录下所有APK文件所在绝对路径
        :param dir: 指定目录
        :return: apk所在绝对路径
        """
        apk_files=[os.path.abspath(os.path.join(dir,file)) for file in os.listdir(dir) if file.endswith('.apk')]
        if len(apk_files)!=0:
            global  apk_file_num
            apk_file_num=len(apk_files)
            return apk_files
        else:
            return None

    def get_pkgName(self,apk_path):
        """
        使用aapt命令获取包名
        :param apk_path:APK所在路径
        :return:
        """
        get_pkgName_cmd=rf'aapt dump badging  {apk_path} | find "name"'
        pkg_infos=self.u.get_popen_result(get_pkgName_cmd)
        pkgNmae=''.join(re.findall("package: name='(.*?)'",pkg_infos))
        if pkgNmae:
            return pkgNmae
        else:
            return False

    def do_install(self,apk_file):
        """
        根据本地apk所在路径安装应用
        :param apk_file: apk文件所在绝对路径
        :return: 安装状态
        """

        apk_install_cmd=rf'adb -s  {self.device} install "{apk_file}"'
        res_code=self.u.do_cmd(apk_install_cmd)
        if res_code==0:
            #print(f'{apk_name}安装成功！')
            return True
        elif res_code==1:
            #print(f'{apk_name}不存在或者已经安装，请检查！')
            return False
        else:
            #print(f'在安装{apk_name}过程中出现不可预期的错误！')
            return False

    def do_open_app(self,pkg_name,random_click,user_actions=None):
        """
        1.0点击屏幕固定位置，此操作无返回值    点击绝对位置坐标可通过开发者工具“显示指针”
        2.0通过包名，打开APP
        :return:
        """
        open_app_cmd = f'adb -s  {self.device} shell monkey -p "{pkg_name}" -c android.intent.category.LAUNCHER 1'
        self.u.do_cmd(open_app_cmd)
        gap=3
        if not  random_click=='0':
            if random_click=='1':
                if self.judge_desk_status() is False:
                    time.sleep(gap)
                    self.do_random_click()
                else:
                    time.sleep(gap)
            elif random_click=='2':
                if self.judge_desk_status() is False:
                    time.sleep(gap)
                    for action in user_actions:
                        self.u.do_cmd(action)
            time.sleep(self.SLEEP_TIME-gap)
        else:
            time.sleep(self.SLEEP_TIME)


    def change_actions(self,action_list):
        cmd_list=[]
        for a in action_list:
            action = ''.join(re.findall('\[(.*?)\]', a))
            if action == '点击':
                coordinate = re.findall('(\d+),(\d+)', a)
                x = coordinate[0][0]
                y = coordinate[0][1]
                click_cmd=self.get_click_cmd(x,y)
                cmd_list.append(click_cmd)
            elif action == '滑动':
                coordinates = re.findall('从\((\d+),(\d+)\)到\((\d+),(\d+)\)', a)
                x1 = coordinates[0][0]
                y1 = coordinates[0][1]
                x2 = coordinates[0][2]
                y2 = coordinates[0][3]
                swip_cmd=self.get_swip_cmd(x1,y1,x2,y2)
                cmd_list.append(swip_cmd)
        return cmd_list

    def get_click_cmd(self,x,y):
        click_cmd = f'adb -s  {self.device} shell input tap {x} {y}'
        return click_cmd

    def get_swip_cmd(self,x1,y1,x2,y2):
        swip_cmd = f'adb  -s  {self.device}  shell input swipe {x1} {y1} {x2} {y2}'
        return swip_cmd

    def do_random_click(self):
        """
        点两下 向左划五下   下面点五下
        :return:
        """
        for i in range(2):
            click_jump_cmd = f'adb -s  {self.device} shell input tap 975 87'
            self.u.do_cmd(click_jump_cmd)
        # 向左滑动三次
        for i in range(5):
            tab_cmd = f'adb  -s  {self.device}  shell input swipe 990 1345 99 1345'
            self.u.do_cmd(tab_cmd)
        click_point_cmd = f'adb -s  {self.device}  shell input tap 526 1705'
        self.u.do_cmd(click_point_cmd)
        # 进入APP之后   点击最底下功能按钮
        buttom_locations = [(87, 1860), (267, 1860), (451, 1860), (623, 1860), (804, 1860), (981, 1860)]
        for location in buttom_locations:
            click_cmd = f'adb -s  {self.device}  shell input tap {location[0]} {location[1]}'
            self.u.do_cmd(click_cmd)

    def set_sleep_time(self,sleep_time):
        self.SLEEP_TIME=sleep_time

    def judge_desk_status(self):
        """
        判断当前是否在桌面状态（判断app是否能打开）
        :return:
        """
        """找包名"""
        # 此命令要在APP运行期间执行
        find_pstatus_cmd = rf'adb -s  {self.device} shell dumpsys window | findstr mCurrentFocus'  # 获取当前运行的应用包名
        find_result = self.u.get_popen_result(find_pstatus_cmd)
        # 使用os.popen可以获取指令执行结果
        pkg_name = ''.join(re.findall(f'u0 (.*)/', find_result))
        flag='com.vphone.launcher'
        return True
        # if pkg_name==flag:
        #     #确实在桌面
        #     return True
        # else:
        #     return False

    def do_back_home(self):
        """
        回到桌面
        :return:
        """
        return_cmd=f'adb -s  {self.device}  shell input keyevent 3'
        self.u.do_cmd(return_cmd)

    def uninstall_app(self,pkg_name):
        """
        通过包名卸载APK
        :param pkg_name: 包名
        :return: 成功标志
        """
        try:
            uninstall_apk_cmd = rf'adb -s  {self.device} uninstall "{pkg_name}"'
            uninstall_result=self.u.get_popen_result(uninstall_apk_cmd)
            #卸载成功标志：
            uninstall_success_flag='''Success'''
            if uninstall_success_flag in uninstall_result:
                #print(f'{pkg_name}卸载成功！')
                return True
            else:
                return False
        except:
            return False

    def clean_app(self,pkg_name):
        """
        清理APP以及浏览器的后台数据
        :param pkg_name:
        :return:
        """
        clean_broswer_cmd = f'adb -s  {self.device} shell pm clear {pkg_name}'
        self.u.do_cmd(clean_broswer_cmd)

    def get_webbroswer_status(self):
        cmd=f'adb -s  {self.device} shell ps | findstr browser'
        find_result = self.u.get_popen_result(cmd)
        #程序没有运行的话，返回长度为0
        if len (find_result)==0:
            #没在运行
            return False
        else:
            #正在运行
            return True

    def clean_webbroswer(self):
        self.clean_app('com.android.browser')


    def get_current_sys_apps(self):
        """
        获取设备当前系统安装的应用
        :return:
        """
        cmd=f'adb -s  {self.device}  shell pm list packages'
        current_apps = self.u.do_popen(cmd)
        app_pkgs=[pkg.split("package:")[-1] for pkg in current_apps]
        print(str(app_pkgs))
        return app_pkgs


    def kill_program(self,program):
        """
        关闭cmd.exe停止抓包
        :return:
        """
        sub = subprocess.Popen(f'taskkill /f /t /im {program}', shell=True)
        sub.wait()

if __name__ == '__main__':

    a=Auto_Process_Apks()
    a.set_device('127.0.0.1:62001')
    a.get_current_sys_apps()