import subprocess, json
import shutil
import time
import os
import random
from subprocess import  check_output, CalledProcessError, STDOUT 
from pynput.keyboard import Key, Controller
from contextlib import redirect_stdout

import hk

start = "D:/"

# keyboard.press_and_release('5')

oldDir = start + "old"
newDir = start + "new"
introDir = start + "intro"
curDir = start + "current"
metaDir = start + "meta"


intind = 1

# try:
#     os.rename(start + 'current/000002.mp4',start + 'current/000001.mp4')
# except:
#     print('no 2.mp4 found, rejoice.')

Paths = os.listdir(oldDir)

mainFile, introFile = '', ''

# time.sleep(5)

with open(start + "settings.txt", 'r') as settingsfile:
    settings = settingsfile.readlines()
    #no repeat count
    try:
        t1 = settings.strip()
        lastcount = int(t1)
    except:
        print('Cannot read settings file, reverting to standard count. ') 
        lastcount = 200

with open(start + "last.txt", 'r') as lastfile:
    last = lastfile.readlines()

last = list(map(str.strip,last))

print("previous episodes:")
print(last)

try:
    Paths.remove("desktop.ini")
except:
    print("whoops?")
print(Paths)


def vidlength(filename):
    command = 'ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1:nokey=1 ' + filename

    try:
        output = check_output( command, shell=True).decode()
    except CalledProcessError as e:
        output = e.output.decode()

    return output

def updatesettings():
    with open(start + "settings.txt", 'r') as settingsfile:
        settings = settingsfile.readlines()
        #no repeat count
        try:
            lastcount = int(settings)[1]
        except:
            print('Cannot read settings file, reverting to standard count. ') 
            lastcount = 100


def play(dir, file):
    #get length of episode
    print("'" + oldDir + '/' + episode + "'")
    print(vidlength(oldDir + '/' + episode))
    dur = float(vidlength(oldDir + '/' + episode))

    #get length of intro
    print(episode + " duration is " + str(dur))
    dur2 = float(vidlength(start + 'current/00000'+str(intind)+'.mp4'))

    #combine lengths
    bothdur = dur + dur2 + 2
    print(bothdur)
    
    #set mainFile
    mainFile = curDir + '/' + file
    shutil.copy(dir + '/' + file, mainFile)

    time.sleep(bothdur)

    return mainFile

def newplay(dir, file):

    #intro random
    inPaths = os.listdir(introDir)
    print(inPaths[0])
    inEpi = random.choice(inPaths)

    #intro duration
    print("'" + introDir + '/' + inEpi + "'")
    indur = float(vidlength(introDir + '/' + inEpi))
    print(inEpi + " duration is " + str(indur))
    
    #play intro before episode by setting it up as 02.mp4
    introFile = curDir + '/' + inEpi
    shutil.copy(introDir + '/' + inEpi, introFile)

    time.sleep(1)

    #duration
    print("'" + newDir + '/' + episode + "'")
    dur = float(vidlength(newDir + '/' + episode))
    print(episode + " duration is " + str(dur))

    #copy to 03 and to oldfiles
    mainFile = curDir + '/' + file
    shutil.copy(dir + '/' + file, mainFile)
    shutil.copy(dir + '/' + file,  oldDir + '/' + file)

    #intro length plus all other durations
    dur2 = float(vidlength(start + 'current/00000'+str(intind)+'.mp4'))
    bothdur = dur + indur + dur2 + 2
    print(bothdur)
    
    #sleep
    time.sleep(bothdur)
    
    os.remove(dir + '/' + file)

    return mainFile, introFile




while(True):
    
    #Check for new files in new videos folder
    
    try:
        updatesettings()
        Paths = os.listdir(newDir)
        print(Paths[0])
        episode = Paths[0]
        last.insert(0, episode)
        epcount = len(os.listdir(oldDir)) + 1

        try:
            #remove the last item
            del last[lastcount]
        except:
            print("Not "+ str(lastcount) +" items in list!")
        #in here put the stuff to play a random intro and then the new episode, followed by moving that file into the old folder

        cleanepi = episode.replace(".mp4","")

        with open(metaDir + '/META_' + cleanepi + '.txt') as file:
            Metafile = [line.rstrip() for line in file]
            Metafile[0] = str(epcount)

        epfile = open(start + 'epi.txt', "w")
        epfile.write("New Episode! Number: " + str(epcount))
        epfile.write("\nScript Number: " + cleanepi)
        epfile.close()

        try:
            os.stat(metaDir + '/META_' + cleanepi + '.txt')
            with open(metaDir + '/META_' + cleanepi + '.txt', 'w') as f:
                    for line in Metafile:
                        f.write(f"{line}\n")
        except:
            print('No meta file found. generating blank one')
            with open(metaDir + '/META_' + cleanepi + '.txt', "w") as f:
                with redirect_stdout(f):
                    print('')
                    print('Skinner')
                    print('Chalmers')
                    print('food1')
                    print('food2')
                    print('god')
                    print('phenomena')

        with open(start + "current.txt", 'w') as f:
            f.write(cleanepi)

        try:
            os.remove(introFile)
            hk.KeyPress(0x07)
            
            time.sleep(1)
        except:
            print('No intro file found')


        try:
            os.remove(mainFile)
            hk.KeyPress(0x07)
            
        except:
            print('No main file found, just starting?')

        mainFile, introFile = newplay(newDir, episode)
        # hk.KeyPress(0x07)
        # 
        

    except:
        #the old episode stuff goes here
        updatesettings()
        Paths = os.listdir(oldDir)
        episode = random.choice(Paths)
        
        while episode in last:
            episode = random.choice(Paths)
        else: 
            #Add episode to last 10 list
            last.insert(0, episode)
            try:
                #remove the 11th item
                del last[lastcount]
            except:
                print("Not "+str(lastcount)+" items in list!")
            
            cleanepi = episode.replace(".mp4","")

            with open(metaDir + '/META_' + cleanepi + '.txt') as file:
                Metafile = [line.rstrip() for line in file]

            cleanepi = episode.replace(".mp4","")
            epfile = open(start + 'epi.txt', "w")
            epfile.write("Episode: " + Metafile[0] + "   Script number: " + cleanepi)
            epfile.write("\nCurrent episode count: " + str(len(Paths)))
            epfile.close()

            with open(start + "last.txt", 'w') as f:
                for line in last:
                    f.write(f"{line}\n")
            
            with open(start + "current.txt", 'w') as f:
                f.write(cleanepi)

        try:
            os.remove(introFile)
            hk.KeyPress(0x07)
            
            time.sleep(1)
        except:
            print('No intro file found')

    

        try:
            os.remove(mainFile)
            hk.KeyPress(0x07)
            
        except:
            print('No main file found, just starting?')

        # os.rename(start + 'current/00000'+str(intind)+'.mp4',start + 'temp/00000'+str(intind)+'.mp4')

        # keyboard.press_and_release('5')

        # previntind = intind

        # if intind == 1:
        #     intind = 2
        # else:
        #     intind = 1

        # os.rename(start + 'temp/00000'+str(previntind)+'.mp4',start + 'current/00000'+str(intind)+'.mp4')

        mainFile = play(oldDir, episode)
        # hk.KeyPress(0x07)
        # 
            

