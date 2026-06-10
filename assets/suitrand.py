import unreal
import os
import shutil as s
import random
import time

os.chdir('E:/Games/UE_5.1/Engine/Binaries/Win64/')

texdir = "F:/MemedHams/assets/Suits/"
choicedir = "F:/MemedHams/assets/Suits/Choice/"

choicelist = []
characters = ["Skinner",
              "Chalmers",
              "MisterChief",
              "Sonic",
              "Shadow"]

def importAssets(FileList):
    """
    Import assets into project.
    """
    
    # create asset tools object
    assetTools = unreal.AssetToolsHelpers.get_asset_tools()
    # create asset import data object        
    assetImportData = unreal.AutomatedAssetImportData()
    # set assetImportData attributes
    assetImportData.destination_path = '/Game/1/Suits/'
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

    s.copyfile(chartex + choice, choicedir + char + "." + choice.split('.')[1])

for files in os.listdir(choicedir):
    choicelist.append(choicedir + files)

importAssets(choicelist)