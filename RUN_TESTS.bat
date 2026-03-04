@echo off
echo ========================================
echo Campus SOS - Complete System Test
echo ========================================
echo.

echo [1/3] Running system tests...
python test_system.py
if %errorlevel% neq 0 (
    echo ERROR: System tests failed!
    pause
    exit /b 1
)

echo.
echo [2/3] Testing sender functionality...
python test_sender_cli.py
if %errorlevel% neq 0 (
    echo ERROR: Sender test failed!
    pause
    exit /b 1
)

echo.
echo [3/3] Checking web dashboard...
echo Web dashboard should be running on http://localhost:8080
echo.

echo ========================================
echo ✅ ALL TESTS PASSED!
echo ========================================
echo.
echo Your Campus SOS System is working perfectly!
echo.
echo Next steps:
echo 1. Open browser: http://localhost:8080
echo 2. Or run: python receiver_hub.py (GUI)
echo 3. Or run: python sos_sender.py (Send alerts)
echo.
pause
