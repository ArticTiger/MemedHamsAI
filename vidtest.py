import obspython as S
import json
import os
import shutil
import time
import random
from subprocess import  check_output, CalledProcessError, STDOUT 
from contextlib import redirect_stdout
import threading as T

reps = 200
startdir = "D:/"
sets = '{"playlist":[{"value":"'+startdir+'000001_green.mp4","selected":true,"hidden":false},{"value":"'+startdir+'000001.mp4","selected":false,"hidden":false}],"loop":true,"playback_behavior":"always_play"}'
intind = 1

oldDir = startdir + "old"
newDir = startdir + "new"
introDir = startdir + "intro"
metaDir = startdir + "meta"

eps = []
last = []


def vidlength(filename):
    command = 'ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1:nokey=1 ' + filename

    try:
        output = check_output( command, shell=True).decode()
    except CalledProcessError as e:
        output = e.output.decode()

    return output

def newplay(file): #sequence for new 

    #intro random
    inPaths = os.listdir(introDir)
    print(inPaths[0])
    inEpi = random.choice(inPaths)

    #intro duration
    print("'" + introDir + '/' + inEpi + "'")
    indur = float(vidlength(introDir + '/' + inEpi))
    print(inEpi + " duration is " + str(indur))
    
    #play intro before episode by setting it up as 02.mp4
    introFile = introDir + '/' + inEpi


    #duration
    print("'" + newDir + '/' + file + "'")
    dur = float(vidlength(newDir + '/' + file))
    print(file + " duration is " + str(dur))

    #copy to 03 and to oldfiles
    mainFile = oldDir + '/' + file
    shutil.copy(newDir + '/' + file, mainFile)
    
    #intro length plus all other durations
    dur2 = float(vidlength(startdir+'000001_green.mp4'))
    bothdur = dur + indur + dur2
    print(bothdur)
    
    os.remove(newDir + '/' + file)
    
    #create playlist and play
    eps = [str(introFile), str(mainFile)]
    print(eps)
    pl = createjson(eps)
    print(pl)
    update_media_source(pl, bothdur)

def play(file): #Normal sequence to play files
    #get length of episode
    print("'" + oldDir + '/' + file + "'")
    print(vidlength(oldDir + '/' + file))
    dur = float(vidlength(oldDir + '/' + file))

    #get length of intro
    print(file + " duration is " + str(dur))
    dur2 = float(vidlength(startdir + '000001_green.mp4'))

    #combine lengths
    bothdur = dur + dur2 + 2
    print(bothdur)
    
    #set mainFile
    mainFile = oldDir + '/' + file

    eps = [mainFile]
    pl = createjson(eps)
    update_media_source(pl, bothdur)

def createjson(eps):
    json = '{"playlist":[{"value":"'+startdir+'000001_green.mp4","selected":true,"hidden":false}'
    for ep in eps:
        print(f'adding {ep} now!')
        json = json + ',{"value":"'+ep+'","selected":false,"hidden":false}'
    json = json + '],"loop":true,"playback_behavior":"always_play"}'
    
    print(json)

    return json



def update_media_source(pl,dur):
    current_scene = S.obs_frontend_get_current_scene()
    scene = S.obs_scene_from_source(current_scene)
    settings = S.obs_data_create_from_json(pl)

    #get the source to change
    source = S.obs_get_source_by_name("VLC Video Source")
    S.obs_source_update(source, settings)

    S.obs_scene_release(scene)
    S.obs_data_release(settings)
    S.obs_source_release(source)

    w = T.Timer(dur, mainloop)
    w.start()
    # await asyncio.sleep(dur)


# eg = Example()  # class created ,obs part starts

def script_defaults(settings):
  S.obs_data_set_default_string(settings, "start", "D:/")
  S.obs_data_set_default_int(settings, "reps", 200)

def setnum(props, prop, settings):
    global reps
    n = S.obs_data_get_int(settings, "reps")
    reps = n

def setdir(props, prop, settings):
    global startdir
    t = S.obs_data_get_string(settings, "start")
    startdir = t

def add_pressed(props,prop):
    # global startdir
    # t = S.obs_data_get_string(settings, "start")
    # startdir = t

    # global reps
    # n = S.obs_data_get_int(settings, "reps")
    # reps = n
    global last
    with open(startdir + "last.txt", 'r') as lastfile:
        last = lastfile.readlines()
    last = list(map(str.strip,last))

    print(str(startdir) + " and reps " + str(reps))
    mainloop()


def script_description():
    return "The loop for MemedHamsAI"


def script_properties():  # ui
    global reps, startdir
    props = S.obs_properties_create()

    n = S.obs_properties_add_int(props,"reps","repeat prevention:",200,3000,1)
    S.obs_property_set_modified_callback(n, setnum)
    
    t = S.obs_properties_add_text(props, "start", "Starting Directory:", S.OBS_TEXT_DEFAULT)
    S.obs_property_set_modified_callback(t, setdir)
    
    S.obs_properties_add_button(props, "button", "Add vid source", add_pressed)

    return props

def mainloop():
    global reps, startdir, sets, intind, oldDir, newDir, introDir, metaDir, eps, last
    Paths = os.listdir(newDir)
    print(Paths)
    #new file check
    if len(Paths) > 0:
        
        print(Paths[0])
        episode = Paths[0]
        last.insert(0, episode)
        epcount = len(os.listdir(oldDir)) + 1

        try:
            #remove the last item from the last played list
            lastlen = len(last)
            if lastlen > reps:
                leftover = lastlen - reps
                last = last[:len(last)-leftover]
            else:
                del last[reps]
        except:
            print("Not "+ str(reps) +" items in list!")

        #in here put the stuff to play a random intro and then the new episode, followed by moving that file into the old folder

        cleanepi = episode.replace(".mp4","")

        #meta file handling for new episodes
        with open(metaDir + '/META_' + cleanepi + '.txt') as file:
            Metafile = [line.rstrip() for line in file]
            Metafile[0] = str(epcount)

        epfile = open(startdir + 'epi.txt', "w")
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

        with open(startdir + "current.txt", 'w') as f:
            f.write(cleanepi)

        newplay(episode)

    else:
        #the old episode stuff goes here

        Paths = os.listdir(oldDir)
        episode = random.choice(Paths)
        
        while episode in last:
            episode = random.choice(Paths)
        else: 
            #Add episode to last 10 list
            last.insert(0, episode)
            try:
                #remove the last item from the last played list
                lastlen = len(last)
                if lastlen > reps:
                    leftover = lastlen - reps
                    last = last[:len(last)-leftover]
                else:
                    del last[reps]
            except:
                print("Not "+ str(reps) +" items in list!")
            
            cleanepi = episode.replace(".mp4","")

            with open(metaDir + '/META_' + cleanepi + '.txt') as file:
                Metafile = [line.rstrip() for line in file]

            cleanepi = episode.replace(".mp4","")
            epfile = open(startdir + 'epi.txt', "w")
            epfile.write("Episode: " + Metafile[0] + "   Script number: " + cleanepi)
            epfile.write("\nCurrent episode count: " + str(len(Paths)))
            epfile.close()

            with open(startdir + "last.txt", 'w') as f:
                for line in last:
                    f.write(f"{line}\n")
            
            with open(startdir + "current.txt", 'w') as f:
                f.write(cleanepi)
        play(episode)