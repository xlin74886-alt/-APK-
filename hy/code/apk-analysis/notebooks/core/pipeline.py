# -*- coding: utf-8 -*-
from tools import *
import globals
import os
import glob
import time
import initialize
from extractfeature import fetch_apk_static_features
from decompile import decompile_apk
from smalifeature import get_smali_code_feature
from ngram import make_gram
from combine import combine

def get_apk_target(apk_file, md5):
    target_file = os.path.join(globals.working_dir, 'results', md5, 'target.txt')
    with open(target_file, 'r') as file:
        target = file.readline()
        return target.strip()

def handle_single_apk(apk_file):
    md5 = md5sum(apk_file)
    target_file = os.path.join(globals.working_dir, 'results', md5, 'target.txt')
    if os.path.exists(target_file):
        print('APK已分析', md5, apk_file, get_apk_target(apk_file, md5))
        return
    print(md5, globals.working_dir)

    try:
        # 记录开始时间
        start_time = time.time()
        # 利用Androguard提取静态特征
        fetch_apk_static_features(apk_file=apk_file, md5=md5)
        # 使用Apktool和Jadx反编译得到smali文件
        decompile_apk(apk_file=apk_file)
        # 从smali文件提取指令集
        get_smali_code_feature(md5=md5)
        # 从指令集提取代码指纹特征（共3份，长度分别是2、3、4），最后将3份指纹特征合并成一个
        make_gram(md5=md5)
        # 将静态特征和指纹特征合并
        combine(md5=md5)
        # 记录结束时间
        end_time = time.time()
        # 计算执行时间
        execution_time = end_time - start_time
        s = f"{execution_time:.2f}"
        print("==================================================================================================> 执行时间:", s, "秒")
        print('记录时间...')
        time_file = os.path.join(globals.working_dir, 'results', md5, 'time.txt')
        with open(time_file, 'w') as f:
            f.write(s)
    except Exception as e:
        print(e)


def handle_apk_batch(apk_dir):
    apk_list = list(glob.iglob(os.path.join(apk_dir, '**/*.apk'), recursive=True))
    cnt = len(apk_list)
    for apk in apk_list:
        print(cnt, "-----------------------------------------------------------------------------------------------")
        handle_single_apk(apk)
        cnt = cnt - 1

def handle(apk_file):
    # 把这句初始化放在最开头
    if globals.init_flag == False:
        globals.init_flag=True
        initialize.init()
        

    # 单个APK的处理
             # 给出单个APK的路径
    handle_single_apk(apk_file)

if __name__ == '__main__':
    # 单个APK的处理
    apk_file = 'c:\\1.apk'               # 给出单个APK的路径
    handle(apk_file)

    # 批量APK的处理
    # apk_dir = '/home/luo/rjb/dataset/jiutian/data/all-in-order'                     # 给出文件夹的路径
    # handle_apk_batch(apk_dir)
    
