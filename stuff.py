import time
from encodings import undefined
import sys


def slow_print(text):
    print(text)
    time.sleep(0.5)

def tutorial_watched(yt_watched):
    yt_watched = input("Did you watch the video?(yes/no)")
    if yt_watched.lower() == "yes":
        print("\nYAY LETS GOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOO")
        slow_print("\n.")
        slow_print(".")
        slow_print(".")
        print("\nMUAHAHAHAHAHAHA GET RICKROLLED")
        sys.exit()
    elif yt_watched.lower() == "no":
        print("Bro, watch it please I worked very hard on it.")
        return tutorial_watched(yt_watched=False)
    else:
        print("BRO RESPOND PROPERLY")
        tutorial_watched(yt_watched=False)
        return tutorial_watched(yt_watched=False)

def yt_stuff(yt_access): #this is the stuff that idk actually
    yt_access =  input("Well do you have access to youtube?(yes/no)")
    if yt_access.lower() == "yes":
        slow_print("\nWell I will give you a link")
        slow_print("\nhttps://www.youtube.com/watch?v=dQw4w9WgXcQ")
        slow_print("\nPlease click it its my own tutorial")
        tutorial_watched(yt_watched=False)
    elif yt_access.lower() == "no":
        print("BRO GET YOUTUBE")
        return yt_stuff(yt_access=False)
    else:
        print("BRO RESPOND PROPERLY")
        return yt_stuff(yt_access=yt_access)


def begin():
    slow_print("\nHello world")
    slow_print("\nOh-")
    slow_print("\nHello there user!")
    slow_print("\nI didn't notice you there!")
    slow_print("\nWelcome to my big chunk of slop that I made because I was bored. IDK BRO")
    slow_print("\nI heard you came here to learn python...")
    slow_print("\nRight?")
    slow_print("\nWell...")
    slow_print("\nWell... You probably came to the wrong place...")
    slow_print("\nThis, for your information...")
    slow_print("is a bunch of slop.")
    slow_print("\n.")
    slow_print(".")
    slow_print(".")
    slow_print("\n...")
    slow_print("\nWAIT OH...")
    slow_print("\nWait? You stayed?")
    slow_print("\nWell I guess I can teach you some python...")
    return yt_stuff(yt_access=False)

begin()






