#!/usr/bin/env python3
"""Launcher for Smart Vision Pro

This launcher ensures proper environment setup for Windows DLL loading.
Usage: python run.py
"""
import os
import sys

# Critical: Add System32 to PATH BEFORE importing mediapipe (Windows DLL loading fix)
# This must happen before ANY imports that depend on Windows DLLs
os.environ['PATH'] = os.environ.get('SystemRoot', 'C:\\Windows') + '\\System32;' + os.environ.get('PATH', '')

# Set PYTHONPATH to ensure proper module resolution
os.environ['PYTHONPATH'] = os.path.dirname(os.path.abspath(__file__))

# Ensure project root is in path for proper module imports
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

# Now import and run
from modules import SmartVisionPro
from PyQt5 import QtWidgets, QtCore

if __name__ == "__main__":
    QtWidgets.QApplication.setAttribute(QtCore.Qt.AA_EnableHighDpiScaling, True)
    QtWidgets.QApplication.setAttribute(QtCore.Qt.AA_UseHighDpiPixmaps, True)
    
    app = QtWidgets.QApplication(sys.argv)
    window = SmartVisionPro()
    window.show()
    sys.exit(app.exec_())


