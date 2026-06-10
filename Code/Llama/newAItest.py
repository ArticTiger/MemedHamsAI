import os
import random
import re
import sys
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from contextlib import redirect_stdout
from natsort import os_sorted

device = "cuda" # the device to load the model onto

# model = AutoModelForCausalLM.from_pretrained("meta-llama/Meta-Llama-3-8B-Instruct", torch_dtype=torch.bfloat16)
# tokenizer = AutoTokenizer.from_pretrained("meta-llama/Meta-Llama-3-8B-Instruct")
model = AutoModelForCausalLM.from_pretrained("mistralai/Mistral-7B-Instruct-v0.2", torch_dtype=torch.bfloat16)
tokenizer = AutoTokenizer.from_pretrained("mistralai/Mistral-7B-Instruct-v0.2")

startdir = 'F:/MemedHams/Scripts/Code/Llama'
moddir = 'Y:/Modifiers/'
omoddir = 'Y:/oldmodifiers/'

char1 = 'Skinner'
char2 = 'chalmers'
scenevars = []

GimmickPercent = 30
last = []
lastcount = 1000
# try:
#     char2 = sys.argv[2]
# except:
#     print('Standard script time')

#set the right folder depending on version of the script and change working directory
try:
    version = sys.argv[1]
except:
    version = 'MemedHams'
    # version = "S_Halo"

actDir = startdir + '/' + version
versionFiles = os.listdir(actDir)

os.chdir(startdir + '/' + version)

print(os.getcwd())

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
        print('item in list: ' + item)
        repeatprevention(item, type, List)
    else:
        last.insert(0, item)
        repeatlist(last, type)
    return item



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
        print(version + " doesn't have a specific file")

    item = random.choice(data)
    repeatprevention(item, filename, data)

    return item


def replacements():
    global food1, food2, god, phenomena, subject
    #picking 2 random foods
    food1 = randitem("food")
    food2 = randitem("replacement")

    #picking random god
    #1/3 religion selector
    religious = random.randint(0, 3)
    if religious == 3:
        god = randitem("god")
        print("chose " + god + " as deity")
    else:
        god = "he"
        print("Nonreligious Skinner")

    #picking a random phenomena
    phenomena = randitem("phenomena")
    subject = randitem("subject")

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

print(Iteration)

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

def updatechatmod():
    global modification
    try:
        flist = os.listdir(moddir)
        
        oldest = os_sorted(flist)[0]
        # print(oldest)

        coldest = oldest.split('.')[0]
        modfile = open(moddir + oldest, "r")

        modification.append(coldest.split('-')[0])
        modification.append(coldest.split('-')[1])
        modification.append(modfile.read())
        modfile.close()

        os.rename(moddir + oldest, omoddir + oldest)
        print(modification)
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

updatechatmod()
# replace the chat mod variables
modification[2] = modification[2].replace('FOOD1', food1)
modification[2] = modification[2].replace('FOOD2', food2)
modification[2] = modification[2].replace('DEITY', god)
modification[2] = modification[2].replace('PHENOMENA', phenomena)
modification[2] = modification[2].replace('SUBJECT', subject)
modification[2] = modification[2].replace('Springfield', 'Memefield')

#Importing text files and setting them as variables
with open(loadscene(1),'r') as file:
    S1T = file.read()
S1T = S1T.replace('FOOD1', food1)
S1T = S1T.replace('FOOD2', food2)
S1T = S1T.replace('DEITY', god)
S1T = S1T.replace('PHENOMENA', phenomena)
S1T = S1T.replace('SUBJECT', subject)
S1T = S1T.replace('Springfield', 'Memefield')

with open(loadscene(2),'r') as file:
    S2T = file.read()
S2T = S2T.replace('FOOD1', food1)
S2T = S2T.replace('FOOD2', food2)
S2T = S2T.replace('DEITY', god)
S2T = S2T.replace('PHENOMENA', phenomena)
S2T = S2T.replace('SUBJECT', subject)
S2T = S2T.replace('Springfield', 'Memefield')

with open(loadscene(3),'r') as file:
    S3T = file.read()
S3T = S3T.replace('FOOD1', food1)
S3T = S3T.replace('FOOD2', food2)
S3T = S3T.replace('DEITY', god)
S3T = S3T.replace('PHENOMENA', phenomena)
S3T = S3T.replace('SUBJECT', subject)
S3T = S3T.replace('Springfield', 'Memefield')

with open(loadscene(4),'r') as file:
    S4T = file.read()
S4T = S4T.replace('FOOD1', food1)
S4T = S4T.replace('FOOD2', food2)
S4T = S4T.replace('DEITY', god)
S4T = S4T.replace('PHENOMENA', phenomena)
S4T = S4T.replace('SUBJECT', subject)
S4T = S4T.replace('Springfield', 'Memefield')

with open(loadscene(5),'r') as file:
    S5T = file.read()
S5T = S5T.replace('FOOD1', food1)
S5T = S5T.replace('FOOD2', food2)
S5T = S5T.replace('DEITY', god)
S5T = S5T.replace('PHENOMENA', phenomena)
S5T = S5T.replace('SUBJECT', subject)
S5T = S5T.replace('Springfield', 'Memefield')

with open(loadscene(6),'r') as file:
    S6T = file.read()
S6T = S6T.replace('FOOD1', food1)
S6T = S6T.replace('FOOD2', food2)
S6T = S6T.replace('DEITY', god)
S6T = S6T.replace('PHENOMENA', phenomena)
S6T = S6T.replace('SUBJECT', subject)
S6T = S6T.replace('Springfield', 'Memefield')

with open(loadscene(7),'r') as file:
    S7T = file.read()
S7T = S7T.replace('FOOD1', food1)
S7T = S7T.replace('FOOD2', food2)
S7T = S7T.replace('DEITY', god)
S7T = S7T.replace('PHENOMENA', phenomena)
S7T = S7T.replace('SUBJECT', subject)
S7T = S7T.replace('Springfield', 'Memefield')

gaymodifiers = ["\n \n Hint at a possible relationship between the two.", 
                "\n \n Chalmers is hopelessly in love with Skinner.", 
                "\n \n Skinner has a long standing crush on Chalmers.", 
                "\n \n There is a romantic tension between the two.", 
                "\n \n Both secretly love each other romantically but could never admit it." 
                "\n \n This is Skinner and Chalmers's first date." 
                "\n \n Skinner and Chalmers have been happily married for 20 years."]

#Make it gay
if random.randint(0,10) == 0:
    Gay = 1
    print("ITS GAY TIME!")
else:
    Gay = 0



def generatescene(script, scene):
    if Gay == 1:
        scene = scene + '\n' + random.choice(gaymodifiers)
        # print(scene)
    
    if modification[0] != 'none':
        scene = scene + '\n the following is a viewer suggested modification to the script, however make no mention of it being viewer suggested in your output, you MUST include it, ONLY output the script or I will cry: \n' + modification[2]
        # print(scene)

    messages = [
    {"role": "user", "content": """Today we're writing an AI generated comedy web show. 
     
     We have already generated the previous scenes, here is a reminder:
    """ + script + """ 
     
     Do not repeat any information from the this message.  Keep it brief and to the point.

    Stick strictly to the following format including special characters, don't add other formatting or generate anything outside of the context of the script:  
    character: [emotion] "speech" 
    character: [emotion] "speech" 
    character: [emotion] "speech" 

    if you include narration make sure it's on its own line, not in brackets. 

    Keep the script concise and to the point.

    Ensure the emotion is within square brackets   """},
    {"role": "assistant", "content": "Of course, I will write this in character and won't break the formatting above. I will not include actions or narration in square brackets and on their own lines. "},
    {"role": "user", "content": """Continue writing a script for an AI generated tv show.   
        
    The next scene to generate is as follows; 
    """ + scene}
    ]

    encodeds = tokenizer.apply_chat_template(messages, return_tensors="pt")

    model_inputs = encodeds.to(device)
    model.to(device)

    generated_ids = model.generate(model_inputs, max_new_tokens=tokennum, do_sample=True)
    decoded = tokenizer.batch_decode(generated_ids)
    # print(decoded[0])

    curscript = decoded[0].split("[/INST]")[-1]
    last = script + "\n\n" + curscript
    return last, curscript

# print(S1T)

tokennum = 800

#AI initialization

if Gay == 1:
        S1T = S1T + '\n' + random.choice(gaymodifiers)
        print(S1T)
    
if modification[0] != 'none':
    S1T = S1T + '\n the following is a viewer suggested modification to the script, however make no mention of it being viewer suggested in your output, you MUST include it, ONLY output the script or I will cry: \n' + modification[2]
    print(S1T)

messages = [
    {"role": "user", "content": """Today we're writing an AI generated comedy web show. Do not assume it is related to the Simpsons. 
     
     Do not repeat any information from the this message.  Keep it brief and to the point.

    Stick strictly to the following format including special characters, don't add other formatting or generate anything outside of the context of the script:  
    character: [emotion] "speech" 
    character: [emotion] "speech" 
    character: [emotion] "speech" 

    if you include narration make sure it's on its own line, not in brackets. 

    Ensure the emotion is within square brackets   """},
    {"role": "assistant", "content": "Of course, I will write this in character and won't break the formatting above. I will not include actions or narration in square brackets and on their own lines. "},
    {"role": "user", "content": """We're writing the script for an AI generated tv show.  
    """ + S1T}
]

encodeds = tokenizer.apply_chat_template(messages, return_tensors="pt")

model_inputs = encodeds.to(device)
model.to(device)

generated_ids = model.generate(model_inputs, max_new_tokens=1500, do_sample=True)
decoded = tokenizer.batch_decode(generated_ids)
# print(decoded[0])

prev = decoded[0].split("[/INST]")[-1]
scene1 = prev

print(scene1)

os.mkdir("F:/MemedHams/Scripts/Raw/" + str(Iteration).zfill(5))
if scenevars[0] == 'Scene1/':
    scriptpart = "/1_Door.txt"
elif scenevars[0] == 'Scene1b/':
    scriptpart = "/1_Podcast.txt"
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
