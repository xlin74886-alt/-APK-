import os
import glob
import pandas as pd
import globals

if __name__ == '__main__':
    results_dir = os.path.join(globals.working_dir, 'results')
    feature_file_list = list(glob.iglob(os.path.join(results_dir, '**/features/apk_feature.csv'), recursive=True))
    df_list = []

    cnt = len(feature_file_list)
    # 遍历文件列表，读取每个CSV文件
    for file_path in feature_file_list:
        print(cnt)
        df = pd.read_csv(file_path, encoding='utf-8')
        df_list.append(df)
        cnt = cnt - 1

    combined_df = pd.concat(df_list, ignore_index=True)
    output_file_path = os.path.join(globals.working_dir, 'all_apks_feature.csv')
    combined_df.to_csv(output_file_path, index=False, encoding='utf-8')

    print(f"所有APK的特征合并到： {output_file_path}")