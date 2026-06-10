import unreal
import subprocess
import wave
import contextlib
import sys
import glob
import os
import math
from pathlib import Path

os.chdir('E:/Games/UE_5.1/Engine/Binaries/Win64/')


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

#movie render queue


levsection = cinematic_shot_track.add_section()
levsection.set_range(masterstartframe, masterendframe + 480)
levsection.set_sequence(finalseq)

level_sequence.set_playback_end(masterendframe + 480)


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
    
    

    os.system('start /B start cmd.exe @cmd /c C:/Users/adorg/Desktop/ffmpeg2.bat ' + str(episodeNumber))

    print("hopefully done!")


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

level = "/Game/Level/SkinnerHouse"
sequence = "/Game/Cinematics/Sequences/MemedHams/MemedHamsMaster"
pres = unreal.load_asset("/Game/Cinematics/Skinman-and-chommers")

SQ = Renderer()

SQ.add_job("ham", level, sequence, pres)
SQ.render()
