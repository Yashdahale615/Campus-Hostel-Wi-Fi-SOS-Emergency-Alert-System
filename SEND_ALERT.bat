@echo off
cls
echo ╔══════════════════════════════════════════════════════════════╗
echo ║                                                              ║
echo ║          🚨 CAMPUS SOS - SEND EMERGENCY ALERT 🚨            ║
echo ║                                                              ║
echo ╚══════════════════════════════════════════════════════════════╝
echo.
echo Choose how to send alert:
echo.
echo 1. Web Browser (EASIEST - Recommended)
echo 2. Interactive Command Line
echo 3. Desktop GUI Application
echo 4. Send Quick Test Alert
echo 5. Exit
echo.
set /p choice="Enter your choice (1-5): "

if "%choice%"=="1" goto web
if "%choice%"=="2" goto cli
if "%choice%"=="3" goto gui
if "%choice%"=="4" goto test
if "%choice%"=="5" goto end

:web
echo.
echo Opening web browser...
echo URL: http://localhost:8080/sender
echo.
start http://localhost:8080/sender
echo.
echo ✅ Browser opened!
echo    Fill the form and click "SEND EMERGENCY ALERT"
echo.
pause
goto end

:cli
echo.
echo Starting interactive command-line sender...
echo.
python send_alert.py
pause
goto end

:gui
echo.
echo Starting desktop GUI application...
echo.
python sos_sender.py
if %errorlevel% neq 0 (
    echo.
    echo ❌ GUI failed to start!
    echo.
    echo ALTERNATIVE: Use web browser instead
    echo Opening browser...
    start http://localhost:8080/sender
)
pause
goto end

:test
echo.
echo Sending test alert...
echo.
python test_sender_cli.py
echo.
pause
goto end

:end
echo.
echo Thank you for using Campus SOS!
echo.
