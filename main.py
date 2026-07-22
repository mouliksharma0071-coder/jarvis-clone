import speech_recognition as sr
import pyaudio
import pyttsx3
import webbrowser
import requests
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

r = sr.Recognizer()
path = "C:/Program Files/Google/Chrome/Application/chrome.exe %s"
api_key = os.getenv("API_KEY")
gemini_api_key = os.getenv("GEMINI_API_KEY")

print(api_key)
print(gemini_api_key)

def say(text):
    engine = pyttsx3.init()
    print(text)
    engine.say(text)
    engine.runAndWait()

def openWebsite(url):
    webbrowser.get(path).open(url)

genai.configure(api_key=gemini_api_key)
model = genai.GenerativeModel('gemini-2.5-flash')

say("Initializing Jarvis")

if __name__ == "__main__":
    with sr.Microphone() as speech_source:
        speech = r.listen(speech_source)
        try:
            text: str = r.recognize_google(speech)
            if text.lower() == "jarvis open google":
                say("Opening Google...")
                openWebsite("https://www.google.com")
            elif text.lower() == "jarvis open youtube":
                say("Opening Youtube...")
                openWebsite("https://www.youtube.com")
            elif text.lower() == "jarvis open chat gpt":
                say("Opening ChatGPT...")
                openWebsite("https://www.chatgpt.com")
            elif text.lower() == "jarvis open reddit":
                say("Opening Reddit...")
                openWebsite("https://www.reddit.com")
            elif text.lower() == "jarvis open skyfall":
                say("Opening Skyfall...")
                openWebsite("https://www.youtube.com/watch?v=jbtSSo-mrOQ&list=RDjbtSSo-mrOQ&start_radio=1")
            elif text.lower() == "jarvis open linkedin":
                say("Opening Linkedin...")
                openWebsite("https://www.linkedin.com")
            elif text.lower() == "jarvis get the news of today":
                say("Getting News...")
                r = requests.get(f"https://newsapi.org/v2/top-headlines?country=us&apiKey={api_key}")
                data = r.json()
                messages = data["articles"]
                n1 = messages[0]
                n2 = messages[1]
                n3 = messages[2]
                print(f"\n1ST NEWS:\nAuthor: {n1['author']}\nTitle: {n1['title']}\nContent: {n1['content']}\nUrl: {n1['url']}\n")
                print(f"2ND NEWS:\nAuthor: {n2['author']}\nTitle: {n2['title']}\nContent: {n2['content']}\nUrl: {n2['url']}\n")
                print(f"3RD NEWS:\nAuthor: {n3['author']}\nTitle: {n3['title']}\nContent: {n3['content']}\nUrl: {n3['url']}\n")
            elif not "open" in text.lower() and not "get the news" in text.lower():
                new_text = text.replace("jarvis ", "")
                response = model.generate_content(f"{new_text} . Tell briefly in a paragraph")
                say(f"\n{response.text}")

        except Exception as e:
            print(e)