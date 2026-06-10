import csv
import re
import os

drive = 'F'
filterdir = drive + ':/MemedHams/Scripts/Code/Llama/Filters/'
filterfile = ''

def wordfilter(scene):
    for file in os.listdir(filterdir):
        if file.endswith('.csv'):
            with open(filterdir+file, 'r') as csvfile:
                csv_reader = csv.reader(csvfile, delimiter=',')

                for row in csv_reader:
                    print(row)
                    if row[0] in scene.lower():
                        scene = re.sub(row[0], row[1], scene, flags=re.IGNORECASE)
    return(scene)

