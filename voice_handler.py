import speech_recognition as sr
from gtts import gTTS
import os
import pygame
import tempfile
import time

class VoiceHandler:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        pygame.mixer.init()

    def listen(self):
        with sr.Microphone() as source:
            print("Listening...")
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
            audio = self.recognizer.listen(source)
            
        try:
            print("Recognizing...")
            text = self.recognizer.recognize_google(audio)
            print(f"User said: {text}")
            return text
        except sr.UnknownValueError:
            print("Sorry, I didn't catch that.")
            return None
        except sr.RequestError as e:
            print(f"Could not request results; {e}")
            return None

    def speak(self, text):
        if not text:
            return
        
        print(f"Agent: {text}")
        try:
            tts = gTTS(text=text, lang='en')
            with tempfile.NamedTemporaryFile(delete=False, suffix='.mp3') as fp:
                temp_filename = fp.name
                tts.save(temp_filename)
            
            pygame.mixer.music.load(temp_filename)
            pygame.mixer.music.play()
            
            while pygame.mixer.music.get_busy():
                time.sleep(0.1)
                
            pygame.mixer.music.unload()
            os.remove(temp_filename)
        except Exception as e:
            print(f"Error in TTS: {e}")
            # Fallback to simple print if TTS fails
