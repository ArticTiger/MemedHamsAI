#!/usr/bin/python3
import pathlib
import pygubu
import os
PROJECT_PATH = pathlib.Path(__file__).parent
PROJECT_UI = PROJECT_PATH / "metaupdater.ui"

epdir = "F:/MemedHams/Scripts/Finished/"
eps = []
Metafile = []


for path in os.listdir(epdir):
    # check if current path is a file
    if os.path.isfile(os.path.join(epdir, path)):
        path = path.split('.',1)[0]
        eps.append(path)


class MetaupdaterApp:
    def __init__(self, master=None):
        self.builder = builder = pygubu.Builder()
        builder.add_resource_path(PROJECT_PATH)
        builder.add_from_file(PROJECT_UI)
        # Main widget
        self.mainwindow = builder.get_object("toplevel2", master)
        builder.connect_callbacks(self)

        self.ep = builder.get_object("ep")
        self.ch1 = builder.get_object("ch1")
        self.ch2 = builder.get_object("ch2")
        self.f1 = builder.get_object("f1")
        self.f2 = builder.get_object("f2")
        self.god = builder.get_object("god")
        self.excuse = builder.get_object("excuse")

        self.epdisplay = builder.get_object("epdisplay")
        
        self.epSelect = builder.get_object("epSelect")
        self.epSelect.insert(0, "hello!")
        self.epSelect.config(values=eps)
        
    

    def run(self):
        self.mainwindow.mainloop()

    def onSaveClick(self):
        choice = self.epSelect.get()
        print(Metafile)
        while len(Metafile) < 7:
            Metafile.append('value')

        Metafile[0] = self.ep.get()
        Metafile[1] = self.ch1.get()
        Metafile[2] = self.ch2.get()
        Metafile[3] = self.f1.get()
        Metafile[4] = self.f2.get()
        Metafile[5] = self.god.get()
        Metafile[6] = self.excuse.get()
        
        with open('F:/MemedHams/Episodes/meta/META_' + choice + '.txt','w') as f:
            for line in Metafile:
                f.write(f"{line}\n")

    
    def onEpSelected(self, event=None):
        self.epdisplay.delete('1.0', '999999999.999999999')
        self.ep.delete(0, 40)
        self.ch1.delete(0, 40)
        self.ch2.delete(0, 40)
        self.f1.delete(0, 40)
        self.f2.delete(0, 40)
        self.god.delete(0, 40)
        self.excuse.delete(0, 40)

        choice = self.epSelect.get()
        with open(epdir + choice + '.txt','r') as file:
            Episode = file.read()
            # print(Episode)
        self.epdisplay.insert('1.0', Episode)

        with open('F:/MemedHams/Episodes/meta/META_' + choice + '.txt','r') as file:
            Metafile = [line.rstrip() for line in file]
            print(Metafile)
        
        self.ep.insert(1, Metafile[0])
        self.ch1.insert(1, Metafile[1])
        self.ch2.insert(1, Metafile[2])
        self.f1.insert(1, Metafile[3])
        self.f2.insert(1, Metafile[4])
        self.god.insert(1, Metafile[5])
        self.excuse.insert(1, Metafile[6])









if __name__ == "__main__":
    app = MetaupdaterApp()
    app.run()
