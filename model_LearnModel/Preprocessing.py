import os
import re
import pandas as pd
from imblearn.over_sampling import BorderlineSMOTE


def getDataWithoutWhite(path, test):
    try:
        data = read_file(path)
    except FileNotFoundError:
        print(f"文件 {path} 未找到。")
        return None
    except Exception as e:
        print(f"读取文件时出错：{e}")
        return None
    # 读取数据
    # 正则
    data['package'] = data['package'].apply(isConform)
    # 删除指定列
    data.drop(columns=data.columns[0:1], inplace=True)
    data.drop(columns=data.columns[1:10], inplace=True)

    label_mapping = {'black': 0, 'gamble': 1, 'scam': 2, 'sex': 3, 'white': 4}
    data['target'] = data['target'].map(label_mapping)

    data = data[data['target'] != 4]

    x = data.drop(['target'], axis=1)
    y = data['target']

    if test == 0:
        borderline_smote = BorderlineSMOTE(random_state=104)
        x, y = borderline_smote.fit_resample(x, y)

    return x, y


def getDataOnlyWhite(path, test):
    try:
        data = read_file(path)
    except FileNotFoundError:
        print(f"文件 {path} 未找到。")
        return None
    except Exception as e:
        print(f"读取文件时出错：{e}")
        return None

    # 正则
    data['package'] = data['package'].apply(isConform)

    data.drop(columns=data.columns[0:1], inplace=True)
    data.drop(columns=data.columns[1:10], inplace=True)

    label_mapping = {'black': 0, 'white': 1, 'scam': 0, 'sex': 0, 'gamble': 0}
    data['target'] = data['target'].map(label_mapping)

    x = data.drop(['target'], axis=1)
    y = data['target']

    if test == 0:
        borderline_smote = BorderlineSMOTE(random_state=104)
        x, y = borderline_smote.fit_resample(x, y)

    return x, y


def get_test(path):
    try:
        data = read_file(path)
    except FileNotFoundError:
        print(f"文件 {path} 未找到。")
        return None
    except Exception as e:
        print(f"读取文件时出错：{e}")
        return None
    # 读取数据
    # 正则
    data['package'] = data['package'].apply(isConform)
    # 删除指定列
    data.drop(columns=data.columns[0:1], inplace=True)
    data.drop(columns=data.columns[1:10], inplace=True)

    data.drop(columns=data.columns[-1], inplace=True)

    return data


def isConform(package_name):
    pattern = re.compile(r'^[a-zA-Z0-9]+(\.[a-zA-Z0-9]+)+$')
    return bool(pattern.match(package_name))


def read_file(path):
    _, ext = os.path.splitext(path)

    if ext.lower() in ['.csv', '.tsv']:
        return pd.read_csv(path, encoding='gbk')
    elif ext.lower() in ['.xlsx', '.xls']:
        return pd.read_excel(path)
    else:
        raise ValueError(f"Unsupported file extension: {ext}")
