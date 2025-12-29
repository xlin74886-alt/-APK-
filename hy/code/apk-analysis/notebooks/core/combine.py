import os
import pandas as pd
import globals

def combine(md5):
    apk_feature_dir = os.path.join(globals.working_dir, 'results', md5, 'features')
    apk_feature_static_csv = os.path.join(apk_feature_dir, 'static.csv')
    ngramn_final_csv = os.path.join(apk_feature_dir, 'ngramn_final.csv')
    apk_feature_csv = os.path.join(apk_feature_dir, 'apk_feature.csv')
    if os.path.exists(apk_feature_csv):
        print('APK特征文件已存在', apk_feature_csv)
        return 
    if os.path.exists(apk_feature_static_csv) and os.path.exists(ngramn_final_csv):
        print('合并特征...')
        print('读取第一个CSV文件')
        # 读取第一个CSV文件
        df1 = pd.read_csv(apk_feature_static_csv, encoding='gb2312')

        print('读取第二个CSV文件')
        # 读取第二个CSV文件
        df2 = pd.read_csv(ngramn_final_csv, encoding='gb2312')

        # 合并两个DataFrame
        # 使用axis=1沿着列的方向合并
        print('合并两个DataFrame')
        df_combined = pd.concat([df1, df2], axis=1)

        print('将合并后的DataFrame保存到新的CSV文件')
        # 将合并后的DataFrame保存到新的CSV文件
        df_combined.to_csv(apk_feature_csv, index=False, encoding='gb2312')

        # 得到APK类型
        target = df_combined.iloc[0, -1]

        print('将APK类型保存到文件')
        # 将APK类型保存到文件
        save_target_to_file(md5, target)

def save_target_to_file(md5, target):
    print('保存目标...')
    apk_target_file = os.path.join(globals.working_dir, 'results', md5, 'target.txt')
    with open(apk_target_file, 'w', encoding='gb2312') as file:
        file.write(target)