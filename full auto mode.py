import shutil as s
import os
import subprocess
import sys
from pynput import keyboard
from pynput.keyboard import Key
from natsort import os_sorted

#vars
UploadDir = "F:/MemedHams/Episodes/Upload/"
UpcomDir = "Y:/upcoming/"
MetaDir = "F:/MemedHams/Episodes/meta/"
RMetaDir = "Y:/meta/"
sfinDir = "F:/MemedHams/Scripts/Finished/"
scriptsDir = "Y:/scripts/"

RawDir = "F:/MemedHams/Scripts/Raw/"
AprDir = "F:/MemedHams/Scripts/Approved/"

moddir = 'Y:/Modifiers/'
Pmoddir = 'Y:/Priority_Mods/'
omoddir = 'Y:/oldmodifiers/'

CurEpi = ""
DirList = []

Audio1 = "F:/MemedHams/Audio/finished Audio/"
Audio2 = "F:/MemedHams/Audio/Archive/"
Audio3 = "F:/MemedHams/Audio/"

EpiDir = "F:/MemedHams/Episodes/"


#defs
def on_press(key):
    global stop_flag
    if key == Key.f6:
        stop_flag = True
        print("Stop button detected.  ")


listener = keyboard.Listener(on_press=on_press)
listener.start()

stop_flag = False

def getlist(dir): 
    global DirList
    DirList = []
    Paths = os.listdir(dir)
    for item in Paths:
        if os.path.isdir(dir + item):
            DirList.append(item)
        else:
            print('not this one mate: ' + item)
    return Paths
    

def processRaw(items):
    for item in items:
        s.move(RawDir + item, AprDir + item)
        s.move(RawDir + item + '.txt', AprDir + item + '.txt')
        s.copyfile(RawDir + 'META_' + item + '.txt', RMetaDir + 'META_' + item + '.txt')
        s.move(RawDir + 'META_' + item + '.txt', MetaDir + 'META_' + item + '.txt')

def voiceandrender(items):
    for item in items:
        sys.argv = ['F:/MemedHams/Scripts/Code/voiceapproved.py', item]
        exec(open('F:/MemedHams/Scripts/Code/voiceapproved.py').read())

        if len(os.listdir(Audio1 + item + '/')) <= 6:
            print("incomplete output, skipping")
            s.rmtree(Audio1 + item + '/')
        else:
            os.chdir('E:/Games/UE_5.1/Engine/Binaries/Win64/')
            os.system('UnrealEditor.exe -unattended "C:/Users/adorg/Documents/Unreal Projects/MemedHams/MemedHams.uproject" -ExecCmds="py G:/SR2.py ' + item + '"')

            os.system('C:/Users/adorg/Desktop/ffmpeg2.bat ' + item)

            s.copyfile(EpiDir + item + '.mp4', UpcomDir + item + '.mp4')
            s.move(EpiDir + item + '.mp4', UploadDir + item + '.mp4')

            s.copyfile(sfinDir + item + '.txt', scriptsDir + item + '.txt')

            with open("F:/MemedHams/Episodes/newepis.txt", "a") as myfile:
                myfile.write(f'{item} rendered and copied to both {UpcomDir} and to {UploadDir}. \n')

            s.move(Audio1 + item, Audio2 + item)
            s.rmtree(Audio3 + item)
            try:
                try:
                    if len(os.listdir(Pmoddir)) > 0:
                        flist = os.listdir(Pmoddir)
                        mdir = Pmoddir
                    else:
                        flist = os.listdir(moddir)
                        mdir = moddir

                except:
                    print('something went wrong with mod deletions.')
                
                oldest = os_sorted(flist)[0]
                s.move(mdir + oldest, omoddir + oldest)
            except:
                print('problem moving old mod file')

def bulkrender(items):
    for item in items:
        os.chdir('E:/Games/UE_5.1/Engine/Binaries/Win64/')
        os.system('UnrealEditor.exe -unattended "C:/Users/adorg/Documents/Unreal Projects/MemedHams/MemedHams.uproject" -ExecCmds="py G:/SR2.py ' + item + '"')

        os.system('C:/Users/adorg/Desktop/ffmpeg2.bat ' + item)

        s.copyfile(EpiDir + item + '.mp4', UpcomDir + item + '.mp4')
        s.move(EpiDir + item + '.mp4', UploadDir + item + '.mp4')

        s.copyfile(sfinDir + item + '.txt', scriptsDir + item + '.txt')

        with open("F:/MemedHams/Episodes/newepis.txt", "a") as myfile:
            myfile.write(f'{item} rendered and copied to both {UpcomDir} and to {UploadDir}. \n')

        s.move(Audio1 + item, Audio2 + item)

#render leftover audio before commencing loop
getlist(Audio1)
bulkrender(DirList)

while True:
    #commence
    # exec(open("F:/MemedHams/Scripts/Code/Llama/newAItest.py").read())
    
    try:
        getlist(RawDir)
        processRaw(DirList)
        if stop_flag:
            break
    except:
        print("nope lol")
    try:
        getlist(AprDir)
        voiceandrender(DirList)
        if stop_flag:
            break
    except:
        print("can't lol")

    file_path = "F:/MemedHams/Scripts/Code/Llama/newAItest2.py"
    os.system(f'python {file_path}')
    if stop_flag:
            break
    # exec(open("F:/MemedHams/Scripts/Code/Llama/newAItest.py").read())
    

    





