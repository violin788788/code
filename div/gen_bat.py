import sys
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

from pathlib import Path

# Set the target directory ('.' represents the current directory)
target_dir = Path(".")

for py_file in target_dir.glob("*.py"):
    # Skip creating a .bat file for this generator script itself
    if py_file.name == Path(__file__).name:
        continue

    # Create a .bat path with the same stem (filename without extension)
    bat_file = py_file.with_suffix(".bat")

    # Write the batch script commands
    # %~dp0 ensures the script runs in the directory where the .bat file is located
    bat_content = f'@echo off\npython "%~dp0{py_file.name}"\npause\n'
    bat_file.write_text(bat_content, encoding="utf-8")

    print(f"Created: {bat_file.name}")
