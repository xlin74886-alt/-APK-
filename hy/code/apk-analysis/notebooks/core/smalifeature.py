# -*- coding: utf-8 -*-

import os
import codecs
import globals
from ware import Ware

bytecode_map = {
    #M指令集
    "mov":"M",
    "move":"M",
    "move/from16":"M",
    "move/16":"M",
    "move-wide":"M",
    "move-wide/from16":"M",
    "move-wide/16":"M",
    "move-object":"M",
    "move-object/from16":"M",
    "move-object/16":"M",
    "move-result":"M",
    "move-result-wide":"M",
    "move-result-object":"M",
    "move-exception":"M",
    #R指令集
    "return-void":"R",
    "return":"R",
    "return-wide":"R",
    "return-object":"R",
    #G指令集
    "goto":"G",
    "goto/16":"G",
    "goto/32":"G",
    #I指令集
    "if-eq":"I",
    "if-ne":"I",
    "if-lt":"I",
    "if-ge":"I",
    "if-gt":"I",
    "if-le":"I",
    "if-eqz":"I",
    "if-nez":"I",
    "if-ltz":"I",
    "if-gez":"I",
    "if-gtz":"I",
    "if-lez":"I",
    #T指令集
    "aget":"T",
    "aget-wide":"T",
    "aget-object":"T",
    "aget-boolean":"T",
    "aget-byte":"T",
    "aget-char":"T",
    "aget-short":"T",
    "iget":"T",
    "iget-wide":"T",
    "iget-object":"T",
    "iget-boolean":"T",
    "iget-byte":"T",
    "iget-char":"T",
    "iget-short":"T",
    "sget":"T",
    "sget-wide":"T",
    "sget-object":"T",
    "sget-boolean":"T",
    "sget-byte":"T",
    "sget-char":"T",
    "sget-short":"T",
    #P指令集
    "aput":"P",
    "aput-wide":"P",
    "aput-object":"P",
    "aput-boolean":"P",
    "aput-byte":"P",
    "aput-char":"P",
    "aput-short":"P",
    "iput":"P",
    "iput-wide":"P",
    "iput-object":"P",
    "iput-boolean":"P",
    "iput-byte":"P",
    "iput-char":"P",
    "iput-short":"P",
    "sput":"P",
    "sput-wide":"P",
    "sput-object":"P",
    "sput-boolean":"P",
    "sput-byte":"P",
    "sput-char":"P",
    "sput-short":"P",
    #V指令集
    "invoke-virtual":"V",
    "invoke-super":"V",
    "invoke-direct":"V",
    "invoke-static":"V",
    "invoke-interface":"V",
    "invoke-virtual/range":"V",
    "invoke-super/range":"V",
    "invoke-direct/range":"V",
    "invoke-static/range":"V",
    "invoke-interface/range":"V",
}


class DataFile:

    def __init__(self, path):
        self.f = codecs.open(path, 'w', 'utf-8')
        self.f.write("apkName,Feature,result\n")

    def append(self, name, feature, result):
        self.f.write(
            "".join([name, ",", feature, ",", str(result), "\n"])
        )

    def close(self):
        self.f.close()

def get_target_from_dict(md5):
    existing_target = ''
    given_target = ''
    if md5 in globals.exitsting_apks_targets_dict:
        existing_target = globals.exitsting_apks_targets_dict[md5]['target']
    if md5 in given_target:
        given_target = globals.given_tags_targets_dict[md5]['target']
    if len(existing_target) > 0:
        return existing_target
    if len(given_target) > 0:
        return given_target
    return 'unknown'

# def save_target_to_file(md5, target):
#     apk_target_file = os.path.join(globals.working_dir, 'results', md5, 'target.txt')
#     with open(apk_target_file, 'w') as file:
#         file.write(target)

def get_smali_code_feature(md5: str):
    apk_feature_dir = os.path.join(globals.working_dir, 'results', md5, 'features')
    smali_feature_csv = os.path.join(apk_feature_dir, 'smali.csv')
    apk_apktool_dir = os.path.join(globals.working_dir, 'results', md5, 'apktool')
    if not os.path.exists(smali_feature_csv):
        print('提取smali...')
        f = DataFile(smali_feature_csv)
        apk_target = get_target_from_dict(md5)
        # save_target_to_file(md5, apk_target)
        ware = Ware(apk_apktool_dir, apk_target)
        ware.extractFeature(f)
    else:
        print('smali已存在')