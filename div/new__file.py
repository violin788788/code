import os,sys,shutil
current_directory = os.getcwd()
one_directory_up = os.path.dirname(current_directory)
sys.path.insert(0, one_directory_up)
from utils import *


from pathlib import Path

import sys,os,math,subprocess
import sys,pyperclip,time,shutil
name=input("Enter the name of the new script (without .py): ").strip()
if not name:
    print("No name entered.")
    input("Press Enter to exit...")
    raise SystemExit
if name.lower().endswith(".py"):
    name=name[:-3]
if name.lower().endswith(".bat"):
    name=name[:-4]



python_file_code="""

import sys,os
current_directory = os.getcwd()
folder_utils_location = os.path.dirname(current_directory)
sys.path.insert(0, folder_utils_location)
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

"""

bat_file_code=f'''@echo off
cd /d "%~dp0"
python "{name}.py"
pause
'''

directories_to_update_new_file_in = []
directories_to_update_new_file_in.append("div")
directories_to_update_new_file_in.append("ebook_code")
current_file = "new__file.py"
for a,val in enumerate(directories_to_update_new_file_in):
    new_file_location = os.path.join(val,current_file)
    shutil.copy2(current_file, new_file_location)
    print(new_file_location)


Path(f"{name}.py").write_text(python_file_code,encoding="utf-8")
Path(f"{name}.bat").write_text(bat_file_code,encoding="utf-8")
print(f"Created {name}.py")
print(f"Created {name}.bat")

os.startfile(name+".py")