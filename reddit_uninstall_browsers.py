import sys,shutil
sys.path.insert(0, r"A:\Users\-\code")
from utils import *
def show(value):
    #show(epub_file)
    for name, val in globals().items():
        if val is value:
            print(f"{name} = {value}")
            return
    print(value)
#new_file = os.path.join(a,b,c)
drive = os.path.splitdrive(os.getcwd())[0]
cwd = os.getcwd()
files = os.listdir(cwd)
drive = get_drive()

uninstall_paths = []
uninstall_paths.append(os.path.join(drive,"\\Program Files\\Google\\Chrome\\Application\\109.0.5414.168\\Installer\\setup.exe"))
uninstall_paths.append(os.path.join(drive,"\\Program Files (x86)\\Google\\Chrome\\Application\\109.0.5414.168\\Installer\\setup.exe"))
uninstall_paths.append(os.path.join(drive,"\\Program Files\\Mozilla Firefox\\uninstall\\helper.exe"))
uninstall_paths.append(os.path.join(drive,"\\Program Files (x86)\\Mozilla Firefox\\uninstall\\helper.exe"))


for a,val in enumerate(uninstall_paths):
    print("running",val)
    try:
        subprocess.run([
            val,
            "--uninstall",
            "--multi-install",
            "--chrome",
            "--system-level",
            "--force-uninstall"
        ])
    except:
        print("couldnt find",val)

remove_directories = []
remove_directories.append(os.path.join(drive,"\\Program Files\\Google"))
remove_directories.append(os.path.join(drive,"\\Program Files (x86)\\Google"))
remove_directories.append(os.path.join(drive,"\\Program Files\\Mozilla Firefox"))
remove_directories.append(os.path.join(drive,"\\Program Files (x86)\\Mozilla Firefox"))
remove_directories.append(os.path.join(drive,"\\Users\\--\\AppData\\Local\\Google"))
remove_directories.append(os.path.join(drive,"\\Users\\--\\AppData\\LocalLow\\Google"))
remove_directories.append(os.path.join(drive,"\\Users\\--\\AppData\\Roaming\\Google"))
remove_directories.append(os.path.join(drive,"\\Users\\--\\AppData\\Local\\Mozilla"))
remove_directories.append(os.path.join(drive,"\\Users\\--\\AppData\\LocalLow\\Mozilla"))
remove_directories.append(os.path.join(drive,"\\Users\\--\\AppData\\Roaming\\Mozilla"))



for a,val in enumerate(remove_directories):
    try:
        shutil.rmtree(val)
        print("removed",val)
    except:
        print("--- does not exist", val)


