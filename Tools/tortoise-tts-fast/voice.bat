set arg1=%1
set arg2=%2
set arg3=%3
set arg4=%4


python F:/MemedHams/Tools/tortoise-tts-fast/scripts/tortoise_tts.py --half --preset ultra_fast --candidates 1 --voice %arg2% --output_dir=F:\MemedHams\Audio\%arg3%\%arg4% %arg1%