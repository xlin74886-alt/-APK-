@echo off
setlocal enabledelayedexpansion

:: 计算1.txt的MD5值
certutil -hashfile 1.txt MD5 > temp.txt

:: 读取MD5值并保存到变量MD5中
for /f "skip=1 tokens=1*" %%A in (temp.txt) do (
    set MD5=%%A
    goto :continue
)

:continue
:: 删除临时文件
del temp.txt

:: 输出MD5值
echo MD5值是: %MD5%

endlocal