import os
from contextlib import redirect_stdout

eppath = 'F:/MemedHams/Episodes/meta'
epno = 0

files = []
char1 = 'Skinner'
char2 = 'Chalmers'

food1 = 'FOOD'
food2 = 'REPLACEMENT'

god = 'DEITY'

phenomena = 'PHENOMENA'


for filename in os.scandir(eppath):
    fname = filename.name
    fname = fname.split('.')[0]

    files.append(fname)

for item in files:
    
    print(item)
    index = 0
    with open(eppath + "/" + item + ".txt", "r+") as f:
        Lines = f.readlines()
        for line in Lines:
            
            print(str(line) + " and " + str(epno))

            if index == 0:
                if line == "" or "\n":
                    f.write(str(epno) + "\n")
                    print("trying to write line 0")
                        
                else:
                    epno = line
            else:
                print(line)
                f.write(line + "\n")
                print("trying to write line " + str(index))
        index += 1
    epno = int(epno) + 1