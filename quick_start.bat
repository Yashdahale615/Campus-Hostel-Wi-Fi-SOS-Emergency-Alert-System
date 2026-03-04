@echo off
echo ========================================
echo Campus Wi-Fi SOS Emergency Alert System
echo ========================================
echo.
echo Choose an option:
echo.
echo 1. Install Dependencies
echo 2. Run Receiver Hub (Security Office)
echo 3. Run Web Dashboard (Browser Access)
echo 4. Run SOS Sender (Student App)
echo 5. Run System Tests
echo 6. Exit
echo.
set /p choice="Enter your choice (1-6): "

if "%choice%"=="1" goto install
if "%choice%"=="2" goto receiver
if "%choice%"=="3" goto dashboard
if "%choice%"=="4" goto sender
if "%choice%"=="5" goto test
if "%choice%"=="6" goto end

:install
echo.
echo Installing dependencies...
pip install -r requirements.txt
echo.
echo Installation complete!
pause
goto end

:receiver
echo.
echo Starting Receiver Hub...
echo This will open a GUI window for monitoring alerts.
echo.
python receiver_hub.py
pause
goto end

:dashboard
echo.
echo Starting Web Dashboard...
echo Access from browser at: http://localhost:8080
echo.
python web_dashboard.py
pause
goto end

:sender
echo.
echo Starting SOS Sender...
echo This will open a form to send emergency alerts.
echo.
python sos_sender.py
pause
goto end

:test
echo.
echo Running system tests...
echo.
python test_system.py
echo.
pause
goto end

:end
echo.
echo Thank you for using Campus SOS System!
echo.
