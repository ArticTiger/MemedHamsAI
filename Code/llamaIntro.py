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

#picking random god
god = random.choice(godList)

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

#picking 2 random foods
food1 = random.choice(foodList)
food2 = random.choice(foodList)

#phenomena shenanigans
phenomenaFile = open("F:\MemedHams\Scripts\Code\PHENOMENA.txt", "r")
  
# reading the PHENOMENA file
data2 = phenomenaFile.read()
  
# replacing end splitting the text 
# when newline ('\n') is seen.
PhenomenaList = data2.split("\n")
phenomenaFile.close()

#picking a random phenomena
phenomena = random.choice(PhenomenaList)
#phenomena = "much better lunch than we’re having right now"

#Determining the latest generations
Paths = os.listdir("F:/MemedHams/Scripts/Intro/")
try:
    Paths.remove("desktop.ini")
except:
    print("whoops?")

def MAX(Paths):
        return (max(Paths))
path = (MAX(Paths))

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
    The prompt below is a question to answer, a task to complete, or a conversation to respond to; decide which and write an appropriate response. Do not repeat any information from the above Response.\n\n
    
    Stick strictly to the following format including special characters, don't add other formatting or generate anything outside of the context of the script:\n\n
    GlaDOS: [emotion] "speech" \n
    GlaDOS: [emotion] "speech" \n
    GlaDOS: [emotion] "speech" \n
    Ensure the emotion is within [] brackets \n\n

    ### Prompt: \n
    Write A short theme song for a tv show. Don't mention this. \n\n

    Start with 'doo doo doo doo doo' \n\n

    follow the following format:\n\n

    Skinner, with his crazy explanations,\n
    The superintendent's gonna need his medication!\n
    When he hears Skinner's lame exaggerations,\n
    There'll be trouble in town tonight!\n\n

    Keep it around 10 lines and mention Skinner and Chalmers' relationship and keep the rhyming scheme.
    
    ### Response: \n""",
    max_tokens=500,
    stop=[],
    echo=False,
)

Isolate = output["choices"]

textProc1 = Isolate[0].values()
textOut = list(textProc1)[0]


print(textOut)
#print(json.dumps(output, indent=2))
with open("F:/MemedHams/Scripts/Intro/" + str(Iteration).zfill(5) + ".txt", "w") as f:
    with redirect_stdout(f):
        print(emoji_pattern.sub(r'', textOut))