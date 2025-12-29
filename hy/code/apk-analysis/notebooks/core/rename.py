import globals
import os
import glob
import tools


if __name__ == '__main__':
    data_base_dir = '/home/luo/rjb/dataset/jiutian/data/all-in-order/t'
    apks = list(glob.iglob(os.path.join(data_base_dir, '*.apk'), recursive=True))

    try:
        cnt = len(apks)
        for apk in apks:
            md5 = tools.md5sum(apk)
            old_file = apk
            dir_path = os.path.dirname(old_file)
            new_file = os.path.join(dir_path, md5 + '.apk')
            if not os.path.exists(new_file):
                os.rename(old_file, new_file)
            print(cnt, md5, new_file, old_file)
            cnt = cnt - 1
    except Exception as e:
        print(e)
