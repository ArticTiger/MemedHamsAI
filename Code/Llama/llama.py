import json
import argparse
import os
import random
import time
import re
import sys

startdir = 'F:/MemedHams/Scripts/Code/Llama'

char1 = 'Skinner'
char2 = 'chalmers'

GimmickPercent = 20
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
    # version = "S_NewYear"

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
            lastfile.write(entries+"\n")
        lastfile.close()
    
def repeatprevention(item, type, List):
    

    with open(startdir + "/Last/" + type + ".txt", 'r') as lastfile:
        last = lastfile.readlines()
        lastfile.close()

    last = list(map(str.strip,last))
    if item in last:
        item = random.choice(List)
        repeatprevention(item, type, List)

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

#use print(emoji_pattern.sub(r'', variable))

def randitem(filename):
    if filename + '.txt' in versionFiles:
        if random.randint(0,100) < GimmickPercent:
            rfile = open(actDir + "/" + filename + ".txt", "r")
            data = rfile.read()

            # replacing end splitting the text 
            # when newline ('\n') is seen.
            List = data.split("\n")
            rfile.close() 
            print(version + " file chosen")
        else:
            rfile = open("F:/MemedHams/Scripts/Code/" + filename + ".txt", "r")
            data = rfile.read()

            # replacing end splitting the text 
            # when newline ('\n') is seen.
            List = data.split("\n")
            rfile.close()
            print("Standard file chosen")
    else:
        rfile = open("F:/MemedHams/Scripts/Code/" + filename + ".txt", "r")
        data = rfile.read()

        # replacing end splitting the text 
        # when newline ('\n') is seen.
        List = data.split("\n")
        rfile.close()
        print(version + " doesn't have a specific file")

    item = random.choice(List)
    repeatprevention(item, filename, List)

    return item

# #deity shenanigans
# godFile = open("F:\MemedHams\Scripts\Code\gods.txt", "r")
  
# # reading the gods file
# data = godFile.read()

# # replacing end splitting the text 
# # when newline ('\n') is seen.
# godList = data.split("\n")
# godFile.close()



# #Food shenanigans
# foodFile = open("F:\MemedHams\Scripts\Code\FOOD.txt", "r")
  
# # reading the FOOD file
# data = foodFile.read()
  
# # replacing end splitting the text 
# # when newline ('\n') is seen.
# foodList = data.split("\n")
# foodFile.close()

# #phenomena shenanigans
# phenomenaFile = open("F:\MemedHams\Scripts\Code\PHENOMENA.txt", "r")
  
# # reading the PHENOMENA file
# data2 = phenomenaFile.read()
  
# # replacing end splitting the text 
# # when newline ('\n') is seen.
# PhenomenaList = data2.split("\n")
# phenomenaFile.close()

# #Subject shenanigans
# subjectFile = open(actDir + "/Subjects.txt", "r")
  
# # reading the PHENOMENA file
# data2 = subjectFile.read()
  
# # replacing end splitting the text 
# # when newline ('\n') is seen.
# subjectList = data2.split("\n")
# subjectFile.close()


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

overrides = 0

if overrides == 1:
    food1 = 'Vegan Shepherds pie'
    # food2 = 'an illusive mushroom'
    # # god = 'Mighty ORB'
    # phenomena = 'Herd of sheep that climbed through the window and are occupying the kitchen' 
    # subject = 'the wonderful Dezenz' 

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

def loadscene(Scenenum):
    fld = 'Scene' + str(Scenenum) + '/'
    epn = random.choice(os.listdir(fld))

    return fld + epn


#Importing text files and setting them as variables
with open(loadscene(1),'r') as file:
    S1T = file.read()
S1T = S1T.replace('FOOD1', food1)
S1T = S1T.replace('FOOD2', food2)
S1T = S1T.replace('DEITY', god)
S1T = S1T.replace('PHENOMENA', phenomena)
S1T = S1T.replace('SUBJECT', subject)

with open(loadscene(2),'r') as file:
    S2T = file.read()
S2T = S2T.replace('FOOD1', food1)
S2T = S2T.replace('FOOD2', food2)
S2T = S2T.replace('DEITY', god)
S2T = S2T.replace('PHENOMENA', phenomena)
S2T = S2T.replace('SUBJECT', subject)

with open(loadscene(3),'r') as file:
    S3T = file.read()
S3T = S3T.replace('FOOD1', food1)
S3T = S3T.replace('FOOD2', food2)
S3T = S3T.replace('DEITY', god)
S3T = S3T.replace('PHENOMENA', phenomena)
S3T = S3T.replace('SUBJECT', subject)

with open(loadscene(4),'r') as file:
    S4T = file.read()
S4T = S4T.replace('FOOD1', food1)
S4T = S4T.replace('FOOD2', food2)
S4T = S4T.replace('DEITY', god)
S4T = S4T.replace('PHENOMENA', phenomena)
S4T = S4T.replace('SUBJECT', subject)

with open(loadscene(5),'r') as file:
    S5T = file.read()
S5T = S5T.replace('FOOD1', food1)
S5T = S5T.replace('FOOD2', food2)
S5T = S5T.replace('DEITY', god)
S5T = S5T.replace('PHENOMENA', phenomena)
S5T = S5T.replace('SUBJECT', subject)

with open(loadscene(6),'r') as file:
    S6T = file.read()
S6T = S6T.replace('FOOD1', food1)
S6T = S6T.replace('FOOD2', food2)
S6T = S6T.replace('DEITY', god)
S6T = S6T.replace('PHENOMENA', phenomena)
S6T = S6T.replace('SUBJECT', subject)

with open(loadscene(7),'r') as file:
    S7T = file.read()
S7T = S7T.replace('FOOD1', food1)
S7T = S7T.replace('FOOD2', food2)
S7T = S7T.replace('DEITY', god)
S7T = S7T.replace('PHENOMENA', phenomena)
S7T = S7T.replace('SUBJECT', subject)

print(S1T)

tokennum = 850

#AI initialization
from llama_cpp import Llama
from contextlib import redirect_stdout

seed = random.randint(0,9999999)

#passing model and seed arguments to AI engine
parser = argparse.ArgumentParser()
#parser.add_argument("-m", "--model", type=str, default="E:\AI\llama\ggml-gpt4all-l13b-snoozy.bin")
parser.add_argument("-m", "--model", type=str, default="F:\MemedHams\models\ggml-nous-gpt4-vicuna-13b.bin")
parser.add_argument("-s", "--seed", type=int, default=seed)
parser.add_argument("--repeat_penalty", type=float, default=2.5, help="penalize repeat sequence of tokens",dest="repeat_penalty")
parser.add_argument("--temp", type=float, default=10, help="temperature",dest="temp")
parser.add_argument(
    "-ins",
    "--instruct",
    action="store_true",
    help="run in instruction mode (use with Alpaca or Vicuna models)",
    dest="instruct",
    default=True
)
args = parser.parse_args()

llm = Llama(model_path=args.model, seed=args.seed, n_ctx=2048)

#Main AI workings
#Scene 1 - Greeting
output = llm(
    S1T,
    max_tokens=tokennum,
    stop=[],
    echo=False,
)

Isolate = output["choices"]

textProc1 = Isolate[0].values()
textOut = list(textProc1)[0]

scene1a = textOut


output = llm(
    """### Instruction:\n
    The prompt below is a question to answer, a task to complete, or a conversation to respond to; decide which and write an appropriate response. Stick to the format mentioned in the prompt.\n\n

    Stick strictly to the following format including special characters, don't add other formatting or generate anything outside of the context of the script:\n\n
    """ + char1 + """: [emotion] "speech" \n
    """ + char2 + """: [emotion] "speech" \n
    """ + char1 + """: [emotion] "speech" \n
    Ensure the emotion is within [] brackets \n\n

    Stick to one sentence per line. \n\n

    ### Prompt: \n
    Read the following:\n
    """ + scene1a + """\n\n
    
    Write a continuation of this scene in the same format.\n\n
    
    ### Response: \n""",
    max_tokens=tokennum,
    stop=[],
    echo=False,
)

Isolate = output["choices"]

textProc1 = Isolate[0].values()
textOut = list(textProc1)[0]

scene1 = scene1a + '\n\n' + textOut

print(scene1)
#print(json.dumps(output, indent=2))
os.mkdir("F:/MemedHams/Scripts/Raw/" + str(Iteration).zfill(5))
with open("F:/MemedHams/Scripts/Raw/" + str(Iteration).zfill(5) + "/1_Door.txt", "w") as f:
    with redirect_stdout(f):
        print(emoji_pattern.sub(r'', scene1))


time.sleep(10)

#Main AI workings
#Scene 2 - Burnt Food
output = llm(
    S2T,
    max_tokens=tokennum,
    stop=[],
    echo=False,
)

Isolate = output["choices"]

textProc1 = Isolate[0].values()
textOut = list(textProc1)[0]

scene2a = textOut

output = llm(
    """### Instruction:\n
    The prompt below is a question to answer, a task to complete, or a conversation to respond to; decide which and write an appropriate response. \n\n

    Stick strictly to the following format including special characters, don't add other formatting or generate anything outside of the context of the script:\n\n
    """ + char1 + """: [emotion] "speech" \n
    """ + char1 + """: [emotion] "speech" \n
    """ + char1 + """: [emotion] "speech" \n
    Ensure the emotion is within [] brackets \n\n

    Stick to one sentence per line. \n\n

    ### Prompt: \n
    Read the following:\n
    """ + scene2a + """\n\n
    
    Rewrite this script with the following tweaks: \n
    extend the scene if it is too short\n
    Avoid Narration\n
    Ensure the only character name used at the start of the sentence is Skinner.\n
    Take out actions. \n
    Make sure the first name of the character saying the line is at the start of the line followed by a ':'. \n
    Ensure the output is still a coherent full conversation, take out repeat lines.\n\n
     
    ### Response: \n""",
    max_tokens=tokennum,
    stop=[],
    echo=False,
)

Isolate = output["choices"]

textProc1 = Isolate[0].values()
textOut = list(textProc1)[0]

scene2 = textOut

print(scene2)
#print(json.dumps(output, indent=2))
with open("F:/MemedHams/Scripts/Raw/" + str(Iteration).zfill(5) + "/2_Kitchen.txt", "w") as f:
    with redirect_stdout(f):
        print(emoji_pattern.sub(r'', scene2))


time.sleep(10)

#Main AI workings
#Scene 3 - A substitute
output = llm(
    S3T,
    max_tokens=tokennum,
    stop=[],
    echo=False,
)

Isolate = output["choices"]

textProc1 = Isolate[0].values()
textOut = list(textProc1)[0]

scene3a = textOut

output = llm(
    """### Instruction:\n
    The prompt below is a question to answer, a task to complete, or a conversation to respond to; decide which and write an appropriate response. \n\n

    Stick strictly to the following format including special characters, don't add other formatting or generate anything outside of the context of the script:\n\n
    """ + char1 + """: [emotion] "speech" \n
    """ + char1 + """: [emotion] "speech" \n
    """ + char1 + """: [emotion] "speech" \n
    Ensure the emotion is within [] brackets \n\n

    Stick to one sentence per line. \n\n

    ### Prompt: \n
    Read the following:\n
    """ + scene3a + """\n\n
    
    Rewrite this script with the following tweaks: \n
    Make sure the replacement dish """ + food2 + """ is mentioned. \n
    extend the scene if it is too short\n
    Avoid Narration\n
    Ensure the only character name used at the start of the sentence is Skinner.\n
    Take out actions. \n
    Make sure the first name of the character saying the line is at the start of the line followed by a ':'. \n
    Ensure the output is still a coherent full conversation, take out repeat lines.\n\n

    ### Response: \n""",
    max_tokens=tokennum,
    stop=[],
    echo=False,
)

Isolate = output["choices"]

textProc1 = Isolate[0].values()
textOut = list(textProc1)[0]

scene3 = textOut

print(scene3)
#print(json.dumps(output, indent=2))
with open("F:/MemedHams/Scripts/Raw/" + str(Iteration).zfill(5) + "/3_OutWindow.txt", "w") as f:
    with redirect_stdout(f):
        print(emoji_pattern.sub(r'', scene3))

time.sleep(10)

#Main AI workings
#Scene 4 - Caught?
output = llm(
    S4T,
    max_tokens=tokennum,
    stop=[],
    echo=False,
)

Isolate = output["choices"]

textProc1 = Isolate[0].values()
textOut = list(textProc1)[0]

scene4a = textOut

output = llm(
    """### Instruction:\n
    The prompt below is a question to answer, a task to complete, or a conversation to respond to; decide which and write an appropriate response. \n\n

    Stick strictly to the following format including special characters, don't add other formatting or generate anything outside of the context of the script:\n\n
    """ + char2 + """: [emotion] "speech" \n
    """ + char1 + """: [emotion] "speech" \n
    """ + char2 + """: [emotion] "speech" \n
    Ensure the emotion is within [] brackets \n\n

    Stick to one sentence per line. \n\n

    ### Prompt: \n
    Read the following:\n
    """ + scene4a + """\n\n
    
    Rewrite this script with the following tweaks: \n
    extend the scene if it is too short\n
    Avoid Narration\n
    Ensure the only character names used at the start of the sentence are """ + char2 + """ and """ + char1 + """.\n
    Take out actions. \n
    Make sure the first name of the character saying the line is at the start of the line followed by a ':'. \n
    Ensure the output is still a coherent full conversation, take out repeat lines.\n\n

    ### Response: \n""",
    max_tokens=tokennum,
    stop=[],
    echo=False,
)

Isolate = output["choices"]

textProc1 = Isolate[0].values()
textOut = list(textProc1)[0]

scene4 = textOut

print(scene4)
#print(json.dumps(output, indent=2))
with open("F:/MemedHams/Scripts/Raw/" + str(Iteration).zfill(5) + "/4_Smoke.txt", "w") as f:
    with redirect_stdout(f):
        print(emoji_pattern.sub(r'', scene4))

time.sleep(10)

#Main AI workings
#Scene 5 - Caught?
output = llm(
    S5T,
    max_tokens=tokennum,
    stop=[],
    echo=False,
)

Isolate = output["choices"]

textProc1 = Isolate[0].values()
textOut = list(textProc1)[0]

scene5a = textOut

output = llm(
    """### Instruction:\n
    The prompt below is a question to answer, a task to complete, or a conversation to respond to; decide which and write an appropriate response. \n\n

    Stick strictly to the following format including special characters, don't add other formatting or generate anything outside of the context of the script:\n\n
    """ + char2 + """: [emotion] "speech" \n
    """ + char1 + """: [emotion] "speech" \n
    """ + char2 + """: [emotion] "speech" \n
    Ensure the emotion is within [] brackets \n\n

    Stick to one sentence per line. \n\n

    ### Prompt: \n
    Read the following:\n
    """ + scene5a + """\n\n
    
    Rewrite this script with the following tweaks: \n
    extend the scene if it is too short\n
    Avoid Narration\n
    Ensure the only character names used at the start of the sentence are """ + char2 + """ and """ + char1 + """.\n
    Take out actions. \n
    Make sure the first name of the character saying the line is at the start of the line followed by a ':'. \n
    Ensure the output is still a coherent full conversation, take out repeat lines.\n\n
        
    ### Response: \n""",
    max_tokens=tokennum,
    stop=[],
    echo=False,
)

Isolate = output["choices"]

textProc1 = Isolate[0].values()
textOut = list(textProc1)[0]

scene5 = textOut

print(scene5)
#print(json.dumps(output, indent=2))
with open("F:/MemedHams/Scripts/Raw/" + str(Iteration).zfill(5) + "/5_diningroom.txt", "w") as f:
    with redirect_stdout(f):
        print(emoji_pattern.sub(r'', scene5))

time.sleep(10)

#Main AI workings
#Scene 6 - A fire!
output = llm(
    S6T,
    max_tokens=tokennum,
    stop=[],
    echo=False,
)

Isolate = output["choices"]

textProc1 = Isolate[0].values()
textOut = list(textProc1)[0]

scene6a = textOut

output = llm(
    """### Instruction:\n
    The prompt below is a question to answer, a task to complete, or a conversation to respond to; decide which and write an appropriate response. \n\n

    Stick strictly to the following format including special characters, don't add other formatting or generate anything outside of the context of the script:\n\n
    """ + char2 + """: [emotion] "speech" \n
    """ + char1 + """: [emotion] "speech" \n
    """ + char2 + """: [emotion] "speech" \n
    Ensure the emotion is within [] brackets \n\n

    Stick to one sentence per line. \n\n

    ### Prompt: \n
    Read the following:\n
    """ + scene6a + """\n\n
    
    Rewrite this script with the following tweaks: \n
    Keep references to """ + phenomena + """. \n
    extend the scene if it is too short\n
    Avoid Narration\n
    Ensure the only character names used at the start of the sentence are """ + char2 + """ and """ + char1 + """.\n
    Take out actions. \n
    Make sure the first name of the character saying the line is at the start of the line followed by a ':'. \n
    Ensure the output is still a coherent full conversation, take out repeat lines.\n\n

    ### Response: \n""",
    max_tokens=tokennum,
    stop=[],
    echo=False,
)

Isolate = output["choices"]

textProc1 = Isolate[0].values()
textOut = list(textProc1)[0]

scene6 = textOut

print(scene6)
#print(json.dumps(output, indent=2))
with open("F:/MemedHams/Scripts/Raw/" + str(Iteration).zfill(5) + "/6_fire.txt", "w") as f:
    with redirect_stdout(f):
        print(emoji_pattern.sub(r'', scene6))

time.sleep(10)

#Main AI workings
#Scene 7 - Goodbye
output = llm(
    S7T,
    max_tokens=tokennum,
    stop=[],
    echo=False,
)

Isolate = output["choices"]

textProc1 = Isolate[0].values()
textOut = list(textProc1)[0]

scene7a = textOut

output = llm(
    """### Instruction:\n
    The prompt below is a question to answer, a task to complete, or a conversation to respond to; decide which and write an appropriate response. \n\n

    Stick strictly to the following format including special characters, don't add other formatting or generate anything outside of the context of the script:\n\n
    """ + char1 + """: [emotion] "speech" \n
    """ + char2 + """: [emotion] "speech" \n
    """ + char1 + """: [emotion] "speech" \n
    Ensure the emotion is within [] brackets \n\n

    Stick to one sentence per line. \n\n

    ### Prompt: \n
    Read the following:\n
    """ + scene7a + """\n\n
    
    Rewrite this script with the following tweaks: \n
    extend the scene if it is too short\n
    Avoid Narration\n
    Ensure the only character names used at the start of the sentence are """ + char2 + """ and """ + char1 + """.\n
    Take out actions. \n
    Make sure the first name of the character saying the line is at the start of the line followed by a ':'. \n
    Ensure the output is still a coherent full conversation, take out repeat lines.\n
    Make sure the characters say their goodbyes.\n\n
        
    ### Response: \n""",
    max_tokens=tokennum,
    stop=[],
    echo=False,
)

Isolate = output["choices"]

textProc1 = Isolate[0].values()
textOut = list(textProc1)[0]

scene7 = textOut

print(scene7)
#print(json.dumps(output, indent=2))
with open("F:/MemedHams/Scripts/Raw/" + str(Iteration).zfill(5) + "/7_goodbye.txt", "w") as f:
    with redirect_stdout(f):
        print(emoji_pattern.sub(r'', scene7))

time.sleep(10)

Script = scene1 + "\n\n" + scene2 + "\n\n" + scene3 + "\n\n" + scene4 + "\n\n" + scene5 + "\n\n" + scene6 + "\n\n" + scene7

with open("F:/MemedHams/Scripts/Raw/" + str(Iteration).zfill(5) + ".txt", "w") as f:
    with redirect_stdout(f):
        print(emoji_pattern.sub(r'', Script))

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
            print(god.split(' ', 1)[0])
        print(phenomena)