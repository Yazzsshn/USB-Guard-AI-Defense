# 🛡️ AI-Powered USB Guard & BadUSB Simulation

This project demonstrates a **HID (Human Interface Device) Attack** using a Raspberry Pi Pico and a corresponding **Behavioral-Based Defense System** written in Python. It's designed to detect and block automated keystroke injection attacks (BadUSB) using anomaly detection and pattern recognition.

## 🚀 How It Works
1. **The Attack:** The Raspberry Pi Pico acts as a "BadUSB" device, mimicking a human keyboard to open a text editor and type unauthorized commands.
2. **The Defense (USB Guard):** A background Python script monitors keystroke speed (CPS - Characters Per Second) and scans for suspicious command patterns (e.g., `powershell`, `cmd`, `regedit`).
3. **The Prevention:** If an anomaly is detected, the script automatically terminates the input listener to protect the system.

## 🛠️ Features
- **Anomaly Detection:** Flags input speeds exceeding human limits (20+ chars/sec).
- **Pattern Recognition:** Detects malicious keywords in real-time.
- **CircuitPython Integration:** Easy-to-deploy HID attack scripts for Raspberry Pi Pico.

## 📁 Repository Structure
- `/attack`: Contains `code.py` for Raspberry Pi Pico (CircuitPython).
- `/defense`: Contains `usb_guard.py` for the monitoring system.

## 📸 Demo
![USB Guard Demo](assets/demo.png)

## ⚖️ Disclaimer
This project is for educational and ethical hacking purposes only. Do not use it on systems you do not own.