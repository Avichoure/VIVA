y th# VIVA - Virtual Intelligent Voice Assistant

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## Overview

VIVA (Virtual Intelligent Voice Assistant) is a Python-based voice assistant that can perform various tasks through voice commands. It uses speech recognition to understand user commands and text-to-speech to respond.

## Features

- **Voice Recognition**: Understands voice commands using Google Speech Recognition
- **Text-to-Speech**: Responds with natural voice using pyttsx3
- **Time & Date**: Tells current time and date
- **Web Browsing**: Opens Google, YouTube, GitHub, and Notepad
- **Personal Assistant**: Introduces itself and responds to basic queries

## Requirements

- Python 3.8+
- pyttsx3
- speech_recognition
- PyAudio (for microphone input)

## Installation

```bash
# Install dependencies
pip install pyttsx3 speechrecognition

# For microphone support (macOS)
pip install pyaudio

# For Windows
pip install pipwin
pipwin install pyaudio
```

## Usage

Run the voice assistant:

```bash
python viva.py
```

## Available Commands

| Command | Action |
|---------|--------|
| "time" | Tells current time |
| "date" | Tells today's date |
| "open google" | Opens Google in browser |
| "open youtube" | Opens YouTube in browser |
| "open github" | Opens GitHub in browser |
| "open notepad" | Opens Notepad application |
| "your name" | Introduces VIVA |
| "exit" / "stop" / "bye" | Exits the assistant |

## Author

**Avishkar Choure**

## License

MIT License

or