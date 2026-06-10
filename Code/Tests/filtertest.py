import csv
import re
import os
import pandas as pd


drive = 'Y'
filterdir = drive + ':/MemedHams/Scripts/Code/Llama/Filters/'
filterfile = ''

def wordfilter(scene):
    for file in os.listdir(filterdir):
        if file.endswith('.csv'):
            altfile = pd.read_csv(filterdir+file, header=None)
            print(altfile)

            for index, row in altfile.iterrows():
                    print(fr'{row[0]} will be replaced with {row[1]}')
                    try:
                        scene = re.sub(fr'{row[0]}', fr'{row[1]}', scene, flags=re.IGNORECASE)
                        # if row[0].lower() in scene.lower():
                        #     scene = re.sub(fr'{row[0]}', fr'{row[1]}', scene, flags=re.IGNORECASE)
                    except:
                         print('moving on...')
            # with open(filterdir+file, 'r') as csvfile:
            #     csv_reader = csv.reader(csvfile, delimiter=',', strict=True)

            #     for row in csv_reader:
            #         print(row)
            #         if row[0] in scene.lower():
            #             scene = re.sub(row[0], row[1], scene, flags=re.IGNORECASE)
    return(scene)

test = '''
     Previously on MemedHamsAI, Hogwarts hogwarts Superintendent Chalmers dropped by Seymour Skinner's office for a surprise lunch, only to find out that Skinner's new pet, a regenerating Dr. Who, had escaped and was running rampant through Memefield High.

In an attempt to catch the mischievous Time Lord, Chalmers and Skinner found themselves chasing him down the halls, through the cafeteria, and even into the science lab. The day ended with them finally cornering Dr. Who in the school's greenhouse, where he was munching on a rare gomortegaceae plant.

Now, back in the present, Chalmers arrives at Skinner's office for their scheduled lunch.

Seymour Skinner: [excited] Hey, Chalmers! I can't believe it's finally lunchtime!

Superintendent Chalmers: [disinterested] Yes, well, I suppose we have to take a break from work at some point.

Seymour Skinner: [eager] And I have something special planned for today's meal. You'll love it!

Seymour Skinner: [exasperated] No, Dr. Who. This is a formal lunch with important people. Now, if you'll excuse us, we have food to eat.

Dr. Who: [disappointed] Well, I guess I'll just have to wait until later to steal the gomortegaceae.

 Skinner: [angry] Oh, for the love of... My gomortegaceae! It's burnt to a crisp!

Skinner: [angry] Who the hell could've done this? This is a disaster!

Skinner: [angry] I can't believe this! I knew bringing this rare plant to the cafeteria was a bad idea!

Skinner: [angry] I'll never be able to show my face again! How am I going to explain this to Chalmers?

Skinner: [angry] I'm ruined! I'll never live this down! This is the end of my career!

Skinner: [angry] Damn it all to hell! [pauses] Chalmers... did you say something? I must have missed it. [continues yelling at the plant] I'll show you, you burnt piece of... [trails off, realizing the situation]</s>

 Scene 3: The Window Scene

Seymour Skinner: [frustrated] My gomortegaceae, my beautiful gomortegaceae! [sighs] I can't believe I let it get burnt to a crisp. [pauses, looks out the window] Wait a minute... what's that? [excited] Etlingera! Perfect! [whispers] Etlingera to the rescue!

Skinner: [determined] I'll have to sneak it out of the school greenhouse. [pauses, looks around] I wonder if anyone will notice if I just... [audience gasp] [looking at Chalmers] Chalmers? [ignored by Chalmers] I'll just grab a bit... [dun dun dun]

    '''
# wordfilter(test)
print(wordfilter(test))