@echo off
setlocal EnableExtensions DisableDelayedExpansion
set "src=%~dp0install\tidebook.css"
set "themes=%APPDATA%\Typora\themes"
set "dest=%themes%\tidebook.css"
if not defined APPDATA goto missing
if not exist "%themes%\" goto missing
if not exist "%src%" goto missing
for %%F in ("%src%") do if %%~zF EQU 0 goto missing
if exist "%dest%\" goto failed
if not exist "%dest%" goto install

"%SystemRoot%\System32\fc.exe" /b "%src%" "%dest%" >nul
if errorlevel 2 goto failed
if not errorlevel 1 goto done
set "backup=%dest%.bak.%RANDOM%-%RANDOM%"
if exist "%backup%" goto failed
copy /b /-y "%dest%" "%backup%" <nul >nul || goto failed
echo Backup saved to "%backup%"

:install
set "stage=%themes%\.tidebook-%RANDOM%-%RANDOM%.tmp"
if exist "%stage%" goto failed
copy /b /-y "%src%" "%stage%" <nul >nul || goto failed
move /y "%stage%" "%dest%" >nul || goto failed

:done
echo Tidebook is installed. Restart Typora and select Themes - Tidebook.
pause
exit /b 0

:missing
echo Extract the entire ZIP and open Typora at least once before installing.
:failed
echo Installation stopped. You can manually copy install\tidebook.css to the
echo folder shown by Preferences - Appearance - Open Theme Folder in Typora.
pause
exit /b 1
