import speech_recognition as sr
import pyttsx3
import webbrowser
import pocketsphinx
import time
import musicLibrary
import requests

print("PocketSphinx installed successfully!")

recognizer = sr.Recognizer()
engine = pyttsx3.init()
newsapi="c51b5de5d6ef4cbe83661a4031230ce5"



def speak(text):
    import pyttsx3
    engine=pyttsx3.init('sapi5')
    voices=engine.getProperty('voices')
    engine.setProperty('voice', voices[0].id)  # male voice
    engine.setProperty('rate', 150)
    engine.setProperty('volume', 1.0)
    print("Jarvis speaking:", text)
    engine.say(text)
    engine.runAndWait()

def processCommand(c):
    print("Processing command:", c)
    speak(f"Okay, you said {c}")
    if "open google" in c.lower():
        webbrowser.open("https://www.google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://www.facebook.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://www.linkedin.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://www.youtube.com")
    elif "open whatsapp" in c.lower():
        webbrowser.open("https://www.whatsapp.com")
    elif c.lower().startswith("play"):
        song=c.lower().split(" ")[1]
        link=musicLibrary.music[song]
        webbrowser.open(link)

    elif "news" in c.lower():
        url=f"https://newsapi.org/v2/top-headlines?country=us&apiKey={newsapi}"
        try:
            r=requests.get(url)
            if r.status_code !=200:
                  speak("Sorry, I could not fetch news right now.")
                  print("News API error:", r.status_code, r.text)
                  return

            data=r.json()

  
            articles=data.get('articles',[])
            if not articles:
                 speak("No news found at the moment.")
                 return


            for article in articles[:5]:
              speak(article['title'])

        except Exception as e:
         speak("Sorry, something went wrong while fetching news.")
         print("Exception:", e)      

      

if __name__ == "__main__":
    speak("Initializing Jarvis....")
    while True:
        r = sr.Recognizer()
        print("recognizing")

        try:
            with sr.Microphone() as source:
                r.adjust_for_ambient_noise(source, duration=2)  # reduce noise
                print("Listening...")
                audio = r.listen(source, timeout=7, phrase_time_limit=7)

            try:
                word = r.recognize_google(audio)
                print("Heard:", word)
            except sr.UnknownValueError:
                print("Google could not understand audio")
                continue
            except sr.RequestError as e:
                print("Google request error:", e)
                continue

            if "jarvis" in word.lower():
                time.sleep(0.1)
                speak("Yaa?")
                with sr.Microphone() as source:
                    r.adjust_for_ambient_noise(source, duration=1)
                    print("Jarvis Active, listening for command...")
                    audio = r.listen(source, timeout=3, phrase_time_limit=3)

                try:
                    command = r.recognize_google(audio)
                    print("Command:", command)
                    processCommand(command)
                except sr.UnknownValueError:
                    print("Could not understand the command")
                except sr.RequestError as e:
                    print("Request error:", e)

        except Exception as e:
            print("Error occurred:", e)

