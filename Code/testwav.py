from pydub import AudioSegment

episode = "00220"
chapter = "1_Door"
clip = 1
character = "Chalmers"

voicepath = "F:\\MemedHams\\Audio\\" + episode + '\\' + chapter + '\\' + chapter + str(clip).zfill(3) + '\\'
print(voicepath)

sound1 = AudioSegment.from_wav(voicepath + character + "_0_1.wav")
sound2 = AudioSegment.from_wav("F:/MemedHams/Audio/Extra Assets/blank.wav")

combined_sounds = sound1 + sound2
combined_sounds.export("F:/MemedHams/Audio/finished Audio/" + episode + '/' + chapter + '/' + chapter + str(clip).zfill(3) + ".wav", format="wav")