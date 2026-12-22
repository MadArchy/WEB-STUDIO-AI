@echo off
setlocal
cd /d "%~dp0"
for %%I in ("%~dp0.") do set "AGENTE=%%~fI"

if exist "%AGENTE%\..\web-studio-ai\backend\serve_portal.py" (
  set "ESTUDIO=%AGENTE%\..\web-studio-ai"
) else (
  set "ESTUDIO=%AGENTE%\.."
)

netstat -ano | findstr /R /C:"127.0.0.1:8095 .*LISTENING" >nul
if errorlevel 1 (
  start "Vitrina - puerto 8095" /min cmd /c "cd /d "%ESTUDIO%\backend" && python serve_portal.py"
) else (
  echo La vitrina ya estaba activa en el puerto 8095.
)

netstat -ano | findstr /R /C:"127.0.0.1:8096 .*LISTENING" >nul
if errorlevel 1 (
  start "Agente de diseno - puerto 8096" /min cmd /c "cd /d "%AGENTE%" && python agente\servidor.py"
) else (
  echo El agente ya estaba activo en el puerto 8096.
)

timeout /t 3 /nobreak >nul
start "" http://127.0.0.1:8095/index.html
start "" http://127.0.0.1:8096/
echo.
echo Vitrina: http://127.0.0.1:8095/index.html
echo Agente:  http://127.0.0.1:8096/
echo Los servidores siguen abiertos en sus ventanas minimizadas.
endlocal
