@echo off
REM Smart Vision Pro Launcher
REM Use this script to start the application

cd /d "%~dp0"

REM Activate virtual environment and run with proper environment setup
.venv\Scripts\python.exe -c "
import sys
import os

# Critical: Set PATH to include system directories for DLL loading
os.environ['PATH'] = os.environ.get('PATH', '') + ';' + os.environ.get('SystemRoot', 'C:\\Windows') + '\\System32'

# Set project root in path
project_root = os.path.dirname(os.path.abspath(__file__))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

# Import cv2 before mediapipe (required on Windows)
import cv2

from PyQt5 import QtWidgets, QtCore
from modules import SmartVisionPro

QtWidgets.QApplication.setAttribute(QtCore.Qt.AA_EnableHighDpiScaling, True)
QtWidgets.QApplication.setAttribute(QtCore.Qt.AA_UseHighDpiPixmaps, True)

app = QtWidgets.QApplication(sys.argv)
window = SmartVisionPro()
window.show()
sys.exit(app.exec_())
"
