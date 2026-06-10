set arg1=%1
set arg2=%2
set arg3=%3
set arg4=%4


"C:/Users/adorg/Documents/Unreal Projects/MemedHams/Saved/MovieRenders/ffmpeg.exe" -r 24 -s 1920x1080 -i "C:/Users/adorg/Documents/Unreal Projects/MemedHams/Saved/MovieRenders/image/.%%04d.jpeg" -i "C:/Users/adorg/Documents/Unreal Projects/MemedHams/Saved/MovieRenders/image/.wav" -filter:a "speechnorm=e=12.5:r=0.0001:l=1" -vcodec libx264 -crf 25 "F:\MemedHams\Episodes\%arg1%.mp4"