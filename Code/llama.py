import json
import argparse
import os
import random
import time
import re

#filter emoji out
emoji_pattern = re.compile("["
        u"\U0001F600-\U0001F64F"  # emoticons
        u"\U0001F300-\U0001F5FF"  # symbols & pictographs
        u"\U0001F680-\U0001F6FF"  # transport & map symbols
        u"\U0001F1E0-\U0001F1FF"  # flags (iOS)
                           "]+", flags=re.UNICODE)

#use print(emoji_pattern.sub(r'', variable))

#deity shenanigans
godFile = open("F:\MemedHams\Scripts\Code\gods.txt", "r")
  
# reading the gods file
data = godFile.read()

# replacing end splitting the text 
# when newline ('\n') is seen.
godList = data.split("\n")
godFile.close()

def choose_religion():
  religion = ['he', god]
  god =  random.choice(religion)

#Food shenanigans
foodFile = open("F:\MemedHams\Scripts\Code\FOOD.txt", "r")
  
# reading the FOOD file
data = foodFile.read()
  
# replacing end splitting the text 
# when newline ('\n') is seen.
foodList = data.split("\n")
foodFile.close()

#phenomena shenanigans
phenomenaFile = open("F:\MemedHams\Scripts\Code\PHENOMENA.txt", "r")
  
# reading the PHENOMENA file
data2 = phenomenaFile.read()
  
# replacing end splitting the text 
# when newline ('\n') is seen.
PhenomenaList = data2.split("\n")
phenomenaFile.close()

#picking 2 random foods
food1 = random.choice(foodList)
food2 = random.choice(foodList)

#picking random god
god = random.choice(godList)

#picking a random phenomena
phenomena = random.choice(PhenomenaList)

overrides = 1

if overrides == 1:
    food1 = 'Crumbs'
    food2 = 'a single pea'
    god = 'Mighty ORB'
    phenomena = 'The Orb of the Cosmos' 

#phenomena = "much better lunch than we’re having right now"

#Determining the latest generations
Paths = os.listdir("F:/MemedHams/Scripts/Raw/") + os.listdir("F:/MemedHams/Scripts/Approved/") + os.listdir("F:/MemedHams/Scripts/Finished/")
try:
    Paths.remove("desktop.ini")
except:
    print("whoops?")

def MAX(Paths):
        return (max(Paths))
path = (MAX(Paths))

try:
    path = path.replace("META_","")
except:
    print("No META_ at the start of the filename to filer :D")

#convert to integer and adding 1
Iteration = int(path.replace(".txt",""))+1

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
    """### Instruction:\n
    The prompt below is a question to answer, a task to complete, or a conversation to respond to; decide which and write an appropriate response.Do not repeat any information from the above Response.\n\n
    
    Stick strictly to the following format including special characters, don't add other formatting or generate anything outside of the context of the script:\n\n
    Skinner: [emotion] "speech" \n
    Chalmers: [emotion] "speech" \n
    Skinner: [emotion] "speech" \n
    Ensure the emotion is within [] brackets \n\n

    ### Prompt: \n
    We're writing the script for an AI generated tv show. \n
    The two characters are Seymour Skinner, a pricipal at Springfield High, and superintendent Chalmers, his boss. \n
    Superintendent Chalmers just ran the doorbell to join Skinner for lunch and Skinner answered the door. \n
    In the oven there's a delicious """ + food1 + """, go nto detail about this dish and the smell from the kitchen. \n\n
    
    Write a script where Skinner greets Chalmers at the door. \n\n
    
    Although dinner isn't quite done yet Skinner should offer Chalmers a drink. \n\n

    Write the whole scene dialogue. Don't write actions, only the dialogue and emotion. \n

    
    ### Response: \n""",
    max_tokens=500,
    stop=[],
    echo=False,
)

Isolate = output["choices"]

textProc1 = Isolate[0].values()
textOut = list(textProc1)[0]

scene1a = textOut

# time.sleep(10)

# output = llm(
#     """### Previous Response:\n
#     """ + scene1a + """\n\n
    
#     ### Instruction:\n
#     The prompt below is a question to answer, a task to complete, or a conversation to respond to; decide which and write an appropriate response.Do not repeat any information from the Previous Response. \n\n

#     Stick strictly to the following format including special characters, don't add other formatting or generate anything outside of the context of the script:\n\n
#     Skinner: [emotion] "speech" \n
#     Chalmers: [emotion] "speech" \n
#     Skinner: [emotion] "speech" \n
#     Ensure the emotion is within [] brackets \n\n

#     ### Prompt: \n

#     Continue greeting Chalmers. \n
#     ### Response: \n""",
#     max_tokens=500,
#     stop=[],
#     echo=False,
# )

# Isolate = output["choices"]

# textProc1 = Isolate[0].values()
# textOut = list(textProc1)[0]

# scene1b = textOut

#scene1c = scene1a + "\n\n" + scene1b

output = llm(
    """### Instruction:\n
    The prompt below is a question to answer, a task to complete, or a conversation to respond to; decide which and write an appropriate response. Stick to the format mentioned in the prompt.\n\n

    Stick strictly to the following format including special characters, don't add other formatting or generate anything outside of the context of the script:\n\n
    Skinner: [emotion] "speech" \n
    Chalmers: [emotion] "speech" \n
    Skinner: [emotion] "speech" \n
    Ensure the emotion is within [] brackets \n\n

    ### Prompt: \n
    Read the following:\n
    """ + scene1a + """\n\n
    
    Rewrite this script with the following tweaks: \n
    Add in small talk\n
    extend the scene if it is too short\n
    Avoid Narration\n
    Ensure the only character names used at the start of the sentence are Chalmers and Skinner.\n
    Take out actions. \n
    Make sure the first name of the character saying the line is at the start of the line followed by a ':'. \n
    Ensure the output is still a coherent full conversation, take out repeat lines.\n\n
        
    
    ### Response: \n""",
    max_tokens=500,
    stop=[],
    echo=False,
)

Isolate = output["choices"]

textProc1 = Isolate[0].values()
textOut = list(textProc1)[0]

scene1 = textOut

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
    """### Instruction:\n
    The prompt below is a question to answer, a task to complete, or a conversation to respond to; decide which and write an appropriate response. Do not repeat any information from the above Response. \n\n

    Stick strictly to the following format including special characters, don't add other formatting or generate anything outside of the context of the script:\n\n
    Skinner: [emotion] "speech" \n
    Skinner: [emotion] "speech" \n
    Skinner: [emotion] "speech" \n
    Ensure the emotion is within [] brackets \n\n

    ### Prompt: \n
    Continue writing a script for an AI generated tv show. \n\n
        
    The next scene to generate is as follows;\n
    Skinner notices their """ + food1 + """ is burnt.\n
    mention burnt """ + food1 + """ \n\n
    
    Skinner wonders why """ + god + """ has let this happen, or if it is purely his own fault. \n
    Skinner is very disappointed and thinks of what to do next. \n
    Make him think of fun scenarios. \n\n
    
    Write the whole scene dialogue. Don't write actions, only the dialogue and emotion. \n
    In this scene the only character is Skinner. \n
    ### Response: \n""",
    max_tokens=500,
    stop=[],
    echo=False,
)

Isolate = output["choices"]

textProc1 = Isolate[0].values()
textOut = list(textProc1)[0]

scene2a = textOut

# time.sleep(10)

# output = llm(
#     """### Previous Response:\n
#     """ + scene2a + """\n\n
    
#     ### Instruction:\n
#     The prompt below is a question to answer, a task to complete, or a conversation to respond to; decide which and write an appropriate response.Do not repeat any information from the Previous Response. \n\n

#     ### Prompt: \n

#     Continue escalating Skinner's melodrama, make Skinner curse.\n\n
    
#     In this scene the only character is Skinner. \n
#     ### Response: \n""",
#     max_tokens=500,
#     stop=[],
#     echo=False,
# )

# Isolate = output["choices"]

# textProc1 = Isolate[0].values()
# textOut = list(textProc1)[0]

# scene2b = textOut

# scene2c = scene2a + "\n\n" + scene2b

output = llm(
    """### Instruction:\n
    The prompt below is a question to answer, a task to complete, or a conversation to respond to; decide which and write an appropriate response. \n\n

    Stick strictly to the following format including special characters, don't add other formatting or generate anything outside of the context of the script:\n\n
    Skinner: [emotion] "speech" \n
    Skinner: [emotion] "speech" \n
    Skinner: [emotion] "speech" \n
    Ensure the emotion is within [] brackets \n\n

    ### Prompt: \n
    Read the following:\n
    """ + scene2a + """\n\n
    
    Rewrite this script with the following tweaks: \n
    Make sure Skinner mentions burning the food\n
    extend the scene if it is too short\n
    Avoid Narration\n
    Ensure the only character name used at the start of the sentence is Skinner.\n
    Take out actions. \n
    Make sure the first name of the character saying the line is at the start of the line followed by a ':'. \n
    Ensure the output is still a coherent full conversation, take out repeat lines.\n\n
     
    ### Response: \n""",
    max_tokens=700,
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
    """### Instruction:\n
    The prompt below is a question to answer, a task to complete, or a conversation to respond to; decide which and write an appropriate response. Do not repeat any information from the above Response. \n\n

    Stick strictly to the following format including special characters, don't add other formatting or generate anything outside of the context of the script:\n\n
    Skinner: [emotion] "speech" \n
    Skinner: [emotion] "speech" \n
    Skinner: [emotion] "speech" \n
    Ensure the emotion is within [] brackets \n\n

    ### Prompt: \n
    Continue writing a script for an AI generated tv show. do not repeat the above. \n\n
    
    The next scene to generate is as follows;\n
    Looking out the window, Skinner finds the inspiration to replace the burnt """ + food1 + """.\n\n
    
    While looking outside Skinner notices """ + food2 + """ outside the window, which he believes will be a great substitute for the burnt """ + food1 + """. \n
    He talks about climbing out the window to obtain this replacement. \n
    Skinner ponders how to prepare this substitute. \n
    He should relish in thinking of this plan but will need some luck to pull it off. \n

    Skinner talks to himself. \n
    Be sure to mention both dishes by name.\n\n
    
    Write the whole scene dialogue. Don't write actions, only the dialogue and emotion. \n
    
    In this scene the only character is Skinner. \n
    ### Response: \n""",
    max_tokens=500,
    stop=[],
    echo=False,
)

Isolate = output["choices"]

textProc1 = Isolate[0].values()
textOut = list(textProc1)[0]

scene3a = textOut

# time.sleep(10)

# output = llm(
#     """### Previous Response:\n
#     """ + scene3a + """\n\n
    
#     ### Instruction:\n
#     The prompt below is a question to answer, a task to complete, or a conversation to respond to; decide which and write an appropriate response.Do not repeat any information from the Previous Response. \n\n

#     ### Prompt: \n

#     Continue going into detail about the above.\n\n
    
#     In this scene the only character is Skinner. \n
#     ### Response: \n""",
#     max_tokens=500,
#     stop=[],
#     echo=False,
# )

# Isolate = output["choices"]

# textProc1 = Isolate[0].values()
# textOut = list(textProc1)[0]

# scene3b = textOut

# scene3c = scene3a + "\n\n" + scene3b

output = llm(
    """### Instruction:\n
    The prompt below is a question to answer, a task to complete, or a conversation to respond to; decide which and write an appropriate response. \n\n

    Stick strictly to the following format including special characters, don't add other formatting or generate anything outside of the context of the script:\n\n
    Skinner: [emotion] "speech" \n
    Skinner: [emotion] "speech" \n
    Skinner: [emotion] "speech" \n
    Ensure the emotion is within [] brackets \n\n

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
    max_tokens=700,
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
    """### Instruction:\n
    The prompt below is a question to answer, a task to complete, or a conversation to respond to; decide which and write an appropriate response. Do not repeat any information from the above Response. \n\n

    Stick strictly to the following format including special characters, don't add other formatting or generate anything outside of the context of the script:\n\n
    Chalmers: [emotion] "speech" \n
    Skinner: [emotion] "speech" \n
    Chalmers: [emotion] "speech" \n
    Ensure the emotion is within [] brackets \n\n

    ### Prompt: \n
    Continue writing a script for an AI generated tv show. do not repeat the above. \n\n
    
    The next scene to generate is as follows;\n
    Chalmers just walked into the kitchen and noticed the smoke, he should comment on this \n\n
     
    Skinner tries to convince Chalmers he is just making a steamed version of """ + food1 + """ and that the smoke we're seeing is actually just steam.\n\n
    
    Chalmers is used to Skinner's tall tales, and questions it, as this is obviously smoke, not steam. \n\n
    
    Write the whole scene dialogue. Don't write actions, only the dialogue and emotion. \n
    
    In this scene there is both Skinner and Chalmers talking. \n
    ### Response: \n""",
    max_tokens=500,
    stop=[],
    echo=False,
)

Isolate = output["choices"]

textProc1 = Isolate[0].values()
textOut = list(textProc1)[0]

scene4a = textOut

# time.sleep(10)

# output = llm(
#     """### Previous Response:\n
#     """ + scene4a + """\n\n
    
#     ### Instruction:\n
#     The prompt below is a question to answer, a task to complete, or a conversation to respond to; decide which and write an appropriate response.Do not repeat any information from the Previous Response. \n\n

#     ### Prompt: \n

#     Skinner continues to insist it's just steam \n\n
    
#     In this scene there is both Skinner and Chalmers talking. \n
#     ### Response: \n""",
#     max_tokens=500,
#     stop=[],
#     echo=False,
# )

# Isolate = output["choices"]

# textProc1 = Isolate[0].values()
# textOut = list(textProc1)[0]

# scene4b = textOut

# scene4c = scene4a + "\n\n" + scene4b

output = llm(
    """### Instruction:\n
    The prompt below is a question to answer, a task to complete, or a conversation to respond to; decide which and write an appropriate response. \n\n

    Stick strictly to the following format including special characters, don't add other formatting or generate anything outside of the context of the script:\n\n
    Chalmers: [emotion] "speech" \n
    Skinner: [emotion] "speech" \n
    Chalmers: [emotion] "speech" \n
    Ensure the emotion is within [] brackets \n\n

    ### Prompt: \n
    Read the following:\n
    """ + scene4a + """\n\n
    
    Rewrite this script with the following tweaks: \n
    Make sure Chalmers notices the smoke first. \n
    Rewrite this script with the following tweaks: \n
    extend the scene if it is too short\n
    Avoid Narration\n
    Ensure the only character names used at the start of the sentence are Chalmers and Skinner.\n
    Take out actions. \n
    Make sure the first name of the character saying the line is at the start of the line followed by a ':'. \n
    Ensure the output is still a coherent full conversation, take out repeat lines.\n\n

    ### Response: \n""",
    max_tokens=700,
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
    """### Instruction:\n
    The prompt below is a question to answer, a task to complete, or a conversation to respond to; decide which and write an appropriate response. Do not repeat any information from the above Response. \n\n

    Stick strictly to the following format including special characters, don't add other formatting or generate anything outside of the context of the script:\n\n
    Chalmers: [emotion] "speech" \n
    Skinner: [emotion] "speech" \n
    Chalmers: [emotion] "speech" \n
    Ensure the emotion is within [] brackets \n\n

    ### Prompt: \n
    Continue writing a script for an AI generated tv show. do not repeat the above. \n\n
    
    The next scene to generate is as follows;\n
    Moving back to the dining room, skinner served dinner.\n\n

    Chalmers immediately notices this is not the steamed """ + food1 + """ he was promised but instead, he was served """ + food2 + """ and comments on it.\n
    Make him enquire as to why this is.\n\n
    
    Skinner advises Chalmers this is in fact """ + food2 + """ which is known as  """ + food1 + """ in a regional dialect. \n\n

    Chalmers still does not believe Skinner.\n\n
    
    Write the whole scene dialogue. Don't write actions, only the dialogue and emotion. \n
    It is essential there is at least 5 lines of dialogue.\n

    In this scene there is both Skinner and Chalmers talking. \n
    ### Response: \n""",
    max_tokens=500,
    stop=[],
    echo=False,
)

Isolate = output["choices"]

textProc1 = Isolate[0].values()
textOut = list(textProc1)[0]

scene5a = textOut

# time.sleep(10)

# output = llm(
#     """### Previous Response:\n
#     """ + scene5a + """\n\n
    
#     ### Instruction:\n
#     The prompt below is a question to answer, a task to complete, or a conversation to respond to; decide which and write an appropriate response.Do not repeat any information from the Previous Response. \n\n

#     ### Prompt: \n

#     Chalmers continues inquiring why this is the wrong meal. \n\n
    
#     In this scene there is both Skinner and Chalmers talking. \n
#     ### Response: \n""",
#     max_tokens=500,
#     stop=[],
#     echo=False,
# )

# Isolate = output["choices"]

# textProc1 = Isolate[0].values()
# textOut = list(textProc1)[0]

# scene5b = textOut

# scene5c = scene5a + "\n\n" + scene5b

output = llm(
    """### Instruction:\n
    The prompt below is a question to answer, a task to complete, or a conversation to respond to; decide which and write an appropriate response. \n\n

    Stick strictly to the following format including special characters, don't add other formatting or generate anything outside of the context of the script:\n\n
    Chalmers: [emotion] "speech" \n
    Skinner: [emotion] "speech" \n
    Chalmers: [emotion] "speech" \n
    Ensure the emotion is within [] brackets \n\n

    ### Prompt: \n
    Read the following:\n
    """ + scene5a + """\n\n
    
    Rewrite this script with the following tweaks: \n
    Chalmers should be the first person to notice the meal is wrong. \n
    Rewrite this script with the following tweaks: \n
    extend the scene if it is too short\n
    Avoid Narration\n
    Ensure the only character names used at the start of the sentence are Chalmers and Skinner.\n
    Take out actions. \n
    Make sure the first name of the character saying the line is at the start of the line followed by a ':'. \n
    Ensure the output is still a coherent full conversation, take out repeat lines.\n\n
        
    ### Response: \n""",
    max_tokens=700,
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
    """### Instruction:\n
    The prompt below is a question to answer, a task to complete, or a conversation to respond to; decide which and write an appropriate response. Do not repeat any information from the above Response. \n\n

    Stick strictly to the following format including special characters, don't add other formatting or generate anything outside of the context of the script:\n\n
    Chalmers: [emotion] "speech" \n
    Skinner: [emotion] "speech" \n
    Chalmers: [emotion] "speech" \n
    Ensure the emotion is within [] brackets \n\n

    ### Prompt: \n
    Continue writing a script for an AI generated tv show. do not repeat the above. \n\n
    
    The next scene to generate is as follows;\n
    Chalmers notices a fire in the kitchen and comments on this. he is the first one to talk and points out the fire. \n\n

    Trying to save face, Skinner attempts to convince Chalmers it's simply a(n) """ + phenomena + """. \n\n

    Chalmers still does not believe Skinner and asks to see, which Skinner rejects, as it's not safe.\n\n
    
    Write the whole scene dialogue. Don't write actions, only the dialogue and emotion. \n
    It is essential there is at least 5 lines of dialogue.\n

    In this scene there is both Skinner and Chalmers talking. \n
    ### Response: \n""",
    max_tokens=500,
    stop=[],
    echo=False,
)

Isolate = output["choices"]

textProc1 = Isolate[0].values()
textOut = list(textProc1)[0]

scene6a = textOut

# time.sleep(10)

# output = llm(
#     """### Previous Response:\n
#     """ + scene6a + """\n\n
    
#     ### Instruction:\n
#     The prompt below is a question to answer, a task to complete, or a conversation to respond to; decide which and write an appropriate response.Do not repeat any information from the Previous Response. \n\n

#     ### Prompt: \n

#     Skinner continues denying the fire and will not let Chalmers see. \n\n
    
#     In this scene there is both Skinner and Chalmers talking. \n
#     ### Response: \n""",
#     max_tokens=500,
#     stop=[],
#     echo=False,
# )

# Isolate = output["choices"]

# textProc1 = Isolate[0].values()
# textOut = list(textProc1)[0]

# scene6b = textOut

# scene6c = scene6a + "\n\n" + scene6b

output = llm(
    """### Instruction:\n
    The prompt below is a question to answer, a task to complete, or a conversation to respond to; decide which and write an appropriate response. \n\n

    Stick strictly to the following format including special characters, don't add other formatting or generate anything outside of the context of the script:\n\n
    Chalmers: [emotion] "speech" \n
    Skinner: [emotion] "speech" \n
    Chalmers: [emotion] "speech" \n
    Ensure the emotion is within [] brackets \n\n

    ### Prompt: \n
    Read the following:\n
    """ + scene6a + """\n\n
    
    Rewrite this script with the following tweaks: \n
    Chalmers notices the fire first. \n
    Keep references to """ + phenomena + """. \n
    Rewrite this script with the following tweaks: \n
    extend the scene if it is too short\n
    Avoid Narration\n
    Ensure the only character names used at the start of the sentence are Chalmers and Skinner.\n
    Take out actions. \n
    Make sure the first name of the character saying the line is at the start of the line followed by a ':'. \n
    Ensure the output is still a coherent full conversation, take out repeat lines.\n\n

    ### Response: \n""",
    max_tokens=700,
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
    """### Instruction:\n
    The prompt below is a question to answer, a task to complete, or a conversation to respond to; decide which and write an appropriate response. Do not repeat any information from the above Response. \n\n

    Stick strictly to the following format including special characters, don't add other formatting or generate anything outside of the context of the script:\n\n
    Skinner: [emotion] "speech" \n
    Chalmers: [emotion] "speech" \n
    Skinner: [emotion] "speech" \n
    Ensure the emotion is within [] brackets \n\n

    ### Prompt: \n
    Continue writing a script for an AI generated tv show. do not repeat the above. \n\n
    
    The next scene to generate is as follows;\n
    Lunch has concluded. Chalmers and Skinner are now outside. Chalmers feels like Skinner cooked a mean """ + food1 + """. \n\n

    Chalmers still notices the house burning but Skinner keeps pretending its """ + phenomena + """. \n\n

    Chalmers, still doubting this, says his goodbyes to Skinner as he is going home.\n\n

    End with goodbyes\n\n
    
    Write the whole scene dialogue. Don't write actions, only the dialogue and emotion. \n
    It is essential there is at least 5 lines of dialogue.\n

    In this scene there is both Skinner and Chalmers talking. \n
    ### Response: \n""",
    max_tokens=500,
    stop=[],
    echo=False,
)

Isolate = output["choices"]

textProc1 = Isolate[0].values()
textOut = list(textProc1)[0]

scene7a = textOut

# time.sleep(10)

# output = llm(
#     """### Previous Response:\n
#     """ + scene7a + """\n\n
    
#     ### Instruction:\n
#     The prompt below is a question to answer, a task to complete, or a conversation to respond to; decide which and write an appropriate response.Do not repeat any information from the Previous Response. \n\n

#     ### Prompt: \n

#     Continue the conversation, and end on goodbye. \n\n
    
#     In this scene there is both Skinner and Chalmers talking. \n
#     ### Response: \n""",
#     max_tokens=500,
#     stop=[],
#     echo=False,
# )

# Isolate = output["choices"]

# textProc1 = Isolate[0].values()
# textOut = list(textProc1)[0]

# scene7b = textOut

# scene7c = scene7a + "\n\n" + scene7b

output = llm(
    """### Instruction:\n
    The prompt below is a question to answer, a task to complete, or a conversation to respond to; decide which and write an appropriate response. \n\n

    Stick strictly to the following format including special characters, don't add other formatting or generate anything outside of the context of the script:\n\n
    Skinner: [emotion] "speech" \n
    Chalmers: [emotion] "speech" \n
    Skinner: [emotion] "speech" \n
    Ensure the emotion is within [] brackets \n\n

    ### Prompt: \n
    Read the following:\n
    """ + scene7a + """\n\n
    
    Rewrite this script with the following tweaks: \n
    extend the scene if it is too short\n
    Avoid Narration\n
    Ensure the only character names used at the start of the sentence are Chalmers and Skinner.\n
    Take out actions. \n
    Make sure the first name of the character saying the line is at the start of the line followed by a ':'. \n
    Ensure the output is still a coherent full conversation, take out repeat lines.\n
    Make sure the characters say their goodbyes.\n\n
        
    ### Response: \n""",
    max_tokens=700,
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