@echo off
REM Helper script to run tests with various configurations on Windows
REM Usage: run_tests.bat <browser> [options]

setlocal enabledelayedexpansion

REM Set default values
set BROWSER=%1
if "%BROWSER%"=="" set BROWSER=chrome

set HEADLESS=true
set PARALLEL=false
set REPORT=true
set COVERAGE=false
set ALLURE=false
set LOG_LEVEL=INFO
set SLOW_MOTION=0

REM Parse additional arguments
set arg_index=2
:parse_args
if "%2"=="" goto args_done
if "%2"=="--headless" set HEADLESS=true & shift & goto parse_args
if "%2"=="--no-headless" set HEADLESS=false & shift & goto parse_args
if "%2"=="--parallel" set PARALLEL=true & shift & goto parse_args
if "%2"=="--coverage" set COVERAGE=true & shift & goto parse_args
if "%2"=="--allure" set ALLURE=true & shift & goto parse_args
if "%2"=="--slow-motion" set SLOW_MOTION=%3 & shift & shift & goto parse_args
if "%2"=="--no-report" set REPORT=false & shift & goto parse_args
shift
goto parse_args

:args_done
REM Print header
cls
echo ================================
echo Playwright Test Execution
echo ================================
echo Browser: %BROWSER%
echo Headless: %HEADLESS%
echo Parallel: %PARALLEL%
echo Coverage: %COVERAGE%
echo Allure: %ALLURE%
echo Timestamp: %date% %time%
echo ================================
echo.

REM Create reports directory
if not exist "Reports" mkdir Reports

REM Build pytest command
set PYTEST_CMD=pytest Playwright\tests\ --browser_name %BROWSER%

REM Add headless flag
if "%HEADLESS%"=="true" (
    set PYTEST_CMD=!PYTEST_CMD! --headless
)

REM Add slow motion
if %SLOW_MOTION% gtr 0 (
    set PYTEST_CMD=!PYTEST_CMD! --slow_motion %SLOW_MOTION%
)

REM Add reporting
if "%REPORT%"=="true" (
    for /f "tokens=2-4 delims=/ " %%a in ('date /t') do (set mydate=%%c%%a%%b)
    for /f "tokens=1-2 delims=/:" %%a in ('time /t') do (set mytime=%%a%%b)
    set PYTEST_CMD=!PYTEST_CMD! --html=Reports\report-%BROWSER%-%mydate%_%mytime%.html --self-contained-html
)

REM Add coverage
if "%COVERAGE%"=="true" (
    set PYTEST_CMD=!PYTEST_CMD! --cov=Playwright --cov-report=html:Reports\coverage --cov-report=term-missing
)

REM Add allure
if "%ALLURE%"=="true" (
    set PYTEST_CMD=!PYTEST_CMD! --alluredir=Reports\allure-results
)

REM Add parallel execution
if "%PARALLEL%"=="true" (
    set PYTEST_CMD=!PYTEST_CMD! -n auto
)

REM Add verbose
set PYTEST_CMD=!PYTEST_CMD! -v

REM Run tests
echo Running Command:
echo !PYTEST_CMD!
echo.

!PYTEST_CMD!

if %ERRORLEVEL% equ 0 (
    echo.
    echo ✅ Tests passed successfully!
    
    if "%ALLURE%"=="true" (
        echo.
        echo Generating Allure report...
        allure generate Reports\allure-results -o Reports\allure-report --clean
        if %ERRORLEVEL% equ 0 (
            echo ✅ Allure report generated!
            echo Open: Reports\allure-report\index.html
        ) else (
            echo ⚠️  Allure CLI not found
        )
    )
    
    exit /b 0
) else (
    echo.
    echo ❌ Tests failed!
    exit /b 1
)
