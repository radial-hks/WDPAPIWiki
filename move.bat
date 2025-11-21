@echo off
setlocal enabledelayedexpansion

:: 设置当前目录为目标目录
set "RootDir=%~dp0"

echo ==========================================
echo 正在将所有子文件夹中的 .md 文件移动到根目录...
echo ==========================================

:: 1. 遍历并移动 .md 文件
:: /r 表示递归遍历
for /r "%RootDir%" %%f in (*.md) do (
    :: 获取文件所在的父目录路径
    set "FileDir=%%~dpf"
    
    :: 如果文件不在根目录下，则移动
    if /i "!FileDir!" neq "%RootDir%" (
        echo 正在移动: "%%f"
        :: move /y 表示如果根目录有同名文件直接覆盖 (如果不希望覆盖去掉 /y)
        move /y "%%f" "%RootDir%"
    )
)

echo.
echo ==========================================
echo 正在清理空的子文件夹...
echo ==========================================

:: 2. 删除空的子文件夹
:: 使用 dir /ad /b /s 列出所有文件夹
:: 使用 sort /r 倒序排列（先处理最深层的文件夹，这样如果子文件夹删了导致父文件夹变空，父文件夹也能被删掉）
for /f "delims=" %%d in ('dir /ad /b /s "%RootDir%" ^| sort /r') do (
    :: 尝试删除文件夹，2>nul 屏蔽错误信息（如果文件夹不为空，rd 命令会失败但不报错）
    rd "%%d" 2>nul
)

echo.
echo 处理完成！
pause