import os


epdir = "F:/MemedHams/Episodes/meta/"
eps = []
ep = 1
Metafile = []
eplistdir = "F:/MemedHams/Episodes/old/"
cleanEpList = []

Paths = os.listdir(epdir)
try:
    Paths.remove("desktop.ini")
except:
    print("whoops?")

epPaths = os.listdir(eplistdir)
try:
    epPaths.remove("desktop.ini")
except:
    print("whoops?")


def unknowncheck(val):
    if val == 'FOOD':
        val = 'Not currently in Meta file. '
    elif val == 'REPLACEMENT':
        val = 'Not currently in Meta file. '
    elif val == 'DEITY':
        val = 'Not currently in Meta file. '
    elif val == 'PHENOMENA':
        val = 'Not currently in Meta file. '
    else:
        print('No changes needed.')
    return val

for epsubpath in epPaths:
    try:
        filepath = epdir + epsubpath
        epsubpath = int(epsubpath.replace(".mp4",""))
    except:
        try:
            epsubpath = epsubpath.split('_')[3]
            epsubpath = int(epsubpath.replace(".mp4",""))   
        except:
            try:
                epsubpath = epsubpath.split('_')[2]
                epsubpath = int(epsubpath.replace(".mp4",""))
                
                # print("1st try")
            except:
                epsubpath = epsubpath.split('_')[1]
                epsubpath = int(epsubpath.replace(".mp4",""))
    cleanEpList.append(epsubpath)

for subpath in Paths:
    try:
        filepath = epdir + subpath
        subpath = int(subpath.replace(".txt",""))

    except:
        try:
            subpath = subpath.split('_')[3]
            subpath = int(subpath.replace(".txt","")) 
        except:
            try:
                subpath = subpath.split('_')[2]
                subpath = int(subpath.replace(".txt",""))
                
                # print("1st try")
            except:
                subpath = subpath.split('_')[1]
                subpath = int(subpath.replace(".txt",""))
            

    # print(Paths)
    if subpath in cleanEpList: 
            
        with open(filepath,'r') as file:
                Metafile = [line.rstrip() for line in file]

                print(Metafile)
                Metafile[0] = ""

        print(Metafile)

        while len(Metafile) < 8:
            Metafile.append('value')

        Metafile[0] = ep
        
        Metafile[3] = unknowncheck(Metafile[3])
        Metafile[4] = unknowncheck(Metafile[4])
        Metafile[5] = unknowncheck(Metafile[5])
        Metafile[6] = unknowncheck(Metafile[6])
        Metafile[7] = str(subpath).zfill(5)
        
        with open(filepath,'w') as f:
            for line in Metafile:
                f.write(f"{line}\n")
        ep = ep + 1 
        print(Metafile)
    else:
        print("Script number " + str(subpath) + " is not currently in rotation. Skipping.")