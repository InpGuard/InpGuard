@echo off
chcp 65001 >nul
echo ==============================================
echo  InpGuard 打包脚本
echo  产物：dist\InpGuard.exe（单文件、无控制台）
echo ==============================================

REM 如你的主程序文件名是 PG.py，把下面 main.py 改成 PG.py 即可
pyinstaller ^
  --name InpGuard ^
  --onefile ^
  --windowed ^
  --noconsole ^
  --clean ^
  main.py

echo.
echo 打包完成，exe 位于 dist 文件夹
pause
