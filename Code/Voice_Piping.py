import subprocess
import random
import os
import sys
import glob
import wave
import re
from contextlib import redirect_stdout
from pydub import AudioSegment


episode = sys.argv[1]
path = 'F:/MemedHams/Scripts/Approved/' + episode + '/'
clip = 1
repeat = []

frompath = 'F:/MemedHams/Scripts/Approved/'
metapath = 'F:/MemedHams/Episodes/upcoming/'

startdir = 'F:/MemedHams/Scripts/Code/Llama/'

voicedir = 'F:/MemedHams/Tools/tortoise-tts/tortoise/voices/'


renderdir = 'C:/Users/adorg/Documents/Unreal Projects/MemedHams/Saved/'

SynList = [
    'Seymour Skinner',
    'Principal Skinner',
    'Seymour',
    'Skinner',
    'Superintendent Chalmers',
    'Gary Chalmers',
    'Chalmers',
    'Superintendent',
    'Sonic The Hedgehog',
    'Sonic',
    'Shadow the Hedgehog',
    'Shadow',
    'Yugi Mutou',
    'Yugi Muto',
    'Yugi',
    'Master Chief',
    'Mister Chief',
    'Chief',
    'TinyWizard',
    'Tiny Wizard'
]

sfx = {
    '[doorbell]': 'dingdong.WAV',
    '[doorbell rings]': 'dingdong.WAV',
    '[audience gasp]': 'gasp.wav',
    '[gun cocking]': 'cocking.wav',
    '[gunshot]': 'PISTOL.wav',
    '[explosion]': 'explosion.wav',
    '[alert]': 'gearalert.wav',
    '[tada]': 'ta-da.wav',
    '[boing]': 'boing.wav',
    '[BOING]': 'boing.wav'
}

fail = 0
characters = {}
characters.clear()

#set the right folder depending on version of the script and change working directory
if 'S_' in episode:
    version = episode.rsplit('_', 1)[0]
    # version = Cversion.split('_', 1)[1]
else:
    version = 'MemedHams'

os.chdir(startdir + version + '/')

print(os.getcwd())

#adjust characters
# if version != 'MemedHams':
#     with open('characters.txt', 'r') as file:
#         # Read all the lines of the file into a list
#         chars = file.readlines()
#         chars = [s.strip('\n') for s in chars]
#         char1 = chars[0].strip()
#         char2 = chars[1].strip()

#         print ("characters are:")
#         print(chars)
# else:
#     chars = ['Skinner', 'Chalmers']
#     print('Chommers and Skinman')

chars = os.listdir(voicedir)
print(chars)
chapters = [ f.name for f in os.scandir(path) if glob.glob('*.txt') ]


print(chapters)

# for txfile in chapters:
#     #open file to load lines
#     sf = open(path + txfile, 'r')
#     elines = sf.readlines()
#     sf.close()

#     #open file to save to
#     sf2 = open(path + txfile, 'w')
#     for sline in elines:
#         sline = sline.replace(char1 + ":", "\n" + char1 + ":")
#         sline = sline.replace(char2 + ":", "\n" + char2 + ":")
#         sline = sline.replace("Mr.", "mister")
#         sline = sline.replace("Mrs.", "missus")
#         sline = sline.replace("Dr.", "doctor")
#         sf2.write(sline)
#     sf2.close

# chapters = []
# chapters = [ f.name for f in os.scandir(path) if glob.glob('*.txt') ]

for tfile in chapters:
    chapter = tfile.split('.',1)[0]
    print(chapter)
    repeat.clear()
    with open(path + tfile) as file:
        for line in file:
            combined_sounds = AudioSegment.from_wav("F:/MemedHams/Audio/Extra Assets/shortblank.wav")
            line = line.rstrip()
            
            print(line)

            #get rid of speech
            line = line.replace('"','')
            wordlist = ['speech', 'speech', 'cauliflower vapors']
            word = random.choice(wordlist)
            lowline = line.lower()

            if word in lowline:
                words = len(lowline.split())
                if words > 5:
                    lowline = lowline.replace(word,'')
                else:
                    line = ""

            #replace words which cause a pause due to a period
            try:
                line = line.replace("Mr.", "mister")
            except:
                print("no mr. found")

            try:
                line = line.replace("Mrs.", "missus")
            except:
                print("no mrs. found")

            if line not in repeat:
                #repeat line deletion    

                if line != "":
                    
                    #set character variable
                    try:
                        quote = line.split(':',1)[1]
                        quote = quote.strip()
                        character = line.split(':',1)[0]
                        character = character.strip()
                        character = character.title()
                        print(lowline)

                        for syn in SynList:
                            if quote.startswith(syn.casefold()):
                                # for voice in chars:
                                #     if voice.casefold() in syn.casefold():
                                character = syn
                                quote = quote.replace(syn,'')
                                break

                        
                        try:
                            character = characters[character.title()]
                        except:
                            for name in chars:
                                if name in character.title():
                                    if character not in characters:
                                        characters[character.title()] = name
                                    character = name
                                    print(character)
                                    
                                    break

                                else:
                                    fail = fail+1
                            if fail >= len(chars):
                                sname = random.choice(chars)
                                characters[character.title()] = sname
                                print('character ' + character.title() + ' will be voiced by ' + sname)
                                character = sname
                        fail = 0
                        print(characters)


                        print(character)

                        # try:
                        #     character = characters[character.title()]
                        # except:
                        #     sname = random.choice(chars)
                        #     characters[character.title()] = sname
                        #     print('backup method: character ' + character.title() + ' will be voiced by ' + sname)
                        #     character = sname

                        # #sanitise character
                        # character = character.strip(' ')
                        # if character[0] == "[":
                        #     character = character.strip(' [')
                        # else:
                        #     print('Does not start with [ so no sanitising required!')
                        # try:
                        #     character = character.replace("Seymour ","")
                        # except:
                        #     print("No Seymour in " + character)
                        # try:
                        #     character = character.replace("Superintendent ","")
                        # except:
                        #     print("No Superintendant in " + character)
                        # try:
                        #     character = character.replace("[ ","")
                        # except:
                        #     print("No [ in " + character)
                        # try:
                        #     emotion = character.split('[',1)[1]
                        #     quote = '[' + emotion + ' ' + quote
                        #     character = character.split('[',1)[0]
                        # except:
                        #     print('no emotion before the colon')
                        # character = character.strip()
                        # print("currently " + character)
                    except:
                        print('narrator time')
                        quote = lowline
                        quote = quote.strip()
                        character = 'GLaDOS'
                        if quote not in sfx:
                            quote = quote.replace('</s>','')
                            quote = quote.replace('(','')
                            quote = quote.replace(')','')
                            quote = quote.replace('<','')
                            quote = quote.replace('>','')
                            quote = quote.replace('[[','')
                            quote = quote.replace(']]','')
                            quote = quote.replace('\\n','')
                            quote = "[calm and calculated] " + quote
                    
                    

                    # repeat.append(line)

                    #get rid of other names/characters
                    # randchars =  ['Satan', 'Cube']
                    # if character in randchars:
                    #     character = 'random'
                    #     quote = "[calm and calculated] " + quote
                    # else:
                    #     if character == 'narrator':
                    #         character = 'GLaDOS'
                    #         quote = "[calm and calculated] " + quote
                    #     elif character not in chars:
                    #         print(f'Didnt find {character} in chars list:')
                    #         print(chars)
                    #         if chapter == "1_Door" or "2_Kitchen" or "3_OutWindow":
                    #             character = char4
                    #             quote = "[in a higher pitched voice] " + quote
                    #         else:
                    #             character = char4
                    #             quote = "[in a higher pitched voice] " + quote
                    # print(character)

                    # if character == 'Satan':
                    #     character = 'random'
                    #     quote = "[calm and calculated] " + quote
                    # else:
                    #     if character == 'narrator':
                    #         character = 'GLaDOS'
                    #         quote = "[calm and calculated] " + quote
                    #     else:
                    #         if character != char1:
                    #             if character != char2:
                    #                 if chapter == "1_Door" or "2_Kitchen" or "3_OutWindow":
                    #                     character = char1
                    #                     quote = "[in a higher pitched voice] " + quote
                    #                 else:
                    #                     character = char2
                    #                     quote = "[in a higher pitched voice] " + quote
                    
                    #replace wrong characters
                    if quote not in sfx:
                        quote = quote.replace('</s>','')
                        quote = quote.replace('(','[')
                        quote = quote.replace(')',']')
                        quote = quote.replace('<','[')
                        quote = quote.replace('>',']')
                        quote = quote.replace('[[','[')
                        quote = quote.replace(']]',']')
                        quote = quote.replace('\\n','')
                        quote = quote.strip()
                        print(quote)

                        try:
                            if quote and quote[-1] == "]" and len(quote) > 15:
                                new = ""
                                old = ['[',']']
                                maxreplace = 1
                                quote = new.join(quote.rsplit(str(old[0]), maxreplace))
                                quote = new.join(quote.rsplit(str(old[1]), maxreplace))
                                # quote = character + ' ' + quote

                            if quote and quote[len(quote)-1] == "]":
                                quote = re.sub('\](.*?)\[', "", quote[::-1], 1);
                                quote = quote[::-1]
                        except:
                            print('catching index out of range errors')
                            if quote and quote[len(quote)] == "]" and len(quote) > 15:
                                new = ""
                                old = ['[',']']
                                maxreplace = 1
                                quote = new.join(quote.rsplit(str(old[0]), maxreplace))
                                quote = new.join(quote.rsplit(str(old[1]), maxreplace))

                            if quote and quote[len(quote)] == "]":
                                quote = re.sub('\](.*?)\[', "", quote[::-1], 15);
                                quote = quote[::-1]
                    
                        try:
                            if quote and quote[len(quote)-1] == "[" and len(quote) > 15:
                                new = ""
                                old = ['[',']']
                                maxreplace = 1
                                quote = new.join(quote.rsplit(str(old[0]), maxreplace))
                                quote = new.join(quote.rsplit(str(old[1]), maxreplace))

                            if quote and quote[len(quote)-1] == "[":
                                quote = re.sub('\](.*?)\[', "", quote[::-1], 1);
                                quote = quote[::-1]
                        except:
                            print('catching index out of range errors')
                            if quote and quote[len(quote)] == "[" and len(quote) > 15:
                                new = ""
                                old = ['[',']']
                                maxreplace = 1
                                quote = new.join(quote.rsplit(str(old[0]), maxreplace))
                                quote = new.join(quote.rsplit(str(old[1]), maxreplace))

                            if quote and quote[len(quote)] == "[":
                                quote = re.sub('\](.*?)\[', "", quote[::-1], 1);
                                quote = quote[::-1]
                    
                    # if multilinequote[-1] == '':
                    #     del multilinequote[-1]
                    # else:
                    #     print("Not empty!")
                    skip = 0
                    for sound in sfx.keys():
                        if sound == quote:
                            combined_sounds = AudioSegment.from_wav("F:/MemedHams/Audio/Extra Assets/"+sfx[sound])
                            skip = 1

                    if skip == 0:
                        multilinequote = quote.split('.')
                        for qline in multilinequote:
                            fail = 0

                            if len(qline) > 4:
                                for sound in sfx.keys():
                                    if sound in qline:
                                        soundcount = 0
                                        sfxquote = qline.split(sound)
                                        for sfxline in sfxquote:
                                            if sfxline not in repeat:
                                                repeat.append(sfxline)
                                                print('found ' + sound + ' SFX!')
                                                voicepath = "F:\\MemedHams\\Audio\\" + episode + '\\' + chapter + '\\' + chapter + str(clip).zfill(3) + '\\'
                                                print(voicepath)

                                                try:
                                                    process = subprocess.Popen(
                                                        'conda run -n Ham "F:/MemedHams/Tools/tortoise-tts/voice.bat" "' + sfxline + '" "' + character + '" ' + episode + ' ' + chapter + '/' + chapter + str(clip).zfill(3) + ' conda deactivate', stdout=subprocess.PIPE
                                                    )
                                                    output, error = process.communicate()

                                                    print(voicepath + character + "_0_1.wav")

                                                    sound1 = AudioSegment.from_wav(voicepath + character + "_0.wav")
                                                    if len(sfxquote) > soundcount:
                                                        sound2 = AudioSegment.from_wav("F:/MemedHams/Audio/Extra Assets/"+sfx[sound])
                                                    else:
                                                        sfxline = sfxline + ". "
                                                        sound2 = AudioSegment.from_wav("F:/MemedHams/Audio/Extra Assets/shortblank.wav")

                                                    extsound = sound1 + sound2
                                                    soundcount = soundcount + 1
                                                    combined_sounds = combined_sounds + extsound
                                                except:
                                                    combined_sounds = AudioSegment.from_wav("F:/MemedHams/Audio/Extra Assets/shortblank.wav")


                                            else:
                                                print('repeat line')
                                    else:
                                        fail = fail+1
                                        print('no ' + sound + ' SFX')
                                        
                        
                                if fail >= len(sfx.keys()):
                                    if qline not in repeat:
                                        repeat.append(qline)
                                        qline = qline + ". "
                                        voicepath = "F:\\MemedHams\\Audio\\" + episode + '\\' + chapter + '\\' + chapter + str(clip).zfill(3) + '\\'
                                        print(voicepath)

                                        try:
                                            process = subprocess.Popen(
                                                'conda run -n Ham "F:/MemedHams/Tools/tortoise-tts/voice.bat" "' + qline + '" "' + character + '" ' + episode + ' ' + chapter + '/' + chapter + str(clip).zfill(3) + ' conda deactivate', stdout=subprocess.PIPE
                                            )
                                            output, error = process.communicate()

                                            print(voicepath + character + "_0_1.wav")

                                            

                                            sound1 = AudioSegment.from_wav(voicepath + character + "_0.wav")
                                            sound2 = AudioSegment.from_wav("F:/MemedHams/Audio/Extra Assets/shortblank.wav")
                                            extsound = sound1 + sound2

                                            combined_sounds = combined_sounds + extsound
                                        except:
                                            combined_sounds = AudioSegment.from_wav("F:/MemedHams/Audio/Extra Assets/shortblank.wav")
                                    else:
                                        print('repeat line')
                            else:
                                print('short line ignored')
                                
                        # else:
                        #     print('line ignored because it was only an [emotion]')
                    else:
                        print('Blank line ignored')
                    

            

            else:
                print(f'{line} was already found, skipped')
                
            try:
                os.mkdir("F:/MemedHams/Audio/finished Audio/" + episode + '/')
            except:
                print("folder exists")

            try:
                os.mkdir("F:/MemedHams/Audio/finished Audio/" + episode + '/' + chapter + '/')
            except:
                print("folder exists")
                
            capsound = AudioSegment.from_wav("F:/MemedHams/Audio/Extra Assets/shortblank.wav")
            
            try:
                combined_sounds = combined_sounds + capsound
                expfile = "F:/MemedHams/Audio/finished Audio/" + episode + '/' + chapter + '/' + chapter + str(clip).zfill(3) + ".wav"
                combined_sounds.export(expfile, format="wav")
                clip += 1
            except:
                print("blank line, skippity.")

            
    clip = 1

# try:
#     os.rename(frompath + 'META_' + episode + '.txt', metapath + 'META_' + episode + '.txt')
# except:
#     print('No meta file found. generating blank one')
#     with open(metapath + 'META_' + episode + ".txt", "w") as f:
#         with redirect_stdout(f):
#             print('')
#             print('Skinner')
#             print('Chalmers')
#             print('food1')
#             print('food2')
#             print('god')
#             print('phenomena')

# charlistb = list(characters.keys())
# charlist = []
# for a in SynList:
#     for b in chars:
#         if b.casefold() in a.casefold():
#             if b not in charlist:
#                 if b in charlistb:
#                     charlist.append(b)
#         else:
#             if a not in charlist:
#                 if a in charlistb:
#                     charlist.append(a)

# for a in charlistb:
#     cfail = 0
#     if a in charlist:
#         print('already in list')
#     else:
#         for b in SynList:
#             cfail = 0
#             if b.casefold() in a.casefold():
#                 for c in chars:
#                     if c.casefold() in b.casefold():
#                         if c in charlist:
#                             charlist.append(c)
#                         break
#                     else:
#                         cfail = cfail+1
#     if cfail >= len(chars):
#         charlist.append(a)
    
# for a in charlistb:
#     if a in SynList:
#         charlist.append(characters[a])
#         charlistb.remove(a)


# charlist = list(dict.fromkeys(charlistb))

charlist = list(characters.keys())

with open(renderdir+'chars.txt', mode='wt', encoding='utf-8') as myfile:
    myfile.write('\n'.join(charlist))

with open("F:/MemedHams/Audio/finished Audio/" + episode + '/chars.txt', mode='wt', encoding='utf-8') as myfile2:
    myfile2.write('\n'.join(charlist))

print("All done :) ")
