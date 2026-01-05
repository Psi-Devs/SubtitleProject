@echo off
REM Activate venv from E drive
call E:\PROJECTS\Subtitle\venv\Scripts\activate.bat

REM Run autosub with passed arguments
python autosub.py %*