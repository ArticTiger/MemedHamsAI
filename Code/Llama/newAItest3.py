import os
import random
import re
import pandas as pd
import sys
import torch
import csv
from transformers import AutoModelForCausalLM, AutoTokenizer
from contextlib import redirect_stdout
from natsort import os_sorted

torch.cuda.empty_cache()

device = "cuda" # the device to load the model onto

# model = AutoModelForCausalLM.from_pretrained("meta-llama/Meta-Llama-3-8B-Instruct", torch_dtype=torch.bfloat16)
# tokenizer = AutoTokenizer.from_pretrained("meta-llama/Meta-Llama-3-8B-Instruct")
# model = AutoModelForCausalLM.from_pretrained("meta-llama/Llama-3.2-1B-Instruct", dtype=torch.bfloat16, token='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')
# tokenizer = AutoTokenizer.from_pretrained("meta-llama/Llama-3.2-1B-Instruct")

model = AutoModelForCausalLM.from_pretrained("meta-llama/Llama-3.2-3B-Instruct", dtype=torch.bfloat16)
tokenizer = AutoTokenizer.from_pretrained("meta-llama/Llama-3.2-3B-Instruct")

# model = AutoModelForCausalLM.from_pretrained("HuggingFaceTB/SmolLM2-135M-Instruct", dtype=torch.bfloat16, token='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')
# tokenizer = AutoTokenizer.from_pretrained("HuggingFaceTB/SmolLM2-135M-Instruct")

# model = AutoModelForCausalLM.from_pretrained("AliCat2/Picaro-24b-2506-424", dtype=torch.bfloat16)
# tokenizer = AutoTokenizer.from_pretrained("AliCat2/Picaro-24b-2506-424")

startdir = 'F:/MemedHams/Scripts/Code/Llama'
moddir = 'Y:/Modifiers/'
Pmoddir = 'Y:/Priority_Mods/'
omoddir = 'Y:/oldmodifiers/'

guestFile = "Y:/guests.txt"

char1 = 'Skinner'
char2 = 'chalmers'
scenevars = []

GimmickPercent = 20
last = []
lastcount = 5
tokennum = 85000
temperature = 0.6

#modless chance!
if random.randint(0,20) == 0:
    ModsEnabled = False
    print("No mods on this one!")
else:
    ModsEnabled = True
#Mod Override!
#ModsEnabled = True

#Make it gay
if random.randint(0,20) == 0:
    Gay = 1
    print("ITS GAY TIME!")
else:
    Gay = 0
#Gay Override!
# Gay = 0

#Make it Furry!
if random.randint(0,20) == 0:
    furry = 1
    print("ITS FURRY TIME!")
else:
    furry = 0
#Furry Override
#furry = 0


# try:
#     char2 = sys.argv[2]
# except:
#     print('Standard script time')

#set the right folder depending on version of the script and change working directory
try:
    version = sys.argv[1]
except:
    # version = 'S_Happy2025'
    version = "NewMemedHamsU"
    # version = "MemedHams2025"

actDir = startdir + '/' + version
versionFiles = os.listdir(actDir)

os.chdir(startdir + '/' + version)

print(os.getcwd())

drive = 'F'
filterdir = drive + ':/MemedHams/Scripts/Code/Llama/Filters/'
filterfile = ''

def wordfilter(scene):
    for file in os.listdir(filterdir):
        if file.endswith('.csv'):
            altfile = pd.read_csv(filterdir+file, header=None)
            # print(altfile)

            for index, row in altfile.iterrows():
                    # print(fr'{row[0]} will be replaced with {row[1]}')
                    try:
                        scene = re.sub(fr'{row[0]}', fr'{row[1]}', scene, flags=re.IGNORECASE)

                    except:
                         print('moving on...')
    return(scene)


def repeatlist(last, type):
    try:
        if type == 'god':
            curcount = 5
        else:
            curcount = lastcount
        #remove the last item
        del last[curcount]
    except:
        print("Not "+ str(curcount) +" items in list!")
        #in here put the stuff to play a random intro and then the new episode, followed by moving that file into the old folder
    
    with open(startdir + "/Last/" + type + ".txt", 'w') as lastfile:
        
        for entries in last:
            lastfile.write(entries.lower()+"\n")
        lastfile.close()
    
def repeatprevention(item, type, List):
    

    with open(startdir + "/Last/" + type + ".txt", 'r') as lastfile:
        last = lastfile.read().splitlines()
        lastfile.close()

    last = list(map(str.strip,last))
    if item.lower() in last:
        item = random.choice(List)
        # print('item in list: ' + item)
        repeatprevention(item, type, List)
    else:
        last.insert(0, item)
        repeatlist(last, type)
    return item

#Generate Fursona
def makeFurry():
    """Generates a random furry."""
    adjective = randitem('adjectives')
    colour = randitem('colours')
    animal = randitem('animals')
    furry = f"{adjective} {colour} coloured {animal}"
    return furry

#adjust characters
if version != 'MemedHams':
    with open('characters.txt', 'r') as file:
        # Read all the lines of the file into a list
        cline = file.readlines()
        char1 = cline[0].strip()
        char2 = cline[1].strip()

        print (char1 + " and " + char2)
else:
    print('Chommers and Skinman')

#filter emoji out
emoji_pattern = re.compile("["
        u"\U0001F600-\U0001F64F"  # emoticons
        u"\U0001F300-\U0001F5FF"  # symbols & pictographs
        u"\U0001F680-\U0001F6FF"  # transport & map symbols
        u"\U0001F1E0-\U0001F1FF"  # flags (iOS)
                           "]+", flags=re.UNICODE)

#use print(variable))

def randitem(filename):
    if filename == 'guests':
        rfile = open(guestFile, "r")
        data = rfile.read().splitlines()
        random.shuffle(data)
    else:
        if filename + '.txt' in versionFiles:
            if random.randint(0,100) < GimmickPercent:
                rfile = open(actDir + "/" + filename + ".txt", "r")
                data = rfile.read().splitlines()
                random.shuffle(data)

                # replacing end splitting the text 
                # when newline ('\n') is seen.
                # List = data.split("\n")
                rfile.close() 
                print(version + " file chosen")
            else:
                rfile = open("F:/MemedHams/Scripts/Code/" + filename + ".txt", "r")
                data = rfile.read().splitlines()
                random.shuffle(data)

                # replacing end splitting the text 
                # when newline ('\n') is seen.
                # List = data.split("\n")
                rfile.close()
                print("Standard file chosen")
        else:
            rfile = open("F:/MemedHams/Scripts/Code/" + filename + ".txt", "r")
            data = rfile.read().splitlines()
            random.shuffle(data)

        # replacing end splitting the text 
        # when newline ('\n') is seen.
        # List = data.split("\n")
        rfile.close()
        # print(version + " doesn't have a specific file")

    item = random.choice(data)
    repeatprevention(item, filename, data)

    return item


def replacements():
    global food1, food2, god, phenomena, subject
    #picking 2 random foods
    food1 = randitem("food")
    food2 = randitem("replacement")

    #picking a random phenomena
    phenomena = randitem("phenomena")
    subject = randitem("subject")

    #picking random god
    #1/3 religion selector
    religious = random.randint(0, 3)
    if religious == 2:
        god = randitem("god")
        print("chose " + god + " as deity")
    else:
        god = "he"
        print("Nonreligious Skinner")

    

replacements()

overrides = 0

if overrides == 1:
    # food1 = 'sexual activities'
    # food2 = 'A twitch Prime subscription'
    # god = 'Money'
    # phenomena = 'The disappearance of skinners evil twin' 
    subject = 'The upcoming pride month episodes' 

print(f"This episode: {food1} burns, {char1} replaces it with {food2}, however {char2} notices, luckily an excuse is made, namely {phenomena}. If possible, a mention of {subject} is made and {god} is blamed.")

#Determining the latest generations
Paths = os.listdir("F:/MemedHams/Scripts/Raw/") + os.listdir("F:/MemedHams/Scripts/Approved/") + os.listdir("F:/MemedHams/Scripts/Finished/")
try:
    Paths.remove("desktop.ini")
except:
    print("whoops?")

cleanPaths = []

for subpath in Paths:
    try:
        subpath = int(subpath.replace(".txt",""))
        cleanPaths.append(subpath)
    except:
        try:
            subpath = subpath.split('_')[3]
            subpath = int(subpath.replace(".txt",""))
            cleanPaths.append(subpath)
            # print("1st try")
        except:
            try:
                subpath = subpath.split('_')[2]
                subpath = int(subpath.replace(".txt",""))
                cleanPaths.append(subpath)
                # print("1st try")
            except:
                subpath = subpath.split('_')[1]
                subpath = int(subpath.replace(".txt",""))
                cleanPaths.append(subpath)

# print(Paths)

def MAX(cleanPaths):
        return (max(cleanPaths))
Iteration = (MAX(cleanPaths))+1

# print(Iteration)

#convert to integer and adding 1
# try:
#     Iteration = int(path.replace(".txt",""))+1
# except:
#     try:
#         path = path.split('_')[1]
#         Iteration = int(path.replace(".txt",""))+1
#         # print("1st try")
#     except:
#         path = path.split('_')[2]
#         Iteration = int(path.replace(".txt",""))+1

Iteration = str(Iteration).zfill(5)

Iteration = version + "_" + Iteration

print("creating episode: " + Iteration)

# Chat modifications!
modification = []
umdir = ''
umfile = ''
def updatechatmod():
    global modification, umdir, umfile
    if ModsEnabled == False:
        modification.append('none')
        return
    else:
        try:
            if len(os.listdir(Pmoddir)) >= 1:
                flist = os.listdir(Pmoddir)
                mdir = Pmoddir
            else:
                flist = os.listdir(moddir)
                mdir = moddir
            
            oldest = os_sorted(flist)[0]
            # print(oldest)


            coldest = oldest.split('.')[0]
            umdir = mdir
            umfile = oldest
            modfile = open(mdir + oldest, "r")

            modification.append(coldest.split('-')[0])
            modification.append(coldest.split('-')[1])
            modification.append(modfile.read())
            modfile.close()

            # os.rename(moddir + oldest, omoddir + oldest)
            # print(modification)
        except:
            modification.append('none')


def loadscene(Scenenum):
    
    fld = 'Scene' + str(Scenenum) + '/'
    
    listscenes = []
    if random.randint(0,90) < GimmickPercent:
         for folders in os.listdir(actDir):
            if folders.startswith(f'Scene{str(Scenenum)}'):
                listscenes.append(folders + '/')
    else:
        listscenes.append('Scene' + str(Scenenum) + '/')

    fld = random.choice(listscenes)
    print (f'Chose the script {fld} folder')
    epn = random.choice(os.listdir(fld))
    scenevars.append(fld)

    return fld + epn


if ModsEnabled == True:
    updatechatmod()
    # replace the chat mod variables
    modification[2] = modification[2].replace('FOOD1', food1)
    modification[2] = modification[2].replace('FOOD2', food2)
    modification[2] = modification[2].replace('DEITY', god)
    modification[2] = modification[2].replace('PHENOMENA', phenomena)
    modification[2] = modification[2].replace('SUBJECT', subject)
    modification[2] = modification[2].replace('Springfield', 'Memefield')
else:
    modification.append('none') 



#Importing text files and setting them as variables
with open(loadscene(1),'r') as file:
    S1T = file.read()
# S1T = S1T.replace('FOOD1', food1)
# S1T = S1T.replace('FOOD2', food2)
# S1T = S1T.replace('DEITY', god)
# S1T = S1T.replace('PHENOMENA', phenomena)
# S1T = S1T.replace('SUBJECT', subject)
# S1T = S1T.replace('Springfield', 'Memefield')

with open(loadscene(2),'r') as file:
    S2T = file.read()
# S2T = S2T.replace('FOOD1', food1)
# S2T = S2T.replace('FOOD2', food2)
# S2T = S2T.replace('DEITY', god)
# S2T = S2T.replace('PHENOMENA', phenomena)
# S2T = S2T.replace('SUBJECT', subject)
# S2T = S2T.replace('Springfield', 'Memefield')

with open(loadscene(3),'r') as file:
    S3T = file.read()
# S3T = S3T.replace('FOOD1', food1)
# S3T = S3T.replace('FOOD2', food2)
# S3T = S3T.replace('DEITY', god)
# S3T = S3T.replace('PHENOMENA', phenomena)
# S3T = S3T.replace('SUBJECT', subject)
# S3T = S3T.replace('Springfield', 'Memefield')

with open(loadscene(4),'r') as file:
    S4T = file.read()
# S4T = S4T.replace('FOOD1', food1)
# S4T = S4T.replace('FOOD2', food2)
# S4T = S4T.replace('DEITY', god)
# S4T = S4T.replace('PHENOMENA', phenomena)
# S4T = S4T.replace('SUBJECT', subject)
# S4T = S4T.replace('Springfield', 'Memefield')

with open(loadscene(5),'r') as file:
    S5T = file.read()
# S5T = S5T.replace('FOOD1', food1)
# S5T = S5T.replace('FOOD2', food2)
# S5T = S5T.replace('DEITY', god)
# S5T = S5T.replace('PHENOMENA', phenomena)
# S5T = S5T.replace('SUBJECT', subject)
# S5T = S5T.replace('Springfield', 'Memefield')

with open(loadscene(6),'r') as file:
    S6T = file.read()
# S6T = S6T.replace('FOOD1', food1)
# S6T = S6T.replace('FOOD2', food2)
# S6T = S6T.replace('DEITY', god)
# S6T = S6T.replace('PHENOMENA', phenomena)
# S6T = S6T.replace('SUBJECT', subject)
# S6T = S6T.replace('Springfield', 'Memefield')

with open(loadscene(7),'r') as file:
    S7T = file.read()
# S7T = S7T.replace('FOOD1', food1)
# S7T = S7T.replace('FOOD2', food2)
# S7T = S7T.replace('DEITY', god)
# S7T = S7T.replace('PHENOMENA', phenomena)
# S7T = S7T.replace('SUBJECT', subject)
# S7T = S7T.replace('Springfield', 'Memefield')

def replacements(input):
    input = input.replace('FOOD1', food1)
    input = input.replace('FOOD2', food2)
    input = input.replace('DEITY', god)
    input = input.replace('PHENOMENA', phenomena)
    input = input.replace('SUBJECT', subject)
    input = input.replace('Springfield', 'Memefield')
    input = input.replace('CITIZEN', randitem('guests'))
    input = input.replace('FURSONA', 'a ' + makeFurry())

    return input

gaymodifiers = ["Hint at a possible relationship between the two.", 
                "Chalmers is hopelessly in love with Skinner.", 
                "Skinner has a long standing crush on Chalmers.", 
                "There is a romantic tension between the two.", 
                "Both secretly love each other romantically but could never admit it." ,
                "This is Skinner and Chalmers's first date." ,
                "Chalmers is super rude and VERY angry at Skinner. This is because he does not know how to express his love for Skinner." ,
                "Skinner and Chalmers have been happily married for 20 years.",
                "Skinner and Chalmers are ex lovers, but they find out that the love never stopped, and consider getting back together!",
                "Skinner and Chalmers are in a polyamorous relationship with one of the memefield residents. Pick between Chief, Sonic, Shadow, Vangoatt, Artic, The Adversary, a random Roomba, A Roomboss, The RoomFather, Mark Markson, Millhouse's mom, That hot guy down the street, that they should really get some water over to him, because he is overheated or the Cube.",
                "Skinner and Chalmers are serious discussions about adopting a child.",
                "Skinner and Chalmers are serious discussions about adopting a child despite the implications of the universe resetting.",
                "Skinner and Chalmers just had sex, hahaha, nice. Take that, you filthy degenerates.",
                "Skinner and Chalmers are in a relationship but they don't know it yet.",
                "Skinner and Chalmers are in a relationship but they don't know it yet, however the universe resets before they can find out.",
                "Skinner and Chalmers are in a relationship but they don't know it yet, however the universe resets before they can find out. They are also in a polyamorous relationship with one of the memefield residents. Pick between Chief, Sonic, Shadow, Vangoatt, Artic, The Adversary, a random Roomba, A Roomboss, The RoomFather, Mark Markson, Millhouse's mom, That hot guy down the street, that they should really get some water over to him, because he is overheated or the Cube.",
                "EVERYONE is in love with everyone else, free love baby, make love not war!",
                "It's Pride Month. You know what that means.",
                "Skinner and Chalmers have been happily married for 20 years and this is Skinner and Chalmers's first date.",
                "Skinner and Chalmers go out in a restaurant of their choice. During a good bottle of Yip-Yip-Whoop-Whoop wine, Skinner proposes despite the fact they're married for 20 years."
                ]


furryMods = [
    f'Skinner has rented out his kitchen for another furry convention and with the profit commissioned his new fursuit. He reveals his fursona is a {makeFurry()}. Chalmers reveals his fursona is a {makeFurry()}.',
    f'Skinner and Chalmers are at a furry convention. Skinner reveals his fursona is a {makeFurry()}. Chalmers reveals his fursona is a {makeFurry()}.',
    f'Skinner has been commissioned to make a fursuit of his own fursona, a {makeFurry()}. Chalmers turns out to be the artist and delivers the suit while in his own fursuit, a {makeFurry()}.',
    f'Skinner references his fursona, a {makeFurry()}. He wants to switch things up, and asks Chalmers opinion on a new fursona, a {makeFurry()}.',
    f'Skinner\'s Fursona, a {makeFurry()} has come to life, and is causing mischief around town! Only Chalmers\' fursona, a {makeFurry()} can stop the madness!',
    f'Skinnner is dressed as his fursona, a {makeFurry()}. Chalmers is dressed as his own fursona, a {makeFurry()}. CITIZEN walks in and stares at them, but they are accepting and kind.',

]


sfx = [
    '[doorbell]',
    '[doorbell rings]',
    '[audience gasp]',    
    '[gun cocking]',
    '[gunshot]',
    '[explosion]',
    '[dun dun dun]',
    '[alert sound]',
    '[alert]',
    '[tada]',
    '[boing]',
]

sfxmod = 'This is a special episode, we will make it a very long one. Do not output scene numbers or scene names. The following sound effects are available, please use them sparingly: \n '
sfxlist = ''
for sound in sfx:
    sfxlist = sfxlist + sound + ' \n'

sfxmod = sfxmod + sfxlist

def generatescene(script, scene):
    if Gay == 1:
        scene = scene + '\n \n' + random.choice(gaymodifiers)
        # print(scene)
    
    
    if modification[0] != 'none':
        scene = scene + '''\n the following is a viewer suggested modification to the script: \n''' + modification[2] + '''\n Please ensure if scene numbers are mentioned that the script is modified correctly or follow up on the modification in a way that's meaningful and consistent. DO NOT just repeat the modification but implement it faithfully.  \n''' 
        # print(scene)

    messages = [
    {"role": "user", "content": """ You are a professional script writer for an online comedy show. The style of comedy is naive, a bit nonsensical, silly and absurd. Do not assume it is related to the Simpsons.
     Do not repeat any information from the this message.  Keep it brief and to the point.

    The previous part of the script is as follows: 
    """ + script + """	


    """ + sfxmod + """

    Stick strictly to the following format including special characters, don't add other formatting or generate anything outside of the context of the script:  
    character1: [emotion] "speech" 
    character2: [emotion] "speech" 
    character3: [emotion] "speech" 
    etc.

    Please note that character1, character2 and character3 are placeholders, ensure the names of the characters in the story are substituted. Please make sure that a character is mentioned EVERY time at the start of the line when that character speaks.

    if you include narration make sure it's on its own line, not in brackets. Ignore any content you cannot generate an output for and instead improvise your way around it.

    This is a special episode, we will make it a very long one.

    Ensure the emotion is within square brackets   """},
    {"role": "assistant", "content": """Of course, I will write this in character and won't break the formatting above.  

    I will stick to the following format, replacing the placeholders with the correct character names: 
    character1: [emotion] "speech" 
    character2: [emotion] "speech" 
    character3: [emotion] "speech" 

     """},
    {"role": "user", "content": """Continue writing a script for an AI generated tv show.   
        
    The next scene to generate is as follows; 
    """ + scene}
    ]

    for msg in messages:
        if "content" in msg and isinstance(msg["content"], str):
            msg["content"] = replacements(msg["content"])

    encodeds = tokenizer.apply_chat_template(messages, return_tensors="pt")

    model_inputs = encodeds.to(device)
    model.to(device)

    generated_ids = model.generate(model_inputs, max_new_tokens=tokennum, do_sample=True, temperature=temperature)
    decoded = tokenizer.batch_decode(generated_ids)
    # print(decoded[0])

    curscript = decoded[0].split("<|end_header_id|>")[-1]
    curscript = curscript.removesuffix('<|eot_id|>')
    curscript = wordfilter(curscript)
    last = curscript
    return last, curscript

# print(S1T)



#AI initialization

if Gay == 1:
    S1T = S1T + '\n' + random.choice(gaymodifiers)
    print(S1T)

if furry == 1:
    S1T = S1T + '\n' + random.choice(furryMods)
    # print(scene)
    
if modification[0] != 'none':
    S1T = S1T + '\n the following is a viewer suggested modification to the script, however make no mention of it being viewer suggested in your output, please make sure to include it while still sticking to the formatting required: \n' + modification[2]
    print(S1T)

messages = [
    {"role": "user", "content": """ You are a professional script writer for an online comedy show. Do not assume it is related to the Simpsons. 
     
     Do not repeat any information from the this message.  Keep it brief and to the point and silly.

    Stick strictly to the following format including special characters, don't add other formatting or generate anything outside of the context of the script:  
    character1: [emotion] "speech" 
    character2: [emotion] "speech" 
    character3: [emotion] "speech" 
    etc.

    Please note that character1, character2 and character3 are placeholders, ensure the names of the characters in the story are substituted.  Please make sure that a character is mentioned EVERY time at the start of the line when that character speaks.

    """ + sfxmod + """

    if you include narration make sure it's on its own line, not in brackets. Ignore any content you cannot generate an output for and instead improvise your way around it.

    Ensure the emotion is within square brackets   """},
    {"role": "assistant", "content": """Of course, I will write this in character and won't break the formatting above. 

    I will stick to the following format, replacing the placeholders with the correct character names: 
    character1: [emotion] "speech" 
    character2: [emotion] "speech" 
    character3: [emotion] "speech" 

     """},
    {"role": "user", "content": """We're writing the script for an AI generated tv show.  
    """ + S1T}
]

for msg in messages:
        if "content" in msg and isinstance(msg["content"], str):
            msg["content"] = replacements(msg["content"])

encodeds = tokenizer.apply_chat_template(messages, return_tensors="pt")

model_inputs = encodeds.to(device)
model.to(device)

generated_ids = model.generate(model_inputs, max_new_tokens=tokennum, do_sample=True, temperature=temperature)
decoded = tokenizer.batch_decode(generated_ids)
# print(decoded[0])

prev = decoded[0].split("<|end_header_id|>")[-1]
prev = prev.removesuffix('<|eot_id|>')
prev = wordfilter(prev)
scene1 = prev

print(scene1)

os.mkdir("F:/MemedHams/Scripts/Raw/" + str(Iteration).zfill(5))
if scenevars[0] == 'Scene1/':
    scriptpart = "/1_Door.txt"
elif scenevars[0] == 'Scene1b/':
    scriptpart = "/1_Podcast.txt"
elif scenevars[0] == 'Scene1c/':
    scriptpart = "/1_Bedroom.txt"
with open("F:/MemedHams/Scripts/Raw/" + str(Iteration).zfill(5) + scriptpart, "w") as f:
    with redirect_stdout(f):
        print(scene1)
#scene2


prev, scene2 = generatescene(prev, S2T)

print(scene2)
#print(json.dumps(output, indent=2))
with open("F:/MemedHams/Scripts/Raw/" + str(Iteration).zfill(5) + "/2_Kitchen.txt", "w") as f:
    with redirect_stdout(f):
        print(scene2)


#Main AI workings
#Scene 3 - A substitute

prev, scene3 = generatescene(prev, S3T)

print(scene3)
#print(json.dumps(output, indent=2))
with open("F:/MemedHams/Scripts/Raw/" + str(Iteration).zfill(5) + "/3_OutWindow.txt", "w") as f:
    with redirect_stdout(f):
        print(scene3)

#Main AI workings
#Scene 4 - Caught?
prev, scene4 = generatescene(prev, S4T)

print(scene4)
#print(json.dumps(output, indent=2))
with open("F:/MemedHams/Scripts/Raw/" + str(Iteration).zfill(5) + "/4_Smoke.txt", "w") as f:
    with redirect_stdout(f):
        print(scene4)


#Main AI workings
#Scene 5 - Caught?
prev, scene5 = generatescene(prev, S5T)

print(scene5)
#print(json.dumps(output, indent=2))
with open("F:/MemedHams/Scripts/Raw/" + str(Iteration).zfill(5) + "/5_diningroom.txt", "w") as f:
    with redirect_stdout(f):
        print(scene5)


#Main AI workings
#Scene 6 - A fire!
prev, scene6 = generatescene(prev, S6T)

print(scene6)
#print(json.dumps(output, indent=2))
with open("F:/MemedHams/Scripts/Raw/" + str(Iteration).zfill(5) + "/6_fire.txt", "w") as f:
    with redirect_stdout(f):
        print(scene6)


#Main AI workings
#Scene 7 - Goodbye
prev, scene7 = generatescene(prev, S7T)

print(scene7)
#print(json.dumps(output, indent=2))
with open("F:/MemedHams/Scripts/Raw/" + str(Iteration).zfill(5) + "/7_goodbye.txt", "w") as f:
    with redirect_stdout(f):
        print(scene7)


FullScript = str(scene1 + "\n\n" + scene2 + "\n\n" + scene3 + "\n\n" + scene4 + "\n\n" + scene5 + "\n\n" + scene6 + "\n\n" + scene7)



with open("F:/MemedHams/Scripts/Raw/" + str(Iteration).zfill(5) + ".txt", "w") as f:
    with redirect_stdout(f):
        print(FullScript)

with open("F:/MemedHams/Scripts/Raw/META_" + str(Iteration).zfill(5) + ".txt", "w") as f:
    with redirect_stdout(f):
        print("")
        print(char1)
        print(char2)
        print(food1)
        print(food2)
        if god == 'he':
            print('none')
        else:
            print(god.split('god', 1)[0])
        print(phenomena)
        print(subject)
        if modification[0] != 'none':
            print('Modification number: ' + modification[0])
            print('Modification by: ' + modification[1])
            print('Modification: ' + modification[2])
        else:
            print('no modification!')

with open("F:/MemedHams/Scripts/latest.txt", "w") as f:
    with redirect_stdout(f):
        print(umdir)
        print(umfile)
