@echo off
setlocal EnableExtensions DisableDelayedExpansion
pushd "%~dp0" || exit /b 1
echo MilkFrog Studio 1.0 - Windows / Blender 5.3
echo [1] Practice - render frame 12   [2] Practice - 26 PNG frames
echo [3] Starbase V28                 [4] NYC Shot01 PNG
echo [5] NYC Shot02 R6                [6] PosterLoop R20 all
echo [7] Tide R22 all                 [8] Tide five test frames
echo [9] Tide check only              [A] Fix4   [B] Fix5   [C] Fix6
echo [Q] Quit
choice /c 123456789ABCQ /n /m "Select: "
set "N=%errorlevel%"
if %N% LSS 1 exit /b 1
if %N% GEQ 13 exit /b 0
if %N% LEQ 2 goto demo
if %N%==3 set "RUN=01-Starbase-V28\Render.cmd"
if %N%==4 set "RUN=02-NYC-Shot01\render_01_win.bat"
if %N%==5 set "RUN=03-NYC-Shot02-R6\02-Final-1080.bat"
if %N%==6 set "RUN=R20\START.bat"
if %N% GEQ 7 set "RUN=R22\START.bat"
if %N%==10 set "RUN=03-NYC-Shot02-Fix4\01-Render-Fix4.bat"
if %N%==11 set "RUN=03-NYC-Shot02-Fix5\01-Render-Fix5.bat"
if %N%==12 set "RUN=03-NYC-Shot02-Fix6\01-Render-Fix6.bat"
set "MODE="
if %N%==6 set "MODE=all"
if %N%==7 set "MODE=all"
if %N%==8 set "MODE=test"
if %N%==9 set "MODE=check"
if not exist "%RUN%" goto missing
call "%RUN%" %MODE%
exit /b %errorlevel%
:demo
set "RUN=Studio\Practice.blend"
if not exist "%RUN%" goto missing
if not defined BLENDER_EXE set "BLENDER_EXE=%ProgramFiles%\Blender Foundation\Blender 5.3\blender.exe"
if not exist "%BLENDER_EXE%" for %%I in (blender.exe) do set "BLENDER_EXE=%%~$PATH:I"
if not exist "%BLENDER_EXE%" goto blender
set "JOB=-f 12"
if %N%==2 set "JOB=-a"
set "OUT=%CD%\Preview-%RANDOM%-%RANDOM%"
mkdir "%OUT%" || goto failed
"%BLENDER_EXE%" -b --factory-startup --disable-autoexec "%RUN%" -o "%OUT%\Practice-####" -F PNG %JOB%
if errorlevel 1 goto failed
echo Done. See "%OUT%"
pause
exit /b 0
:missing
echo Missing "%RUN%". Extract the matching archive next to START.cmd.
goto failed
:blender
echo Install Blender 5.3 or set BLENDER_EXE to blender.exe with its full path.
:failed
pause
exit /b 1
