import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

device = "cuda" # the device to load the model onto

model = AutoModelForCausalLM.from_pretrained("mistralai/Mistral-7B-Instruct-v0.2", torch_dtype=torch.bfloat16)
tokenizer = AutoTokenizer.from_pretrained("mistralai/Mistral-7B-Instruct-v0.2")


def generatescene(script):
    messages = [
    {"role": "user", "content": """Today we're writing an AI generated comedy web show.
     
     We have already generated the previous scenes, here is a reminder:
    """ + script + """
     
     Do not repeat any information from the this message.  

    Stick strictly to the following format including special characters, don't add other formatting or generate anything outside of the context of the script:  
    character: [emotion] "speech" 
    character: [emotion] "speech" 
    character: [emotion] "speech" 

    if you include narration make sure it's on its own line, not in brackets. 

    Ensure the emotion is within square brackets   """},
    {"role": "assistant", "content": "Of course, I will write this in character and won't break the formatting above. I will not include actions or narration in square brackets and on their own lines. "},
    {"role": "user", "content": """Continue writing a script for an AI generated tv show.   
        
    The next scene to generate is as follows; 
    Shit!
    Skinner notices their Lasagna is burnt. 
    mention burnt Lasagna   
        
    Skinner blames Satan for this happenning.
    Skinner is very disappointed and thinks of what to do next.  
    Make him think of fun scenarios.   
        
    Write the whole scene dialogue. Don't write actions, only the dialogue and emotion, skinner is allowed to curse.  
    In this scene the only character is Skinner. """}
    ]

    encodeds = tokenizer.apply_chat_template(messages, return_tensors="pt")

    model_inputs = encodeds.to(device)
    model.to(device)

    generated_ids = model.generate(model_inputs, max_new_tokens=700, do_sample=True)
    decoded = tokenizer.batch_decode(generated_ids)
    # print(decoded[0])

    last = script + "\n\n" + decoded[0].split("[/INST]")[-1]
    return last

messages = [
    {"role": "user", "content": """Today we're writing an AI generated comedy web show.
     
     Do not repeat any information from the this message.  

    Stick strictly to the following format including special characters, don't add other formatting or generate anything outside of the context of the script:  
    character: [emotion] "speech" 
    character: [emotion] "speech" 
    character: [emotion] "speech" 

    if you include narration make sure it's on its own line, not in brackets. 

    Ensure the emotion is within square brackets   """},
    {"role": "assistant", "content": "Of course, I will write this in character and won't break the formatting above. I will not include actions or narration in square brackets and on their own lines. "},
    {"role": "user", "content": """We're writing the script for an AI generated tv show.  
    The two characters are Seymour Skinner, a pricipal at Memefield High, and superintendent Chalmers, his boss. Skinner and Chalmers are their prefered names for each other.  
    Superintendent Chalmers just rang the doorbell to join Skinner for lunch and Skinner answered the door.  
    In the oven there's a delicious Lasagna , go into detail about this dish and the smell from the kitchen.   
        
    Write a script where Skinner greets Chalmers at the door.   
        
    Although dinner isn't quite done yet Skinner should offer Chalmers a drink.   

    Write the whole scene dialogue. Don't write actions, only the dialogue and emotion.  

    Somehow include Gundam as well in a comedic way. """}
]

encodeds = tokenizer.apply_chat_template(messages, return_tensors="pt")

model_inputs = encodeds.to(device)
model.to(device)

generated_ids = model.generate(model_inputs, max_new_tokens=700, do_sample=True)
decoded = tokenizer.batch_decode(generated_ids)
# print(decoded[0])

last = decoded[0].split("[/INST]")[-1]

print(generatescene(last))