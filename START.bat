
@echo off

title Student Internship Readiness Predictor

echo ==========================================
echo STUDENT INTERNSHIP READINESS PREDICTOR
echo ==========================================

echo.
echo Installing required libraries...

python -m pip install flask numpy scikit-learn

if errorlevel 1 (
    echo.
    echo Library installation failed!
    pause
    exit /b 1
)

echo.
echo Starting Student Internship Predictor...

python app.py

pause
