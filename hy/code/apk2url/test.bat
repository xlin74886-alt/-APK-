@echo off
setlocal enabledelayedexpansion

REM 设置目标目录
set "target_dir=D:\app\apk2url\results\037a90603dd0a06f629d71db29171e5b\apktool"
REM 设置输出文件
set "output_file=urls.txt"

REM 清空输出文件
> %output_file% echo.

REM 遍历目标目录下的所有文件
for /r "%target_dir%" %%F in (*) do (grep -rIoE '(\b(https?)://|www\.)[-A-Za-z0-9+&@#/%?=~_|!:,.;]*[-A-Za-z0-9+&@#/%=~_|]' "%%F" >> "%OUTPUTFILE%")

echo URLs extracted and saved to %output_file%