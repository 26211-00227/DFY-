@echo off
setlocal
pushd "%~dp0" || exit /b 1
set "out=whale-cruise-60s.mp4"
if exist "%out%" goto verify
copy /b part00+part01+part02+part03+part04+part05+part06 "%out%" >nul || goto fail
:verify
powershell.exe -NoProfile -Command "if ((Get-FileHash -LiteralPath 'whale-cruise-60s.mp4' -Algorithm SHA256).Hash -ne '1180486279ad88ad3e7c249a426e471a8e543d6c3c2283c89cb8a09f2023a95f') {exit 1}" || goto fail
echo Verified original MP4.
start "" "%out%"
popd
exit /b 0
:fail
echo Could not restore or verify. Extract the entire ZIP into a fresh folder and try again.
pause
popd
exit /b 1
