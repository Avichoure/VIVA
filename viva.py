# VIVA - Virtual Intelligent Voice Assistant
# Author: Avishkar Choure
# Python Based Voice Assistant

import pyttsx3
import speech_recognition as sr
import datetime
import webbrowser
import os

# -----------------------------
# Initialize Voice Engine
# -----------------------------
engine = pyttsx3.init()
engine.setProperty("rate", 170)

def speak(text):
    engine.say(text)
    engine.runAndWait()

# -----------------------------
# Take Voice Command
# -----------------------------
def take_command():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.pause_threshold = 1
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio)
        print("You said:", command)
        return command.lower()
    except:
        speak("Sorry, I did not understand.")
        return ""

# -----------------------------
# Wish User
# -----------------------------
def wish_user():
    hour = datetime.datetime.now().hour
    if hour < 12:
        speak("Good Morning Avishkar")
    elif hour < 18:
        speak("Good Afternoon Avishkar")
    else:
        speak("Good Evening Avishkar")

    speak("I am VIVA. How can I help you?")

# -----------------------------
# Main Logic
# -----------------------------
wish_user()

while True:
    command = take_command()

    if command == "":
        continue

    if "time" in command:
        time = datetime.datetime.now().strftime("%H:%M:%S")
        speak(f"The current time is {time}")

    elif "date" in command:
        date = datetime.datetime.now().strftime("%d %B %Y")
        speak(f"Today's date is {date}")

    elif "open google" in command:
        webbrowser.open("https://www.google.com")
        speak("Opening Google")

    elif "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube")

    elif "open github" in command:
        webbrowser.open("https://github.com")
        speak("Opening GitHub")

    elif "open notepad" in command:
        os.system("notepad")
        speak("Opening Notepad")

    elif "your name" in command:
        speak("My name is VIVA, your virtual assistant")

    elif "exit" in command or "stop" in command or "bye" in command:
        speak("Goodbye Avishkar. Have a great day!")
        break

    else:
        speak("Sorry, I cannot perform this task yet.")

