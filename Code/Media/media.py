import subprocess, json
#import vlc
import time
import os
import random
from subprocess import  check_output, CalledProcessError, STDOUT 

oldDir = "/home/at/Documents/Episodes/old"
newDir = "/home/at/Documents/Episodes/new"

Paths = os.listdir(oldDir)

last10 = []

try:
    Paths.remove("desktop.ini")
except:
    print("whoops?")
print(Paths)

def play(dir, file):
    command = [
        'cvlc ',
        dir + '/' + file,
         '-vvv --sout "#http{mux=ffmpeg{mux=flv},dst=:8080/}" vlc://quit'
    ]
    try:
        output = check_output( command, shell=True).decode()
    except CalledProcessError as e:
        output = e.output.decode()

    return output

def vidlength(filename):
    command = [
        'ffprobe', 
        '-v', 
        'error', 
        '-show_entries', 
        'format=duration', 
        '-of', 
        'default=noprint_wrappers=1:nokey=1', 
        filename
      ]

    try:
        output = check_output( command, shell=True).decode()
    except CalledProcessError as e:
        output = e.output.decode()

    return output



while(True):
    
    #Check for new files in new videos folder
    
    try:
        Paths = os.listdir(newDir)
        print(Paths[0])
        episode = random.choice(Paths)
        #in here put the stuff to play a random intro and then the new episode, followed by moving that file into the old folder

        print("'" + newDir + '/' + episode + "'")
        dur = vidlength(newDir + '/' + episode)
        print(episode + " duration is " + dur)

        play(newDir, episode)

    except:
        #the old episode stuff goes here
        Paths = os.listdir(oldDir)
        episode = random.choice(Paths)
        
        while episode in last10:
            episode = random.choice(Paths)
        else: 
            #Add episode to last 10 list
            last10.insert(0, episode)
            try:
                #remove the 11th item
                del last10[10]
            except:
                print("Not 10 items in list!")
            #detect the episode's length and then play it
            print("'" + oldDir + '/' + episode + "'")
            dur = vidlength(oldDir + '/' + episode)
            print(episode + " duration is " + dur)

            play(oldDir, episode)
