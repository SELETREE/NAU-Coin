@echo off
cd /d "%~dp0"
title NAU testnet miner
echo.
echo  NAU (New Gold) TESTNET miner. Test coins have NO value. Code is not audited.
echo.
where py >nul 2>nul
if errorlevel 1 goto nopython
py -m pip install -q -r requirements.txt
if errorlevel 1 goto pipfail
if exist wallet.pem goto haswallet
echo  No wallet found. Creating one. You will choose a passphrase.
echo  Nothing shows while you type it. WRITE IT DOWN: it cannot be recovered.
echo.
py wallet.py new
if not exist address.txt goto nowallet
:haswallet
if not exist address.txt goto noaddress
set /p ADDR=<address.txt
set PEER=
for /f "usebackq eol=# tokens=*" %%p in ("peers.txt") do set PEER=%%p
echo.
echo  Your address: %ADDR%
echo  Back up wallet.pem and your passphrase. Never share them.
echo.
if "%PEER%"=="" goto solo
echo  Connecting to %PEER% and mining. Close this window or press Ctrl+C to stop.
echo.
py node.py --mine %ADDR% --peer %PEER%
goto end
:solo
echo  No peer listed in peers.txt, so you are mining alone on your own chain.
echo.
py node.py --mine %ADDR%
goto end
:nopython
echo  Python was not found. Install Python 3.10 or newer from python.org,
echo  tick "Add python.exe to PATH" in the installer, then run this file again.
goto end
:pipfail
echo  Installing the required packages failed. Check your internet connection and try again.
goto end
:nowallet
echo  The wallet was not created. Run this file again and retype the passphrase carefully.
goto end
:noaddress
echo  wallet.pem exists but address.txt is missing. Delete wallet.pem ONLY if it holds no coins you want, then run again.
:end
echo.
pause
