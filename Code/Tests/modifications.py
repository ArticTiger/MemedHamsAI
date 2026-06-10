import os
# os.environ["PYTHONIOENCODING"] = "utf-8"

omoddir = 'Y:/Modifiers/'
moddir = 'Y:/oldmodifiers/'

modification = []

def updatechatmod():
    global modification
    oldest = '0-test.txt'
    print(oldest)

    coldest = oldest.split('.')[0]
    modfile = open(moddir + oldest, "r")

    modification.append(coldest.split('-')[0])
    modification.append(coldest.split('-')[1])
    modification.append(modfile.read())
    print(modification)
    modfile.close()

    # os.rename(moddir + oldest, omoddir + oldest)


updatechatmod()