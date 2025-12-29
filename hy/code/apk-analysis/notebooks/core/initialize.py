import os
import pandas as pd
import globals


def init():
    get_exitsting_apks_targets_dict()
    get_given_tags_targets_dict()
    get_permissions_header()

# 获取数据集存在APK的标注（大约700个）
def get_exitsting_apks_targets_dict():
    df = pd.read_excel(globals.targets_config_excel, 'APK文件列表')
    if 'md5' in df.columns and 'result' in df.columns:
        result_dict = df.set_index('md5').T.to_dict('dict')
        globals.exitsting_apks_targets_dict = result_dict


# 获取官方给的Excel文件的标注（大约23000个）
def get_given_tags_targets_dict():
    df = pd.read_excel(globals.targets_config_excel, 'Excel标注列表')
    if 'md5' in df.columns and 'result' in df.columns:
    # 使用set_index函数将md5列设置为索引，然后使用to_dict函数的'index'参数来创建字典
        result_dict = df.set_index('md5').T.to_dict('dict')
        globals.given_tags_targets_dict = result_dict

def get_permissions_header():
    with open(globals.permisstions_config_filename, 'r') as file:
        permissions_header = file.readlines()
        globals.permissions_header = [item.strip() for item in permissions_header]

def get_features_header():
    # 读取特性文件内容并准备CSV头部
    with open(globals.features_config_filename, 'r') as file:
        features_header = file.readlines()
        globals.features_header = [item.strip() for item in features_header]
