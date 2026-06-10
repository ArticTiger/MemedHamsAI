import subprocess
import os
import sys

Paths = os.listdir("F:\MemedHams\Scripts\Approved")

def MIN(Paths):
        return (min(Paths))
path = (MIN(Paths))

print(path)
iter = path.replace(".txt","")

def MAX(Paths):
        return (max(Paths))
maxpath = (MAX(Paths))

if len(sys.argv) > 1:
        iter = sys.argv[1]
        try:
                print("Voicing script " + iter)
                os.system("py F:\MemedHams\Scripts\Code\Voice_Piping.py " + iter)

                os.rename("F:/MemedHams/Scripts/Approved/" + iter, "F:/MemedHams/Scripts/Finished/" + iter)
                os.rename("F:/MemedHams/Scripts/Approved/" + iter + ".txt", "F:/MemedHams/Scripts/Finished/" + iter + ".txt")

        except:
                print("Script likely skipped")
else:
        
        while iter <= maxpath:
                try:
                        print("Voicing script " + iter)
                        os.system("py F:\MemedHams\Scripts\Code\Voice_Piping.py " + iter)
                        input()

                        # os.rename("F:/MemedHams/Scripts/Approved/" + iter, "F:/MemedHams/Scripts/Finished/" + iter)
                        # os.rename("F:/MemedHams/Scripts/Approved/" + iter + ".txt", "F:/MemedHams/Scripts/Finished/" + iter + ".txt")

                        Paths = os.listdir("F:\MemedHams\Scripts\Approved")
                        path = (MIN(Paths))
                        iter = path.replace(".txt","")

                        # iter = int(iter) + 1
                        # iter = str(iter).zfill(5)
                        print("Success, next up: " + iter)

                except:
                        # iter = int(iter) + 1
                        # iter = str(iter).zfill(5)
                        print("Script likely skipped, next try: " + iter)
