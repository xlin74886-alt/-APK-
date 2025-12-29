# -*- coding: utf-8 -*-

from typing import List
import json
import os
import csv
from androguard.core.bytecodes.apk import APK 
from tools import md5sum
import globals

def analyze(filename: str, md5: str):
    a = APK(filename)
    res = {}

    res['apk_file'] = filename
    res['package'] = a.get_package()
    res['app_name'] = a.get_app_name()
    res['md5'] = md5
    print(a.get_app_name(), md5, filename)
    res['app_icon'] = a.get_app_icon()
    res['android_version_code'] = a.get_androidversion_code()
    res['android_version_name'] = a.get_androidversion_name()
    res['android_version_code'] = a.get_androidversion_code()
    res['min_sdk_version'] = a.get_min_sdk_version()
    res['max_sdk_version'] = a.get_max_sdk_version()
    res['target_sdk_version'] = a.get_target_sdk_version()
    res['effective_target_sdk_version'] = a.get_effective_target_sdk_version()
    res['signature_names'] = a.get_signature_names()
    res['signature_name'] = a.get_signature_name()
    res['is_signed'] = int(a.is_signed())
    if a.is_signed():
        # Test if signed v1 or v2 or both
        res['is_signed_with'] = "{}".format("both" if a.is_signed_v1() and a.is_signed_v2() else "v1" if a.is_signed_v1() else "v2")
    else:
        res['is_signed_with'] = None
    res['certificates'] = []
    for cert in a.get_certificates():
        c = {}
        c['sha1'] = cert.sha1.hex()
        c['sha256'] = cert.sha256.hex()
        c['issuer_human_friendly'] = cert.issuer.human_friendly
        c['subject_human_friendly'] = cert.subject.human_friendly
        c['hash_algo'] = cert.hash_algo
        c['signature_algo'] = cert.signature_algo
        c['serial_number'] = cert.serial_number
        res['certificates'].append(c)
    res['features'] = a.get_features()
    res['permissions'] = a.get_permissions()
    # res['requested_permissions'] = a.get_requested_permissions()
    # res['uses_implied_permission_list'] = a.get_uses_implied_permission_list() 
    res['files'] = a.get_files()
    # files_information = []
    # for t in a.get_files_information():
    #     files_information.append(t)
    # res['files_information'] = files_information
    res['providers'] = a.get_providers()
    res['receivers'] = a.get_receivers()
    res['libraries'] = a.get_libraries()
    res['services'] = a.get_services()
    # manifest = a.get_android_manifest_xml()
    return res

# 提取单个APK文件的静态特征
def fetch_apk_static_features(apk_file: str, md5: str):
    try: 
        apk_feature_dir = os.path.join(globals.working_dir, 'results', md5, 'features')
        apk_feature_static_json = os.path.join(apk_feature_dir, 'static.json')
        if not os.path.exists(apk_feature_dir):
            os.makedirs(apk_feature_dir)
        if not os.path.isfile(apk_feature_static_json):
            print('提取静态特征JSON...', apk_feature_static_json)
            res = analyze(apk_file, md5)
            with open(apk_feature_static_json, 'w', encoding='utf-8') as f:
                f.write(json.dumps(res, indent=4, ensure_ascii=False))
        else:
            print("静态特征JSON已存在", apk_feature_static_json)


        apk_feature_static_json_to_csv(md5)
        
    except Exception as e:
        print(apk_file, e)

class ApkInfo:
    def __init__(self) -> None:
        self.apk_file = None
        self.package = None
        self.app_name = None
        self.md5 = None
        self.app_icon = None
        self.android_version_code = None
        self.android_version_name = None
        self.min_sdk_version = None
        self.max_sdk_version = None
        self.target_sdk_version = None
        self.effective_target_sdk_version = None
        self.signature_name = None
        self.is_signed = None
        self.features = []
        self.permissions = []

def apk_feature_static_json_to_csv(md5: str):
    apk_feature_dir = os.path.join(globals.working_dir, 'results', md5, 'features')
    apk_feature_static_json = os.path.join(apk_feature_dir, 'static.json')
    apk_feature_static_csv = os.path.join(apk_feature_dir, 'static.csv')

    if os.path.isfile(apk_feature_static_csv):
        print('静态特征CSV已存在', apk_feature_static_csv)
        return

    print('提取静态特征CSV...', apk_feature_static_csv)

    apk_info_list = []    
    apk = ApkInfo()
    load_dict = []

    with open(apk_feature_static_json,'r', encoding='UTF-8') as f:
        load_dict = json.load(f)
        t = load_dict['apk_file']
        apk.apk_file = 'null' if t == None or t == '' else t

        t = load_dict['package']
        apk.package = 'null' if t == None or t == '' else t

        # t = load_dict['app_name']
        # apk.app_name = 'null' if t == None or t == '' else t

        t = load_dict['md5']
        apk.md5 = 'null' if t == None or t == '' else t

        t = load_dict['app_icon']
        apk.app_icon = 'null' if t == None or t == '' else t

        t = load_dict['android_version_code']
        apk.android_version_code = 'null' if t == None or t == '' else t

        t = load_dict['android_version_name']
        apk.android_version_name = 'null' if t == None or t == '' else t

        t = load_dict['min_sdk_version']
        apk.min_sdk_version = 'null' if t == None or t == '' else t

        t = load_dict['max_sdk_version']
        apk.max_sdk_version = 'null' if t == None or t == '' else t

        t = load_dict['target_sdk_version']
        apk.target_sdk_version = 'null' if t == None or t == '' else t

        t = load_dict['effective_target_sdk_version']
        apk.effective_target_sdk_version = 'null' if t == None or t == '' else t

        t = load_dict['signature_name']
        apk.signature_name = 'null' if t == None or t == '' else t

        t = load_dict['is_signed']
        apk.is_signed = 'null' if t == None or t == '' else t

        apk.permissions = load_dict['permissions']

        apk.features = load_dict['features']

    csv_sub_header = [
            'apk_file', 
            'package', 
            # 'app_name', 
            'md5', 
            'app_icon', 
            'android_version_code', 
            'android_version_name', 
            'min_sdk_version', 
            'max_sdk_version', 
            'target_sdk_version', 
            'effective_target_sdk_version', 
            'signature_name', 
            'is_signed']

    # print('csv_sub_header', len(csv_sub_header))

    # with open(globals.permisstions_config_filename, 'r') as file:
    #     permissions_header = file.readlines()

    # # 移除每行末尾的换行符和可能的空白字符
    # permissions_header = [item.strip() for item in permissions_header]
    # # print('permissions_header', len(permissions_header))

    # 读取特性文件内容并准备CSV头部
    # with open(globals.features_config_filename, 'r') as file:
    #     features_header = file.readlines()

    # # 移除每行末尾的换行符和可能的空白字符
    # features_header = [item.strip() for item in features_header]
    # # print('features_header', len(features_header))

    csv_header = csv_sub_header + globals.permissions_header + globals.features_header
    # print('csv_header', len(csv_header))


    # 将apk列表信息写入CSV文件
    with open(apk_feature_static_csv, 'w', newline='') as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(csv_header)  # 写入头部
        apk_info_list.append(apk)
        for apk in apk_info_list:
            # 待写入的行
            row = [ apk.apk_file, 
                    apk.package, 
                    # apk.app_name, 
                    apk.md5,
                    apk.app_icon, 
                    apk.android_version_code,
                    apk.android_version_name,
                    apk.min_sdk_version,
                    apk.max_sdk_version,
                    apk.target_sdk_version,
                    apk.effective_target_sdk_version,
                    apk.signature_name,
                    apk.is_signed
                ]

            all_permissions = {item: index for index, item in enumerate(globals.permissions_header)}
            # print(len(all_permissions))
            apk_permissions = [0] * len(all_permissions)
            
            for item in apk.permissions:
                if item in all_permissions:
                    apk_permissions[all_permissions[item]] = 1
            # print(apk_permissions)

            all_features = {item: index for index, item in enumerate(globals.features_header)}
            apk_features = [0] * len(all_features)
            for item in apk.features:
                if item in all_features:
                    apk_features[all_features[item]] = 1


            row = row + apk_permissions + apk_features
            # print('row', len(row))
            writer.writerow(row)
    
