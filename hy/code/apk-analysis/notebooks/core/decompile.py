# -*- coding: utf-8 -*-
import subprocess

def decompile_apk(apk_file):
    print('反编译:', apk_file)
    command = "D:\\rjb\\deep_eye\\hy\\code\\apk-analysis\\notebooks\\core\\decompile.bat " + apk_file
    print(apk_file)
    subprocess.run(command, shell=True)
    # sp = subprocess.Popen(command, stdin=subprocess.PIPE)
    # sp.stdin.write(b"\r\n")  # send the CR/LF for pause
    # sp.stdin.close()  # close so that it will proceed
    # print('继续...')
    # p = subprocess.Popen(["D:\\rjb\\deep_eye\\hy\\code\\apk-analysis\\notebooks\\core\\decompile.bat ", apk_file],
    #                  bufsize=1, stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    # while p.poll() is None:
    #     line = p.stdout.readline()
    #     if line.startswith('Press any key to continue'):
    #         p.communicate('\r\n')


if __name__ == '__main__':
    decompile_apk("c:\\1.apk")
    
    