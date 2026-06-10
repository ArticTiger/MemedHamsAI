import unreal
import os
import shutil as s
import random
import time

os.chdir('E:/Games/UE_5.1/Engine/Binaries/Win64/')

texdir = "F:/MemedHams/Billboards/"
choicedir = "F:/MemedHams/Billboards/Choice/"
paiddir = "F:/MemedHams/Billboards/Paid/"
donedir = "F:/MemedHams/Billboards/done/"
paidtxt = "F:/MemedHams/Billboards/paidboard.txt"

choicelist = []
characters = []

try:
    paidlist = os.listdir(paiddir)[0]
    print(paidlist)
    paidclean = int(paidlist.split('.')[0])
    ext = '.' + paidlist.split('.')[1]


    if paidclean >= 0:
        paidclean = paidclean-1
        characters = ['Paid']
        print(paiddir+ paidlist)
        os.rename(paiddir+ paidlist, paiddir + str(paidclean) + ext)

    else:
        os.rename(paiddir + paidlist, donedir + paidlist)
        characters = ["Images"]
except:
    characters = ["Images"]
    print('something is fucky :(')

def importAssets(FileList):
    """
    Import assets into project.
    """
    
    # create asset tools object
    assetTools = unreal.AssetToolsHelpers.get_asset_tools()
    # create asset import data object        
    assetImportData = unreal.AutomatedAssetImportData()
    # set assetImportData attributes
    assetImportData.destination_path = '/Game/1/billboard/'
    assetImportData.filenames = FileList
    assetImportData.replace_existing = True
    assetTools.import_assets_automated(assetImportData)

cleanup = os.listdir(choicedir)
for citem in cleanup:
    os.remove(choicedir + citem)


for char in characters:

    chartex = texdir + char + '/'
    textList = os.listdir(chartex)
    choice = random.choice(textList)

    s.copyfile(chartex + choice, choicedir + "1." + choice.split('.')[1])

choicelist.append(choicedir + os.listdir(choicedir)[0])

importAssets(choicelist)