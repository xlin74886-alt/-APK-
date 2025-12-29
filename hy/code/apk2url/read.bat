@echo off
setlocal enabledelayedexpansion

:: 读取temp.txt文件的第2行并保存到变量MD5中
for /f "skip=1 delims=" %%A in (temp.txt) do (
    set MD5=%%A
    goto :continue
)

:continue
:: 输出MD5值
echo 第2行的内容是: %MD5%

endlocal