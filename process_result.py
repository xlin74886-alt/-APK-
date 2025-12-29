from collections import Counter
import os
import re
import subprocess
import xlwt
import dns.resolver
import hashlib


class Process_result(object):
    def __init__(self,monthday,test_report_dir):
        self.monthday=monthday
        self.urls_path = rf'./urls\urls_{monthday}.txt'
        self.record_path = rf'./record\record_{monthday}.txt'
        self.test_report_file = test_report_dir+f'/test_report_{monthday}.txt'
        self.excel_path = self.test_report_file.replace('.txt', '.xls')
        self.test_report_path = re.sub(self.test_report_file.split('\\')[-1], '', self.test_report_file)

    def read_urls(self,urls_file):
        aim_string='-'*150
        urls_content=[]
        with open(urls_file,'r',encoding='utf-8')as f:
            urls_content.extend(f.readlines())
        urls=''.join(urls_content).split(aim_string)
        return urls

    def process_urls(self,urls):
        data_list = []
        for chunk in urls:
            domain_ip_item = {}
            lines = chunk.split('\n')
            lines.remove('')#先清理掉开头的''
            if len(lines)==0 or lines==['']:
                data_list.append(None)
            else:
                for line in lines:
                    if line != '':
                        line_data = line.split('\t')
                        domain = line_data[1]
                        ip = line_data[2]
                        if domain not in domain_ip_item.keys():
                            domain_ip_item[domain] = ip
                data_list.append(domain_ip_item)
        data_list.pop(-1)#最后将无用的最后一个None弹出
        return data_list

    def read_recod(self,record_file):
        with open(record_file,'r',encoding='utf-8')as f:
            recod_content=f.readlines()
        return recod_content

    def get2_infos(self,apkfile):
        get_infos_cmd = r'aapt dump badging {}'.format(apkfile)
        print(get_infos_cmd)
        try:
            find_str = subprocess.Popen(get_infos_cmd, shell=True, stdout=subprocess.PIPE)
            find_str = find_str.stdout.read().decode('utf-8',errors='ignore')
            fail_string = 'ERROR: dump failed'
            if not fail_string in find_str:
                appNmae = re.findall("application: label='(.*?)' icon=", find_str)[0]
                pkgName = re.findall("package: name='(.*?)'", find_str)[0]
                versionName = re.findall("versionName='(.*?)'", find_str)[0]
                if not  appNmae:
                    appNmae="[未获取到应用名]"
                if not  pkgName:
                    pkgName="[未获取到应用包名]"
                if not  versionName:
                    versionName="[未获取到应用版本号]"
                return appNmae, pkgName, versionName
            else:
                return '[安装包损坏]', '[安装包损坏]', '[安装包损坏]'
        except:
            return '[安装包损坏]', '[安装包损坏]', '[安装包损坏]'

    def get_sha256(self,apk_file):
        try:
            with open(apk_file, "rb") as f:
                sha256obj = hashlib.sha256()
                sha256obj.update(f.read())
                hash_value = sha256obj.hexdigest()
                return hash_value
        except:
            return '[未获取到Sha256]'

    def do_yield_report(self,*args):
        with open(self.test_report_file,'a',encoding='utf-8')as f:
            f.write('\t'.join(*args)+'\n')

    def write_to_excel(self,excel_path,all_data):
        workbook = xlwt.Workbook()
        worksheet = workbook.add_sheet('sheet', cell_overwrite_ok=True)
        headers=['应用名','版本','域名','IP地址','filesha256','包名','文件路径','文件名']
        worksheet.write(0,0, headers[0])
        worksheet.write(0,1, headers[1])
        worksheet.write(0,2, headers[2])
        worksheet.write(0,3, headers[3])
        worksheet.write(0,4, headers[4])
        worksheet.write(0,5, headers[5])
        worksheet.write(0,6, headers[6])
        worksheet.write(0,7, headers[7])
        for index, data in enumerate(all_data):
            worksheet.write(index+1, 0, data[0])
            worksheet.write(index+1, 1, data[1])
            worksheet.write(index+1, 2, data[2])
            worksheet.write(index+1, 3, data[3])
            worksheet.write(index+1, 4, data[4])
            worksheet.write(index+1, 5, data[5])
            worksheet.write(index+1, 6, data[6])
            worksheet.write(index+1, 7, data[7])
        workbook.save(excel_path)
if __name__ == '__main__':
    urls_path = r'./urls/urls_2021-08-18.txt'
    p=Process_result("2021-08-18",'')
    # p=Process_result("2021-07-26",'')
    urls=p.read_urls(urls_path)
    domain_ip_list=p.process_urls(urls)
    # reco_='./record/record_2021-07-26_11_03_09.txt'
    # print(p.read_recod(reco_))
    domain_ip=domain_ip_list[0]
    for k,v in domain_ip.items():
        print(k,v)