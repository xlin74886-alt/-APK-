@echo off
setlocal enabledelayedexpansion

REM 获取输入参数
set "APKFILE=%~1"

REM 获取文件名（不带扩展名）
set "BASENAME=%~n1"

REM 设置工作目录
set "WORKDIR=D:\app\apk2url"

REM 检查路径格式
if "%APKFILE:~0,2%"==".\\" (
    set "APKPATH=%CD%\%APKFILE:~2%"
) else if "%APKFILE:~1,1%"=="\" (
    set "APKPATH=%APKFILE%"
) else (
    set "APKPATH=%CD%\%APKFILE%"
)

REM 计算MD5哈希值
certutil -hashfile "%APKPATH%" MD5 > md5.txt

REM md5.txt文件并提取MD5哈希值
set "MD5="
for /f "skip=1 delims=" %%A in (md5.txt) do (
    set "MD5=%%A"
    goto :next
)

:next
REM 去除前缀和空格
set "MD5=%MD5:MD5 的 D:\app\apk2url\1.txt 哈希:=%"
set "MD5=%MD5: =%"

REM 删除临时文件
del md5.txt

REM 定义目录变量
set "DECOMPILEDIR=%WORKDIR%\results\%MD5%"
set "APKTOOLDIR=%DECOMPILEDIR%\apktool"
set "ENDPOINTDIR=%DECOMPILEDIR%\endpoints"

REM 输出变量值（可选）
echo BASENAME=%BASENAME%
echo WORKDIR=%WORKDIR%
echo APKPATH=%APKPATH%
echo MD5=%MD5%
echo DECOMPILEDIR=%DECOMPILEDIR%
echo APKTOOLDIR=%APKTOOLDIR%
echo ENDPOINTDIR=%ENDPOINTDIR%

@REM if exist "%ENDPOINTDIR%" (
@REM     echo %ENDPOINTDIR% 已存在
@REM ) else (
    mkdir "%ENDPOINTDIR%"
    set "OUTPUTFILE=urls.txt"
    for /r "%DECOMPILEDIR%" %%F in (*) do (
    grep -rIoE '(\b(https?)://|www\.)[-A-Za-z0-9+&@#/%?=~_|!:,.;]*[-A-Za-z0-9+&@#/%=~_|]' "%%F" >> "%OUTPUTFILE%"
)

@REM )

REM 结束脚本
endlocal

REM 注释掉pause命令
REM pause

