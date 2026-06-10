import unreal
import os
import shutil as s
import random
import time

os.chdir('E:/Games/UE_5.1/Engine/Binaries/Win64/')

texdir = "F:/MemedHams/assets/flags/"

def importAssets(FileList):
    """
    Import assets into project.
    """
    print(FileList)
    # create asset tools object
    assetTools = unreal.AssetToolsHelpers.get_asset_tools()
    # create asset import data object        
    assetImportData = unreal.AutomatedAssetImportData()
    # set assetImportData attributes
    assetImportData.destination_path = '/Game/1/MakeItGay/'
    assetImportData.filenames = FileList
    assetImportData.replace_existing = True
    assetTools.import_assets_automated(assetImportData)

os.remove(texdir + 'Flag.jpeg')
choicelist = [] 
textList = os.listdir(texdir)
s.copyfile(texdir + random.choice(textList), texdir + 'Flag.jpeg')
choicelist.append(texdir + 'Flag.jpeg')

# for files in os.listdir(texdir):
#     choicelist.append(choice)

importAssets(choicelist)
# print(choicelist)