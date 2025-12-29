# -*- coding: utf-8 -*-
import os
import pandas as pd
from tqdm import tqdm
import csv
from mydict import MyDict
import globals

def nGram(md5, n):
    try:
        apk_feature_dir = os.path.join(globals.working_dir, 'results', md5, 'features')
        smali_feature_csv = os.path.join(apk_feature_dir, 'smali.csv')
        nGram_file = os.path.join(apk_feature_dir, 'ngram' + str(n) + '.csv')
        if not os.path.exists(nGram_file):
            print('提取', n, 'gram', nGram_file)
            origin = pd.read_csv(smali_feature_csv)
            mdict = MyDict()
            appName = origin["apkName"]
            appResult = origin['result']
            origin["Feature"] = origin["Feature"].astype(str)
            feature = origin["Feature"].str.split("|")
            for i, code in enumerate(feature):
                mdict.newLayer()
                if not type(code) == list:
                    continue
                for method in code:
                    length = len(method)
                    if length < n:
                        continue
                    for start in range(length - (n - 1)):
                        end = start + n
                        mdict.mark(method[start:end])

            mdict.dict['apkName'] = appName
            mdict.dict['result'] = appResult
            result = mdict.dict
            pd.DataFrame(result, index=origin.index).to_csv(nGram_file , index=False)
        else:
            print(n, 'gram已存在', nGram_file)
    except Exception as e:
            print(f'错误信息：{e}')


def mix_gram(md5: str):
    apk_feature_dir = os.path.join(globals.working_dir, 'results', md5, 'features')
    ngram2_csv = os.path.join(apk_feature_dir, 'ngram2.csv')
    ngram3_csv = os.path.join(apk_feature_dir, 'ngram3.csv')
    ngram4_csv = os.path.join(apk_feature_dir, 'ngram4.csv')
    ngramn_csv = os.path.join(apk_feature_dir, 'ngramn.csv')

    if not os.path.exists(ngramn_csv): 
        print('汇总n gram...', ngramn_csv)
        gram2_lines = []
        gram3_lines = []
        gram4_lines = []

        with open(ngram2_csv, 'r', encoding='utf-8') as f:
            gram2_lines = f.readlines()
        with open(ngram3_csv, 'r', encoding='utf-8') as f:
            gram3_lines = f.readlines()
        with open(ngram4_csv, 'r', encoding='utf-8') as f:
            gram4_lines = f.readlines()

        with open(ngramn_csv, 'w', encoding='utf-8') as fw:
            for i in tqdm(range(len(gram2_lines))):
                fw.write(gram2_lines[i].strip() + ',' + gram3_lines[i].strip()  + ',' + gram4_lines[i].strip() +'\n')
        remove_repeated_cols(md5, ngramn_csv)
        ngram2csv(md5, ngramn_csv)
    else:
        print('n gram已存在', ngramn_csv)

def remove_repeated_cols(md5: str, ngramn_csv):
    df = pd.read_csv(ngramn_csv)
    if not 'md5' in df.columns:
        print('清除重复列')
        column_name = 'apkName.1'
        if column_name in df.columns:
            df.drop(columns=[column_name], inplace=True)
        column_name = 'result.1'   
        if column_name in df.columns: 
            df.drop(columns=[column_name], inplace=True)
        column_name = 'apkName.2'
        if column_name in df.columns:
            df.drop(columns=[column_name], inplace=True)
        column_name = 'result.2'   
        if column_name in df.columns: 
            df.drop(columns=[column_name], inplace=True)
        apkName_col = df.pop('apkName')
        df.insert(0, 'apkName', apkName_col)
        df.insert(0, 'md5', md5)
        result_col = df.pop('result')
        df['result'] = result_col
        df.to_csv(ngramn_csv, index=False)
    else:
        print('无需清除重复列')

def ngram2csv(md5: str, ngramn_csv):
    try:
        apk_feature_dir = os.path.join(globals.working_dir, 'results', md5, 'features')
        ngramn_final_csv = os.path.join(apk_feature_dir, 'ngramn_final.csv')

        if os.path.exists(ngramn_final_csv):
            print('ngramn_final已存在', ngramn_final_csv)
            return

        with open(globals.grams_config_filename, 'r') as file:
            print('提取ngramn_final...', ngramn_final_csv)
            grams_header = file.readlines()
            grams_header = [item.strip() for item in grams_header]
            all_grams = {item: index for index, item in enumerate(grams_header)}
            apk_grams = [0] * len(all_grams)
            with open(ngramn_final_csv, 'w', newline='') as csv_file:
                writer = csv.writer(csv_file)
                writer.writerow(grams_header)

            df = pd.read_csv(ngramn_csv)
            items = list(df.columns)
            for item in items:
                if item in all_grams:
                    apk_grams[all_grams[item]] = 1
            row = apk_grams
            target = df.iloc[0, -1]
            row.append(target)
            with open(ngramn_final_csv, 'w', newline='') as csv_file2:
                writer = csv.writer(csv_file2)
                grams_header.append('target')
                writer.writerow(grams_header)
                writer.writerow(row)
    except Exception as e:
        print(f'错误信息：{e}')

def make_gram(md5: str):
    nGram(md5, 2)
    nGram(md5, 3)
    nGram(md5, 4)
    mix_gram(md5)
