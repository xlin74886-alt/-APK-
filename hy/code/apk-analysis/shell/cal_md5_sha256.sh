#!/bin/bash

# 指定目录
directory="/home/luo/rjb/dataset/jiutian/data/all"

# 输出CSV文件的路径
output_csv="/home/luo/rjb/dataset/jiutian/results/all/apk_checksums.csv"

# 创建或清空CSV文件，并写入标题
echo "file,md5,sha256" > "$output_csv"

# 遍历目录及其子目录中的所有apk文件
find "$directory" -type f -name "*.apk" | while read -r apk_file; do
    # 计算MD5值
    md5_value=$(md5sum "$apk_file" | awk '{print $1}')
    
    # 计算SHA256值
    sha256_value=$(sha256sum "$apk_file" | awk '{print $1}')
    
    # 直接使用文件的完整路径
    full_path="$apk_file"
    
    # 将结果写入CSV文件
    echo "\"$full_path\",$md5_value,$sha256_value" >> "$output_csv"
done

echo "Checksums have been written to $output_csv"