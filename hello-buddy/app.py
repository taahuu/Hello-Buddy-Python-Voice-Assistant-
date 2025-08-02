# from flask import Flask, render_template
# from flask_socketio import SocketIO
# import speech_recognition as sr
# import pyttsx3
# import webbrowser
# import requests
# import threading
# import time

# app = Flask(__name__)
# socketio = SocketIO(app)

# call_api = 'd89a9c23700e4af686fb89dbd75519d2'

# def speak(text):
#     engine = pyttsx3.init()
#     engine.say(text)
#     engine.runAndWait()
#     engine.stop()

# def update_frontend(text):
#     socketio.emit('update_text', {'text': text})

# def processCommand(c):
#     import musicLibrary
#     if "open google" in c.lower():
#         webbrowser.open("https://google.com")
#         update_frontend("Opening Google")

#     elif "open linkedin" in c.lower():
#         webbrowser.open("https://linkedin.com")
#         update_frontend("Opening LinkedIn")

#     elif "open youtube" in c.lower():
#         webbrowser.open("https://www.youtube.com/watch?v=UrsmFxEIp5k&t=27953s")
#         update_frontend("Opening YouTube")

#     elif "open facebook" in c.lower():
#         webbrowser.open("https://facebook.com")
#         update_frontend("Opening Facebook")

#     elif "open github" in c.lower():
#         webbrowser.open("https://github.com/taahuu")
#         update_frontend("Opening GitHub")

#     elif c.lower().startswith("play"):
#         song = c.lower().split(' ')[1]
#         link = musicLibrary.music.get(song, None)
#         if link:
#             webbrowser.open(link)
#             update_frontend(f"Playing {song}")
#         else:
#             update_frontend("Song not found.")

#     elif "samachar" in c.lower():
#         response = requests.get(f'https://newsapi.org/v2/everything?q=apple&from=2025-07-31&to=2025-07-31&sortBy=popularity&apiKey={call_api}')
#         data = response.json()
#         if "articles" in data:
#             for article in data["articles"]:
#                 update_frontend(article["title"])
#                 speak(article["title"])
#         else:
#             update_frontend("No articles found.")
#             speak("No articles found.")
#     else:
#         update_frontend("Command not recognized")

# def voice_assistant_loop():
#     update_frontend("Voice Assistant is now listening...")

#     while True:
#         try:
#             r = sr.Recognizer()
#             with sr.Microphone() as source:
#                 update_frontend("Listening...")
#                 audio = r.listen(source, timeout=2)
#             word = r.recognize_google(audio)
#             update_frontend(word)

#             if word.lower() in ['exit', 'stop']:
#                 update_frontend("Goodbye")
#                 speak("Goodbye")
#                 break

#             elif word.lower() == 'hello buddy':
#                 speak("Hey Taha, How are you...")
#                 update_frontend("Hey Taha, How are you...")

#                 with sr.Microphone() as source:
#                     update_frontend("Say something...")
#                     audio = r.listen(source)
#                     command = r.recognize_google(audio)
#                     update_frontend(command)
#                     processCommand(command)
#                     update_frontend("Processing...")

#         except Exception as e:
#             update_frontend(f"Error: {str(e)}")

# @app.route('/')
# def index():
#     return render_template('index.html')

# if __name__ == '__main__':
#     threading.Thread(target=voice_assistant_loop).start()
#     socketio.run(app, debug=True)



from flask import Flask, render_template
from flask_socketio import SocketIO
import speech_recognition as sr
import pyttsx3
import webbrowser
import requests
import threading
import os
import time
import sys

app = Flask(__name__)
socketio = SocketIO(app)
call_api = 'd89a9c23700e4af686fb89dbd75519d2'

# Global exit flag
should_exit = False

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
    engine.stop()

def update_frontend(text):
    socketio.emit('update_text', {'text': text})

def processCommand(c):
    import musicLibrary
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
        update_frontend("Opening Google")

    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
        update_frontend("Opening LinkedIn")

    elif "open youtube" in c.lower():
        webbrowser.open("https://www.youtube.com/watch?v=UrsmFxEIp5k&t=27953s")
        update_frontend("Opening YouTube")

    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
        update_frontend("Opening Facebook")

    elif "open github" in c.lower():
        webbrowser.open("https://github.com/taahuu")
        update_frontend("Opening GitHub")

    elif c.lower().startswith("play"):
        song = c.lower().split(' ')[1]
        link = musicLibrary.music.get(song, None)
        if link:
            webbrowser.open(link)
            update_frontend(f"Playing {song}")
        else:
            update_frontend("Song not found.")

    elif "samachar" in c.lower():
        response = requests.get(f'https://newsapi.org/v2/everything?q=apple&from=2025-07-31&to=2025-07-31&sortBy=popularity&apiKey={call_api}')
        data = response.json()
        if "articles" in data:
            for article in data["articles"]:
                update_frontend(article["title"])
                speak(article["title"])
        else:
            update_frontend("No articles found.")
            speak("No articles found.")
    else:
        update_frontend("Command not recognized")

def voice_assistant_loop():
    global should_exit

    update_frontend("Voice Assistant is now listening...")

    while not should_exit:
        try:
            r = sr.Recognizer()
            with sr.Microphone() as source:
                update_frontend("Listening...")
                audio = r.listen(source, timeout=2)
            word = r.recognize_google(audio)
            update_frontend(word.upper())

            if word.lower() in ['exit', 'stop']:
                update_frontend("Goodbye \n My Friend")
                speak("Goodbye \n My Friend")
                should_exit = True
                # Delay to let socket update the UI before shutting down
                time.sleep(2)
                os._exit(0)  # <-- force stop entire program immediately

            elif word.lower() == 'hello buddy':
                speak("Hey Taha, How are you...")
                update_frontend("Hey Taha, How are you...")

                with sr.Microphone() as source:
                    update_frontend("Say something...")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)
                    update_frontend(command)
                    processCommand(command)
                    update_frontend("Processing...")

        except Exception as e:
            update_frontend(f"Error: {str(e)}")

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    threading.Thread(target=voice_assistant_loop).start()
    socketio.run(app, debug=False)
