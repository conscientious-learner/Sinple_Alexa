# We must import libraries to access more functions.
from wikipedia import summary
from time import sleep
from pywhatkit import playonyt
import speech_recognition as sr
import pyttsx3 as pt
import pyautogui as pygui
import sys

# These are the initiation processes we must go through
recogniser = sr.Recognizer()
speaker = pt.init()
v = speaker.getProperty('voices')
speaker.setProperty('voice',v[2].id)

# Opens whatsapp  using pyautogui.
def openwp(name):
    pygui.hotkey('win')
    sleep(1)
    pygui.typewrite('whatsapp')
    pygui.press('enter')
    sleep(2)
    pygui.typewrite(name)
    sleep(1)
    pygui.press('down')
    pygui.press('enter')


# when you command for <send a message to [name of your friend]> the friend's name would be stored here.
def nameSelector(sent:str):
    lst = sent.split()
    ind = lst.index('to')
    del lst[:ind+1]
    lst = ' '.join(lst)
    return (lst)


# using pyttsx3, we make the device speak the given sentence.
def speaker_say(res:str):
    print(res)
    speaker.say(res)
    speaker.runAndWait()
    

# This basically just listens to whatever u say.
def listener():
    global readable_voice
    with sr.Microphone() as source:
        print('\nlistening...',end='\n\n')
        voice = recogniser.listen(source)
        readable_voice = recogniser.recognize_google(voice)
        

#  it helps you write a sentence slowly
def slow_write(res:str):
    for i in res:
        print(i,end='')
        sys.stdout.flush()
        sleep(0.03)
    print(end='\n\n')


class command:
    def __init__(self,task):
        self.name = task
        

    def playSong(self): #it listens to your command nd plays the song on youtube
        speaker_say('please wait a moment.')
        speaker_say(f'playing: {self.name}')
        playonyt(self.name)


    def openApp(self): # used for opening any app
        speaker_say(f'opening {self.name}')
        pygui.hotkey('win')
        sleep(2)
        pygui.typewrite(self.name, interval=0.05)
        sleep(1)
        pygui.press('enter')
        sleep(2)
        speaker_say('To close the App: Comman exit')



    def Search(self): # search anything/anyone in wikipeia.
        speaker_say('please wait a moment.')
        speaker_say(f'searching {self.name}')
        res = summary(self.name,sentences = 3)
        print(res)
        speaker_say(res)

        
    def Exit(self): # by commanding this you can leave any app you may have open

        speaker_say('please wait a moment.')
        speaker_say('Exiting...')
        pygui.hotkey('alt','f4')


    def SendMessage(self): # wanna send message to your friends in whatsapp? use this function.

        speaker_say('please wait a moment.')
        speaker_say(f'Sending {self.name}')
        print(self.name)
        name = nameSelector(self.name)

        print(name)
        openwp(name)

        while True: # say any message to your friend, message will be sent automatically.
            slow_write('To quit messaging, say: Command quit')
            speaker_say('listening to your message...')
            listener()

            if readable_voice == 'command quit':
                speaker_say('As your wish, Master')
                speaker_say('To exit whatsapp: Command quit')
                break
            
            pygui.typewrite(readable_voice,interval=0.05)
            pygui.press('enter')

# Why to use this Assistant
speaker_say('USE THIS ASSISTANT: \n\
      To search about something from wikipedia and to have a short and brief summary on it\n\
      To play a song on YouTube or To open any app in your desktop\n\
      or maybe you can use to Send messages to your friends/family on WhatsApp. ')

# Instructions
slow_write('"Instruction Manual"\n\
    For searching something: Command Search <Topic_Name>\n\
    For playing music/video: Command Play <song_name>\n\
    For Opening An Application: Command Open <App_Name>\n\
    For sending a message : Command send a message to <name>\n\n')
speaker_say('hello Sai, Good Morning, I am your assistant Roxy. How may I help you?')


while True: # this makes sure your voice/command is heard for as many times.
    sleep(1)
    try:
        
        listener()
        print(readable_voice)

        if 'assistant' in readable_voice:
            speaker_say('Yes master, did you call for me?')
            continue
            
        readable_voice = readable_voice.lstrip('command').split()
        curr_com = readable_voice.pop(0)
        command1 = command(' '.join(readable_voice))
        
        match curr_com:
            case 'play':
                command1.playSong()
            case 'open':
                speaker_say('please wait a moment.')
                command1.openApp()
            case 'search':
                command1.Search()
            case 'send':
                command1.SendMessage()
            case 'exit':
                command1.Exit()
            
            
    except Exception as e:
        print(f'An error occured: {e}')
        speaker_say(f'An error occured: {e}')
        speaker_say('i am listening to you, Master!')

