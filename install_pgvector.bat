@echo off
echo Installing pgvector for PostgreSQL 16...

copy /Y "%TEMP%\pgvector_extract\lib\vector.dll" "C:\Program Files\PostgreSQL\16\lib\"
if %errorlevel% neq 0 (
    echo ERROR: Failed to copy vector.dll. Run this script as Administrator.
    pause
    exit /b 1
)

copy /Y "%TEMP%\pgvector_extract\share\extension\vector*" "C:\Program Files\PostgreSQL\16\share\extension\"
if %errorlevel% neq 0 (
    echo ERROR: Failed to copy extension files. Run this script as Administrator.
    pause
    exit /b 1
)

echo pgvector installed successfully!
pause
