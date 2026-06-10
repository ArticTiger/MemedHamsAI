set arg1=%1
set arg2=%2
set arg3=%3
set arg4=%4


python F:/MemedHams/Tools/tortoise-tts/tortoise/do_tts.py --text %arg1% --voice %arg2% --preset ultra_fast --candidates 1 --output_path=F:\MemedHams\Audio\%arg3%\%arg4%