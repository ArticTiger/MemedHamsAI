import unreal as ue
from unreal import EditorLevelLibrary as el

# marknum = 0
# markpos = []


# actors = el.get_all_level_actors()

# #get all marker_# actors and adds their pos into a list
# for actor in actors:
#     if actor.get_actor_label() == 'marker_' + str(marknum):
#         markpos.append(actor.get_actor_location())
#         marknum += 1

# marknum = 0
# for actor in actors:
#     if actor.get_actor_label() == 'Sonic':
#         actor.set_actor_location(markpos[marknum], False, True)
#         marknum +=1

actlist = [
    'Sonic',
    'Shadow',
    'Roboskinner',
    'Yugi',
    'Chief',
    'Skinner',
    'Chalmers',
    'Adversary'
]
charlist = 'C:/Users/adorg/Documents/Unreal Projects/MemedHams/Saved/chars.txt'

marknum = 0
markpos = []

with open(charlist, 'r') as file:
    # Create an empty list to store the lines
    chars = []

    # Iterate over the lines of the file
    for i in file:
        # Remove the newline character at the end of the line
        i = i.strip()
        # try:
        #     i = i.split('-')[1]
        # except:
        #     print('not an unknown character')

        # Append the line to the list
        chars.append(i)

actors = el.get_all_level_actors()

#get all marker_# actors and adds their pos into a list
for actor in actors:
    if actor.get_actor_label() == 'marker_' + str(marknum):
        markpos.append(actor.get_actor_location())
        marknum = marknum+1
        # print(marknum)

marknum = 0
miscnum = 0
print(chars)

# for char in chars:
#     print(char)
    
#     for actor in actors:
#         if actor.get_actor_label() == 'marker_' + str(marknum):
#             markpos.append(actor.get_actor_location())
#             marknum += 1

charcycle = 0
marknum = 0
maxcycles = len(chars)
for char in chars:
    if char in actlist:
        for actor in actors:
            if actor.get_actor_label() in char:
                if maxcycles >= charcycle:
                    actor.set_actor_location(markpos[marknum], False, True)
                    marknum = marknum+1
                    charcycle = charcycle+1
                else:
                    print('cycles reached')
    else:
        for actor in actors:
            if actor.get_actor_label() == 'Misc'+str(miscnum):
                if maxcycles >= charcycle:
                    print(charcycle)
                    actor.set_actor_location(markpos[marknum], False, True)
                    miscnum = miscnum+1
                    marknum = marknum+1
                    charcycle = charcycle+1
                else:
                    print('cycles reached')
                
    # print(marknum)