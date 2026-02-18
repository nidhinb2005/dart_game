@echo off
echo ================================
echo  Dart Game Launcher
echo ================================
echo.
echo 1. Generate CSS backgrounds
echo 2. Open Game in Browser
echo 3. Start Web Server
echo 4. Exit
echo.
set /p choice="Choose option (1-4): "

if "%choice%"=="1" (
    echo.
    echo Running Python background generator...
    python generate_backgrounds.py
    pause
    goto menu
)

if "%choice%"=="2" (
    echo.
    echo Opening Dart Game...
    start dart_game.html
    exit
)

if "%choice%"=="3" (
    echo.
    echo Starting web server at http://localhost:8000
    echo Press Ctrl+C to stop the server
    echo.
    python -m http.server 8000
    exit
)

if "%choice%"=="4" (
    exit
)

:menu
cls
goto start
:start
echo.
echo Choose an option...
