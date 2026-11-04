@echo off
echo ========================================================
echo   OIBSIP - Push to GitHub (Gallachandana1/OIBSIP)
echo ========================================================
echo.
echo Make sure you have created the empty repository on GitHub first:
echo   https://github.com/new
echo   Repository Name: OIBSIP
echo   Visibility: Public
echo.
pause
echo Pushing commits to https://github.com/Gallachandana1/OIBSIP.git ...
git push -u origin main
echo.
if %ERRORLEVEL% equ 0 (
    echo ========================================================
    echo   SUCCESS! All tasks have been pushed to GitHub!
    echo   View online: https://github.com/Gallachandana1/OIBSIP
    echo ========================================================
) else (
    echo.
    echo If prompted, sign in with your GitHub username (Gallachandana1)
    echo and a GitHub Personal Access Token (PAT).
)
pause

