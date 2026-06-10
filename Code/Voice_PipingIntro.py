import subprocess
import random
import os
import sys
import glob
import wave
import re

episode = sys.argv[1]
path = 'F:/MemedHams/Scripts/Intro/'
clip = 1


chapter = episode + '.txt'

tfile = episode + '.txt'

print(chapter)



with open(path + tfile) as file:
    for line in file:
        line = line.rstrip()
        
        print(line)

        #get rid of speech
        line = line.replace('"','')
        word = 'speech'
        lowline = line.lower()

        if word in lowline:
            words = len(lowline.split())
            if words > 5:
                lowline = lowline.replace(word,'')
            else:
                line = ""

        #get rid of action lines
        try:
            quote = lowline.split(':',1)[1]
        except:
            quote = lowline.split(':',1)[0]

        if line != "":

            #set character variable
            character = 'GlaDOS'

            #get rid of other names/characters
            # if character != "Skinner":
            #     if character != "Chalmers":
            #         if chapter == "1_Door" or "2_Kitchen" or "3_OutWindow":
            #             character = "Skinner"
            #             quote = "[in a higher pitched voice] " + quote
            #         else:
            #             character = "Chalmers"
            #             quote = "[in a higher pitched voice] " + quote
            
            #replace wrong characters
            quote = quote.replace('(','[')
            quote = quote.replace(')',']')
            quote = quote.replace('<','[')
            quote = quote.replace('>',']')
            quote = quote.replace('[[','[')
            quote = quote.replace(']]',']')
            quote = quote.strip()

            # filtering [emotion] out at the end of a line
            if quote[len(quote)-1] == "]":
                quote = re.sub('\](.*?)\[', "", quote[::-1], 1);
                quote = quote[::-1]

            quote = "[robotic] " + quote
            
            voicepath = "F:\\MemedHams\\Audio\\Intro\\" + episode + '\\' + episode + str(clip).zfill(3) + '\\'
            print(voicepath)

            process = subprocess.Popen(
                'conda run -n tortoise-tts "F:/MemedHams/Tools/tortoise-tts/voice.bat" "' + quote + '" ' + character + ' ' + 'Intro' + ' '  + episode + '\\'  + episode + str(clip).zfill(3) + ' conda deactivate', stdout=subprocess.PIPE
            )
            output, error = process.communicate()

            print(voicepath + character + "_0_1.wav")

            from pydub import AudioSegment

            sound1 = AudioSegment.from_wav(voicepath + character + "_0_1.wav")
            sound2 = AudioSegment.from_wav("F:/MemedHams/Audio/Extra Assets/blank.wav")

            try:
                os.mkdir("F:/MemedHams/Audio/finished Audio/" + 'Intro' + '/')
            except:
                print("folder exists")

            try:
                os.mkdir("F:/MemedHams/Audio/finished Audio/" + 'Intro' + '/' + episode + '/')
            except:
                print("folder exists")
            expfile = "F:/MemedHams/Audio/finished Audio/" + 'Intro' + '/' + episode + '/' + episode + str(clip).zfill(3) + ".wav"
            combined_sounds = sound1 + sound2
            combined_sounds.export(expfile, format="wav")

            clip += 1

voicepath = "F:\\MemedHams\\Audio\\Intro\\" + episode + '\\' + episode + str(clip).zfill(3) + '\\'
print(voicepath)

character = 'Chalmers'
quote = '[angry loud shouting] SEEEYYMOOOUUUR!'

process = subprocess.Popen(
    'conda run -n tortoise-tts "F:/MemedHams/Tools/tortoise-tts/voice.bat" "' + quote + '" ' + character + ' ' + 'Intro' + ' '  + episode + '\\' + episode + str(clip).zfill(3) + ' conda deactivate', stdout=subprocess.PIPE
)
output, error = process.communicate()

print(voicepath + character + "_0_1.wav")

from pydub import AudioSegment

sound1 = AudioSegment.from_wav(voicepath + character + "_0_1.wav")
sound2 = AudioSegment.from_wav("F:/MemedHams/Audio/Extra Assets/blank.wav")

try:
    os.mkdir("F:/MemedHams/Audio/finished Audio/" + 'Intro' + '/')
except:
    print("folder exists")

try:
    os.mkdir("F:/MemedHams/Audio/finished Audio/" + 'Intro' + '/' + episode + '/')
except:
    print("folder exists")
expfile = "F:/MemedHams/Audio/finished Audio/" + 'Intro' + '/' + episode + '/' + episode + str(clip).zfill(3) + ".wav"
combined_sounds = sound1 + sound2
combined_sounds.export(expfile, format="wav")
clip = 1




print("All done :) ")
