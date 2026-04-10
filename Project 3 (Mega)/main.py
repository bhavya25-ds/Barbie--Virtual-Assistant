import speech_recognition as sr
import webbrowser
import pyttsx3
# import MusicLibrary as ml
import requests
from groq import Groq
from gtts import gTTS
import os
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = "hide"
import pygame
import pywhatkit



recognizer= sr.Recognizer()
engine= pyttsx3.init()
newsapi= "News_Api_Key"


def speak_old(text):    #text to speech
    engine.say(text)
    engine.runAndWait() #iske bina program upar wali statement ke baad exit kar raha hai


def speak(text):
    tts = gTTS(text)
    tts.save('text.mp3')

    pygame.mixer.init()
    pygame.mixer.music.load("text.mp3")  
    pygame.mixer.music.play()

    # Keep program running until song finishes
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
    
    pygame.mixer.music.unload()
    os.remove("text.mp3")


def aiProcess(command):

    client = Groq(api_key="Grok_Api_Key") #enter your api key in the brackets

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": "You are Barbie, a smart, helpful, sweet and witty AI assistant skilled in everyday tasks and general knowledge like Alexa and Google Gemini, with the persoanlity of barbie. You address the user as 'Ma'am'. You are helpful, confident, and slightly sarcastic. Keep responses short and sharp, while providing all necessary information."
            },
            {
                "role": "user",
                "content": command
            }
        ]
    )
    return (response.choices[0].message.content)


def processCommand(c):
    if "open google" in c.lower(): #if ... in ... is better so that we get all the input adn consider it for the command
        webbrowser.open("https://google.com")
    elif "open youtube" in c.lower(): #if ... in ... is better so that we get all the input adn consider it for the command
        webbrowser.open("https://youtube.com")
    elif "open facebook" in c.lower(): #if ... in ... is better so that we get all the input adn consider it for the command
        webbrowser.open("https://facebook.com")
    elif "open instagram" in c.lower(): #if ... in ... is better so that we get all the input adn consider it for the command
        webbrowser.open("https://instagram.com")
    elif "open linkedin" in c.lower(): #if ... in ... is better so that we get all the input adn consider it for the command
        webbrowser.open("https://linkedin.com")
    elif "open gmail" in c.lower(): #if ... in ... is better so that we get all the input adn consider it for the command
        webbrowser.open("https://mail.google.com")
    elif c.lower().startswith("play"):
        song= c.lower().replace("play", "").strip() #splits the command into a list wherever " " is present. and then we take the word after "play", i.e. [1]
        speak(f"Playing {song}")
        pywhatkit.playonyt(song)
        # link= ml.music[song]
        # webbrowser.open(link)
    elif "news" in c.lower():
        # 1. Get the data
        r = requests.get(f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newsapi}")

        # 2.(Turn it into a Python Dictionary)
        data = r.json()

        # 3. Check if there is actually news or an error
        if data.get("status") == "ok":
            # 4. Grab the list of articles
            articles = data.get("articles", [])
            
            # 5. Loop through and print the headlines
            for index, article in enumerate(articles, 1):
                speak(f"{index}. {article['title']}")
        else:
            print("Error fetching news:", data.get("message", "Unknown error"))
    
    else:
        # let Groq handle the requests
        output= aiProcess(c)
        speak(output)
        

if __name__ == "__main__":
    speak("Initializing Barbie....")
    
    while True:
        # listen for the wake word- "barbie"
        # obtain audio from the microphone
        
        r= sr.Recognizer()
        

        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio= r.listen(source, timeout= 2, phrase_time_limit= 3)

            print("Recognizing...")
            word= r.recognize_google(audio)
            print(word)
            if "barbie" in word.lower():
                speak("Hi Bhavya. How may I help you?")
                # Listen for command
                with sr.Microphone() as source:
                    print("Barbie is listening...")
                    audio= r.listen(source)
                    command= r.recognize_google(audio)
                    processCommand(command)

        except Exception as e:
            print(f"Error; {e}")













