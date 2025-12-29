# !/usr/bin/env Python
# coding=utf-8
import os
import socket
import time
import subprocess

class My_Util(object):
    #_____________________cmd命令执行_____________________
    def do_cmd(self,cmd):
        """
        执行一个cmd命令
        :param cmd:
        :return:
        """
        res_code=os.system(cmd)
        return res_code

    def do_popen(self,cmd):
        result = os.popen(cmd)
        # 返回的结果是一个<class 'os._wrap_close'>对象，需要读取后才能处理
        context = result.read()
        data = []
        for line in context.splitlines():
            if line !='':
                data.append(line)
        result.close()
        return data

    def get_popen_result(self,cmd):
        """
        执行一串cmd命令获取执行结果
        :param cmd:
        :return:
        """
        find_str = subprocess.Popen(cmd, shell=True, stdout=subprocess.PIPE)
        execute_result = find_str.stdout.read().decode('utf-8',errors='ignore')
        return execute_result

    #_____________________exception处理_____________________
    def save_exception(self,exceptino_file,type,apk_name, apk_abs_path):
        timestamp = time.time()
        timestruct = time.localtime(timestamp)
        time_string = time.strftime('%Y-%m-%d %H:%M:%S', timestruct)
        with open(exceptino_file,'a',encoding='utf-8')as f:
            data=type+'\t'+apk_name+'\t'+apk_abs_path+'\t'+time_string+'\n'
            f.write(data)

    def do_write(self,txt_path):
        """
        每次测试完一个APK都将（150个-）写入文件便于分析
        :param txt_path:要写入的TXT文本文件
        :return:
        """
        #判断流量日志文件是否存在
        # if os .path.isfile(txt_path):#这句话影响了1.6-test版本之前所有报告的生成
        with open(txt_path,'a',encoding='utf-8')as f:
            f.write('-'*150+'\n')

    def do_record(self,record_txt,*args):
        """
        用于产生测试报告，记录测试顺序
        :return:
        """
        with open(record_txt,'a',encoding='utf-8')as f:
            data='\t'.join(*args)
            f.write(data+'\n')

    def get_time_string(self):
        """
        获取时间字符串
        :return: 时间字符串
        """
        timestamp = time.time()
        timestruct = time.localtime(timestamp)
        time_string = time.strftime('%Y-%m-%d %H:%M:%S', timestruct)
        return time_string

    def conut_cost_time(self,s_time,end_time):
        """
        通过插入Treeview中事件指定文本
        计算《测试》耗时
        注：此事件不包括生成报告耗时
        :return:
        """
        seconds = end_time- s_time
        m, s = divmod(seconds, 60)
        h, m = divmod(m, 60)
        cost_time="%d小时%d分钟%d秒" % (h, m, s)
        return cost_time

    def get_local_ip(self):
        # 获取本机电脑名
        myname = socket.getfqdn(socket.gethostname())
        # 获取本机ip
        local_ip = socket.gethostbyname(myname)
        return local_ip

    #_____________________域名过滤白名单_____________________
    def chek_request_white_domain_txt(self):
        """
        检查request_white_domain.txt是否存在
        :return:
        """
        if os.path.isfile(os.path.abspath('./request_white_domain.txt')):
            return True
        else:
            return False



    #_____________________创建文件夹_____________________
    def make_dir(self,dirPath):
        try:
            os.mkdir(dirPath)
        except:
            pass


if __name__ == '__main__':
    print(My_Util().get_local_ip())
