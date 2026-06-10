import unreal
import subprocess
import wave
import contextlib
import sys
import glob
import os
import math
import time
from pathlib import Path

# Get asset tools

asset_tools = unreal.AssetToolsHelpers.get_asset_tools()

fps = 24

#vars time
episodeNumber = sys.argv[1]
linesFolder = "F:/MemedHams/Audio/finished Audio/" + episodeNumber + "/"
shots = 2
masterstartframe = 168


chapters = [ f.name for f in os.scandir(linesFolder) if f.is_dir() ]

for chapter in chapters:
    #setting some vars
    duration = 0
    prevtrackend = 0
    trackend = 0
    count = 0
    print(chapter)

    # Get a level sequence asset
    level_sequence = unreal.load_asset("/Game/Cinematics/Sequences/MemedHams/shots/shot00" + str(shots) + "0/shot00" + str(shots) + "0_01")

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

            os.makedirs('C:/Users/adorg/Documents/Unreal Projects/MemedHams/Content/Audio/'  + chapter + '/', exist_ok=True)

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
    level_sequence = unreal.load_asset("/Game/Cinematics/Sequences/MemedHams/MemedHamsMaster")
    cinematic_shot_track = level_sequence.add_master_track(unreal.MovieSceneCinematicShotTrack)

    # Then open it in Sequencer
    unreal.LevelSequenceEditorBlueprintLibrary.open_level_sequence(level_sequence)

    #hopefully make magic happen
    levsection = cinematic_shot_track.add_section()
    levsection.set_range(masterstartframe, masterendframe)
    levsection.set_sequence(currentseq)

    masterstartframe = masterendframe

finalseq = unreal.load_asset("/Game/Cinematics/Sequences/MemedHams/shots/shot0080/shot0080_01TrailOff")

levsection = cinematic_shot_track.add_section()
levsection.set_range(masterstartframe, masterendframe + 480)
levsection.set_sequence(finalseq)

level_sequence.set_playback_end(masterendframe + 480)

#delete folder
try:
    os.remove("C:/Users/adorg/Documents/Unreal Projects/MemedHams/Saved/MovieRenders/image")
except OSError as e:
    # If it fails, inform the user.
    print("Error: %s - %s." % (e.filename, e.strerror))

#movie time

executor = unreal.MoviePipelinePIEExecutor()

def movie_queue_render(u_level_file, u_level_seq_file, u_preset_file):



    subsystem = unreal.get_editor_subsystem(unreal.MoviePipelineQueueSubsystem)
    queue = subsystem.get_queue()
    
    
    # config render job with movie pipeline config
    job = queue.allocate_new_job(unreal.MoviePipelineExecutorJob)
    job.job_name = 'Ham'
    job.map = unreal.SoftObjectPath(u_level_file)
    job.sequence = unreal.SoftObjectPath(u_level_seq_file)
    preset = unreal.EditorAssetLibrary.find_asset_data(u_preset_file).get_asset()
    job.set_configuration(preset)
    
    subsystem.render_queue_with_executor_instance(executor)

    return(movie_queue_render)

level = "/Game/Level/SkinnerHouse"
sequence = "/Game/Cinematics/Sequences/MemedHams/MemedHamsMaster"
pres = "/Game/Cinematics/Skinman-and-chommers"

movie_queue_render(level, sequence, pres)

ERROR_CALLBACK = unreal.OnMoviePipelineExecutorErrored()
FINISH_CALLBACK = unreal.OnMoviePipelineExecutorFinished()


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


ERROR_CALLBACK.add_callable(render_errored)
FINISH_CALLBACK.add_callable(render_finished)

print(FINISH_CALLBACK)

# while render_finished is not True:
#     print("are we there yet?")
#     time.sleep(5)
# else:

print("I hope this only shows when it's done")

#os.system("F:/MemedHams/Scripts/Code/FF.bat " + episodeNumber )

#subprocess.run(["python", "SQ2.py"])
