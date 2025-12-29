import sys
import os

# 插入路径到搜索路径的最前面
sys.path.insert(0, 'D:/rjb/deep_eye/hy/code/apk-analysis/notebooks/core')

# 直接导入 tools 和 globals 模块
import tools
import globals

# 直接导入 pipeline 模块中的 handle 函数
from pipeline import handle

# 示例使用
file_path = "D:/rjbdate-zip/batch1/3.apk"  # 修改为有效的文件路径
if not os.path.exists(file_path):
    raise FileNotFoundError(f"文件 {file_path} 不存在")

handle(file_path)
print("MD5:", tools.md5sum(file_path))
print("handle:", handle(file_path))