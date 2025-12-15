import speech_recognition as sr
import pyttsx3
from googletrans import Translator
import random

sr_r=sr.Recognizer()
translator=Translator()
engine=pyttsx3.init()
jokes=["Why did the translator go to school? To improve their sentence structure!","What do you call a translator who tells jokes? A pun-slator!","Why did the language learner break up with their dictionary? Too many misunderstandings!","What's a translator's favorite type of music? Heavy metal... languages!","Why don't linguists ever get lonely? They always have someone to talk to!"]
samples=["Hello, I am a translator!","Language is the key to communication!","Translation makes the world smaller!","Speaking multiple languages is awesome!","Let's translate and have fun!"]
langs={"1":"hi","2":"ta","3":"te","4":"bn","5":"mr","6":"gu","7":"ml","8":"pa"}

def speak(text, rate=150, volume=0.8):
  engine.setProperty("rate",rate)
  engine.setProperty("volume",min(volume,1.0))
  engine.say(text)
  engine.runAndWait()

def get_speech():
  try:
    with sr.Microphone() as src:
      print("Speak now...")
      audio=sr_r.listen(src)
      text=sr_r.recognize_google(audio, language="en-US")
      print(f"You: {text}")
      return text
  except (sr.UnknownValueError, sr.RequestError):
    print("Didn't catch that")
    return None

def trans(text, lang):
  try:
    result=translator.translate(text, dest=lang)
    return result.text if hasattr(result,'text') else text
  except:
    return text

def main():
  print("\nSpeech Translator\n1.Translate 2.Test 3.Joke 4.Exit\n")
  while True:
    c=input("Language(1-8): ").strip()
    lang=langs.get(c,"es")
    o=input("Option: ").strip()
    if o=="4":break
    elif o=="2":
      for s in samples:
        print(f"Test: {s}")
        print(f"Trans: {trans(s,lang)}\n")
        speak(trans(s,lang))
    elif o=="3":
      j=random.choice(jokes)
      print(f"Joke: {j}")
      speak(j)
    elif o=="1":
      txt=get_speech()
      if txt:
        t=trans(txt,lang)
        print(f"Trans: {t}")
        speak(t)
    else:print("Invalid")
  print("Done!")

if __name__=="__main__":main()