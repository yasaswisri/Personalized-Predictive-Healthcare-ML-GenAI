@echo off
echo ========================================
echo HealthPredict AI - Gmail Setup Helper
echo ========================================
echo.
echo This will help you set up Gmail for sending emails.
echo.
echo You need:
echo 1. Gmail address: adminteam198@gmail.com
echo 2. 16-character App Password from Gmail
echo.
echo If you don't have the App Password yet:
echo 1. Go to: https://myaccount.google.com/apppasswords
echo 2. Generate password for "HealthPredict"
echo 3. Copy the 16-character code
echo.
set /p app_password="Enter your 16-character App Password: "
echo.
echo Setting up Gmail configuration...
python quick_setup.py adminteam198@gmail.com %app_password%
echo.
echo Setup complete! Press any key to exit...
pause > nul