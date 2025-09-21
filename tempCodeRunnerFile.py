import speech_recognition as sr
import webbrowser
import pyttsx3

recognizer=sr.Recognizer()
engine=pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()


if __name__ =="__main__":
    speak("Initializing Jarvis....")
    while True:
        r=sr.Recognizer()
        with sr.Microphone() as source:
            print("Listening")
            audio=r.listen(source)

       

            try:
                command=r.recognize_sphinx(audio)
                print(command)
                speak(f"You said {command}")     
            except sr.UnknownValueError:
                print("Sphinx could not understand audio")
                speak("Sorry, I could not understand.")
            except sr.RequestError as e:
                print("Sphix error; {0}".format(e))

