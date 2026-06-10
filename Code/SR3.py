import unreal
import wave
import contextlib
import sys
import glob
import os
import math
import random
from pathlib import Path
import threading as T
from unreal import EditorLevelLibrary as el
from unreal import VPBlueprintLibrary as vpbl


os.chdir('H:/Games/UE_5.4/Engine/Binaries/Win64/')

#=======================================================
# Mark Teleporting
#=======================================================
actlist = [
    'Sonic',
    'Shadow',
    'Roboskinner',
    'Yugi',
    'Chief',
    'Skinner',
    'Chalmers',
    'Adversary',
    'Datboi',
    'Artic'
]
charlist = 'C:/Users/adorg/Documents/Unreal Projects/MemedHams/Saved/chars.txt'


with open(charlist, 'r') as file:
    # Create an empty list to store the lines
    chars = []

    # Iterate over the lines of the file
    for i in file:
        # Remove the newline character at the end of the line
        i = i.strip()
        if 'scene' in i.lower():
                continue
        if ' ' in i:
            i = i.replace(' ','')
        # try:
        #     i = i.split('-')[1]
        # except:
        #     print('not an unknown character')

        # Append the line to the list
        chars.append(i)

print(chars)
charstemp = []

if 'SeymourSkinner' in chars:
    chars.remove('SeymourSkinner')
    if 'Skinner' in chars:
        print('Skinner already in')
    else:
        chars.insert(0,'Skinner')

if 'SuperintendentChalmers'in chars:
    chars.remove('SuperintendentChalmers')
    if 'Chalmers' in chars:
        print('Chalmers already found')
    else:
        chars.insert(1,'Chalmers')

# if 'artictiger' or 'articthetiger' in chars.lower():
#     if 'Artic' in chars:
#         print('Artic already in')
#     else:
#         chars.append('Artic')



chars2 = chars.copy()
actors = el.get_all_level_actors()
miscnum = 0

try:
    #get all marker_# actors and adds their pos into a list
    detectskin = 0
    detectchalm = 0

    for actor in actors:
        
        if 'marker_' in actor.get_actor_label():
            for char in chars:
                if 'skinner' in char.lower():
                        if detectskin == 1:
                            continue
                        else:
                            detectskin = 1
                elif 'chalmers' in char.lower():
                        if detectchalm == 1:
                            continue
                        else:
                            detectchalm = 1

                if 'scene' in char.lower():
                    print('whoopsie poopsie, skipping scene character, or duplicate character.')

                else:
                    print(actor.get_editor_property('Character'))
                    if char in actlist:
                        for i in actors:
                            if i.get_actor_label() in char:
                                guy = i.get_name()
                                actor.set_editor_property("Character", i)
                                print(guy + ' set on ' + actor.get_actor_label())
                                chars.remove(char)
                                break
                    else:
                        for i in actors:
                            if i.get_actor_label() == 'Misc'+str(miscnum):
                                guy = i.get_name()
                                actor.set_editor_property("Character", i)
                                print(guy + ' set on ' + actor.get_actor_label())
                                chars.remove(char)
                                miscnum = miscnum+1
                                break
                    if 'marker_0' in actor.get_actor_label():
                        focus = actor.get_editor_property('Character')
                    
                    break
except:
    print('nope')

try:
    #SnaptoChar integration
    for actor in actors:
        if 'SnapToChar' in actor.get_actor_label():
            actor.set_editor_property("Character", focus)
            break
except:
    print('nope')
print(chars)


vpbl.refresh3d_editor_viewport()
#=======================================================
#Card import
#=======================================================

exec(open("F:/Downloads/Pokemon/cardrand.py").read())
print("Card import done, now importing billboards and flags and suits...")
exec(open("F:/MemedHams/Billboards/billbrand.py").read())
print("Billboard import done, now importing Suits...")
exec(open("F:/MemedHams/assets/suitrand.py").read())
print("Suits import done, now importing flags...")
exec(open("F:/MemedHams/assets/flagrand.py").read())
print("Flags import done, now refreshing the level sequence...")
#=======================================================

unreal.LevelSequenceEditorBlueprintLibrary.refresh_current_level_sequence()
#=======================================================
#Card import done
#=======================================================

SpawnedPointLightActor = None

# The duplicated queue we edit. You don't need to duplicate the queue,
# but we do it in this example to show a slightly more advanced use case.
NewQueue = None

# We want to keep the executor alive so that Python can get the callbacks from it.
SubsystemExecutor = None



'''
    Summary:
        This function is called after the executor has finished
    Params:
        success - True if all jobs completed successfully.
'''
def OnQueueFinishedCallback(executor, success):
    global SpawnedPointLightActor
    global NewQueue
    global SubsystemExecutor
    
    unreal.log("Render completed. Success: " + str(success))
    global SpawnedPointLightActor 
    unreal.EditorLevelLibrary.destroy_actor(SpawnedPointLightActor)
    
    # Delete our reference too so we don't keep it alive.
    if SpawnedPointLightActor != None:
        del SpawnedPointLightActor 
    if NewQueue != None:
        del NewQueue
    if SubsystemExecutor != None:
        del SubsystemExecutor

# Get asset tools

asset_tools = unreal.AssetToolsHelpers.get_asset_tools()

fps = 24

#vars time
episodeNumber = sys.argv[1]

try:
    arglevel = sys.argv[2]
except:
    print("no level specified")
    arglevel = "none"



linesFolder = "F:/MemedHams/Audio/finished Audio/" + episodeNumber + "/"
shots = 2
masterstartframe = 168

if 'S_' in episodeNumber:
    version = episodeNumber.split('_')[0] + '_' + episodeNumber.split('_')[1]
else:
    version = episodeNumber.split('_')[0]

Latest = "24MAR_Memefield1"
Filen = 'MemedHams'

if arglevel == 'none':        
    if 'MemedHams' in version:
        level = "/Game/Level/" + Latest
    else:
        # level = "/Game/Level/" + version
        level = "/Game/Level/" + Latest
else:
    Filen = arglevel
version = 'MemedHams'
level = "/Game/Level/" + Latest

print(level)
print(version)
chapters = [ f.name for f in os.scandir(linesFolder) if f.is_dir() ]

if '1_Podcast' in chapters:
    mlseq = "/MemedHamsMasterb"
elif '1_Bedroom' in chapters:
    mlseq = "/MemedHamsMasterc"
else:
    mlseq = "/MemedHamsMaster"

for chapter in chapters:
    #setting some vars
    duration = 0
    prevtrackend = 0
    trackend = 0
    count = 0
    print(chapter)

    # string shot lol
    stshot = str(shots)
    if chapter == '1_Podcast':
        stshot = stshot + 'b'
    elif chapter == '1_Bedroom':
        stshot = stshot + 'c'


    seqfolder = "D:/MemedHamsAI/UE Project/MemedHamsAI/Unreal Projects/MemedHams 5.4/Content/Cinematics/Sequences/" + version + "/shots/shot00" + stshot +"0/"
    seqlist = os.listdir(seqfolder)
    seqchoice = random.choice(seqlist).split('.')[0]
    # Get a level sequence asset
    level_sequence = unreal.load_asset("/Game/Cinematics/Sequences/" + version + "/shots/shot00" + stshot + "0/" + seqchoice)

    # Then open it in Sequencer
    unreal.LevelSequenceEditorBlueprintLibrary.open_level_sequence(level_sequence)

    #add track
    audioTrack = level_sequence.add_master_track(unreal.MovieSceneAudioTrack) 

    os.chdir(r''+ linesFolder + chapter + '/')
    wav_files = glob.glob('*.wav')
    print(wav_files)

    for wfile in wav_files:
        fname = linesFolder + chapter + '/' + wfile

        with contextlib.closing(wave.open(fname,'r')) as f:
            count = count +1
            frames = f.getnframes()
            rate = f.getframerate()
            #lduration is length of line, duration length of total
            lduration = frames / float(rate)
            duration = duration + lduration
            print(duration)
            
            #set the track timings for the timeline
            prevtrackend = trackend
            trackend = prevtrackend + (lduration * fps)
            
            #importing assets
            tasks = []

            os.makedirs('D:/MemedHamsAI/UE Project/MemedHamsAI/Unreal Projects/MemedHams 5.4/Content/Audio/'  + chapter + '/', exist_ok=True)

            asset_import_task = unreal.AssetImportTask()
            asset_import_task.filename = str(fname)
            asset_import_task.destination_path = '/Game/Audio/'  + chapter + '/'
            asset_import_task.automated = True
            tasks.append(asset_import_task)    
        
            asset_tools.import_asset_tasks(tasks)

            #Setting the asset variables and loading them into sections
            assetfile = '/Game/Audio/'  + chapter + '/' + chapter + str(count).zfill(3)

            print(assetfile)

            sound_seq = unreal.load_asset(assetfile)
            audioSection = audioTrack.add_section()
            audioSection.set_range(prevtrackend, trackend)
            audioSection.set_sound(sound_seq)

        fcount = math.ceil(duration) * 24

        # Set the playback range
        level_sequence.set_playback_start(0)
        level_sequence.set_playback_end(fcount)
        
        
        #os.makedirs('C:/Users/adorg/Documents/Unreal Projects/MemedHams/Content/Audio/'  + chapter + '/', exist_ok=True)
        
        #IMPORT_DIR = Path(r''+ linesFolder + chapter)
        #assert IMPORT_DIR.exists()
        #tasks = []
        #for wav2 in IMPORT_DIR.glob("*.wav"):
        #    asset_import_task = unreal.AssetImportTask()
        #    asset_import_task.filename = str(wav2)
        #    asset_import_task.destination_path = '/Game/Audio/'  + chapter + '/'
        #    asset_import_task.automated = True
        #    tasks.append(asset_import_task)    
        
        #asset_tools.import_asset_tasks(tasks)

    currentseq = level_sequence
    masterendframe = masterstartframe + fcount
    shots = shots+1
    # Get a level sequence asset
    level_sequence = unreal.load_asset("/Game/Cinematics/Sequences/" +  version + mlseq)
    cinematic_shot_track = level_sequence.add_master_track(unreal.MovieSceneCinematicShotTrack)

    # Then open it in Sequencer
    unreal.LevelSequenceEditorBlueprintLibrary.open_level_sequence(level_sequence)

    #hopefully make magic happen
    levsection = cinematic_shot_track.add_section()
    levsection.set_range(masterstartframe, masterendframe)
    levsection.set_sequence(currentseq)
    dur = masterendframe / 24 /2

    masterstartframe = masterendframe

finalseq = unreal.load_asset("/Game/Cinematics/Sequences/" + version + "/shots/TrailOff")

#movie render queue


levsection = cinematic_shot_track.add_section()
levsection.set_range(masterstartframe, masterendframe + 480)
levsection.set_sequence(finalseq)

level_sequence.set_playback_end(masterendframe + 480)


ERROR_CALLBACK = unreal.OnMoviePipelineExecutorErrored()
FINISH_CALLBACK = unreal.OnMoviePipelineExecutorFinished()

# def closeEvent(self, event):
#     unreal.SystemLibrary.execute_console_command(None, "QUIT_EDITOR")

def render_errored(executor, pipeline, is_fatal, error_msg):
    unreal.log_warning(
        "Render Error: \n"
        "Executor: {}\n"
        "Pipeline: {} \n"
        "Fatal? {} \n"
        "{}".format(executor, pipeline, is_fatal, error_msg)
    )


def render_finished(executor, is_success):
    unreal.log_warning(
        'Render Success? {} \n'
        'Executor: {}'.format(is_success, executor)
    )
    
    
    os.chdir('H:/Games/UE_5.4/Engine/Binaries/Win64/')
    # os.system('start /B start cmd.exe @cmd /c C:/Users/adorg/Desktop/ffmpeg2.bat ' + str(episodeNumber))

    print("hopefully done!")
    unreal.SystemLibrary.execute_console_command(None, "QUIT_EDITOR")




ERROR_CALLBACK.add_callable(render_errored)
FINISH_CALLBACK.add_callable(render_finished)


def get_render_presets(folder):
    asset_registry = unreal.AssetRegistryHelpers.get_asset_registry()
    asset_datas = asset_registry.get_assets_by_path(folder)

    return [assetData.get_asset()
            for assetData in asset_datas
            if isinstance(assetData.get_asset(),
                          unreal.MoviePipelineMasterConfig)]


class Renderer(object):
    subsystem = None
    queue = None
    executor = None

    def __init__(self):
        # get movie queue subsystem for editor
        self.subsystem = unreal.get_editor_subsystem(
            unreal.MoviePipelineQueueSubsystem)
        self.queue = self.subsystem.get_queue()
        self.executor = unreal.MoviePipelinePIEExecutor()

        self.register_callback()
        self.clear_jobs()

    @property
    def jobs(self):
        return self.queue.get_jobs()

    def render(self):
        self.subsystem.render_queue_with_executor_instance(self.executor)
        

    def clear_jobs(self):
        self.queue.delete_all_jobs()

    def remove_job(self, name):
        for job in self.jobs:
            if job.job_name == name:
                self.queue.delete_job(job)

    def add_job(self, name, map_path, sequence_path, preset):
        # Create new movie pipeline job
        job = self.queue.allocate_new_job(unreal.MoviePipelineExecutorJob)
        job.job_name = name
        job.map = unreal.SoftObjectPath(map_path)
        job.sequence = unreal.SoftObjectPath(sequence_path)
        job.set_configuration(preset)

    def register_callback(self):
        global ERROR_CALLBACK
        global FINISH_CALLBACK

        self.executor.on_executor_errored_delegate = ERROR_CALLBACK
        self.executor.on_executor_finished_delegate = FINISH_CALLBACK

def dothing():
    print("poopoo peepee")

# level = "/Game/Level/NOV_SkinnerHouse1"
sequence = "/Game/Cinematics/Sequences/" + version  + mlseq
pres = unreal.load_asset("/Game/Cinematics/Skinman-and-chommers")

# pres = unreal.MoviePipelineMasterConfig()
uSetting = pres.find_setting_by_class(unreal.MoviePipelineOutputSetting)
uSetting.output_directory.path = "D:/MemedHamsAI/UE Project/MemedHamsAI/Unreal Projects/MemedHams 5.4/Saved/" + episodeNumber + '/'

print(chars)
SQ = Renderer()

SQ.add_job(episodeNumber, level, sequence, pres)

SQ.render()
