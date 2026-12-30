from tkinter import Tk, filedialog
from pathlib import Path

def select_file():
    root = Tk()
    root.withdraw()      # Hide the main window
    root.update()        # Required in some environments

    file_path = filedialog.askopenfilename()

    root.destroy()

    if file_path:
        return Path(file_path)
    return None

print(select_file())