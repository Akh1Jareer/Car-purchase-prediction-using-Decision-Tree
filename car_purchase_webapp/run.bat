@echo off
title Car Purchase Prediction
echo.
echo Installing required packages...
pip install -r requirements.txt
echo.
echo Starting Car Purchase Predictor...
echo.
echo Open this address in Chrome:
echo http://127.0.0.1:5000
echo.
echo Press Ctrl+C to stop the server.
python app.py
pause
