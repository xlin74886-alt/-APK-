@echo off
setlocal enabledelayedexpansion

REM 获取输入参数
set "APKFILE=%~1"

REM 获取文件名（不带扩展名）
set "BASENAME=%~n1"

REM 设置工作目录
set "WORKDIR=D:\\rjb\\output"

REM 检查路径格式
@REM if "%APKFILE:~0,2%"==".\\" (
@REM     set "APKPATH=%CD%\%APKFILE:~2%"
@REM ) else if "%APKFILE:~1,1%"=="\" (
@REM     set "APKPATH=%APKFILE%"
@REM ) else (
@REM     set "APKPATH=%CD%\%APKFILE%"
@REM )
set "APKPATH=%APKFILE%"

REM 计算MD5哈希值
certutil -hashfile "%APKPATH%" MD5 > temp.txt

REM 读取temp.txt文件并提取MD5哈希值
set "MD5="
for /f "skip=1 delims=" %%A in (temp.txt) do (
    set "MD5=%%A"
    goto :next
)

:next
REM 去除前缀和空格
set "MD5=%MD5:MD5 的 D:\app\apk2url\1.txt 哈希:=%"
set "MD5=%MD5: =%"

REM 删除临时文件
@REM del temp.txt

REM 定义目录变量
set "DECOMPILEDIR=%WORKDIR%\results\%MD5%"
set "APKTOOLDIR=%DECOMPILEDIR%\apktool"

REM 输出变量值（可选）
echo BASENAME=%BASENAME%
echo WORKDIR=%WORKDIR%
echo APKPATH=%APKPATH%
echo MD5=%MD5%
echo DECOMPILEDIR=%DECOMPILEDIR%
echo APKTOOLDIR=%APKTOOLDIR%

if exist "%APKTOOLDIR%" (
    echo %APKTOOLDIR% 已存在
) else (
    REM 创建目录
    mkdir "%DECOMPILEDIR%"
    REM apktool反编译
    apktool d "%APKPATH%" -o "%APKTOOLDIR%"
)

exit

REM 结束脚本
endlocal

REM 注释掉pause命令
REM pause

exit

