import os

item = "MemedHams_02726"
os.chdir('E:/Games/UE_5.1/Engine/Binaries/Win64/')
os.system('UnrealEditor.exe -unattended "C:/Users/adorg/Documents/Unreal Projects/MemedHams/MemedHams.uproject" -ExecCmds="py G:/SR2.py ' + item + '"')