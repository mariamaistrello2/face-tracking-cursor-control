Head Mouse Control
==================

## Overview

This project turns your head movements into mouse control using a webcam. It uses facial landmark tracking to detect your nose position and move the cursor, while blink detection can trigger mouse clicks.

## Features

- Real-time face tracking with MediaPipe
- Nose-based cursor movement
- Blink-based mouse clicking
- Adjustable dead zone and precision zones for velocity control
- Toggle control on/off with the space bar
- Exit with the Esc key

## Requirements

- Python 3.10+ (the project was tested with Python 3.11)
- Webcam
- Windows environment

## Installation

Create virtual environment:

python -m venv venv

Activate:

Windows:
venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt

## Running

python main.py

## Controls
- Space: turn head mouse control on or off
- Esc: quit the application
- Move your head to move the mouse cursor
- Blink to click

## Implementation
Libraries:
- OpenCV
- MediaPipe
- PyAutoGUI
- NumPy
