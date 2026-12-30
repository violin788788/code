
#from utils import *
from pathlib import Path
import sys,os,math,subprocess
import sys,pyperclip,time
from pathlib import Path

def identify_os():
    #operating_system = identify_os()
    import platform
    #current_operating_system = identify_os()
    system_name = platform.system()
    return system_name

operating_system = identify_os()
if "Windows" in operating_system:
    import pyautogui


"""
def show(value):
    #show(epub_file)
    for name, val in globals().items():
        if val is value:
            print(f"{name} = {value}")
            return
    print(value)
"""





def get_current_file():
    #current_file = get_current_file()
    current_file = os.path.basename(__file__)
    return current_file    



def select_folder():
     #folder = select_folder()
    import tkinter as tk
    from tkinter import filedialog
    #folder = select_folder()
    root = tk.Tk()
    root.withdraw()  # hide the empty Tk window

    folder_path = filedialog.askdirectory(
        title="Select a folder"
    )

    return folder_path

    """
def select_file():
    #file = select_file()
    import tkinter as tk
    from tkinter import filedialog    
    root = tk.Tk()
    root.withdraw()  # hide the main window

    file_path = filedialog.askopenfilename(
        title="Select a file",
        filetypes=[("All files", "*.*")]  # you can filter types here
    )

    return file_path
    """


def get_drive():
    #drive = get_drive()
    import os
    drive = os.path.splitdrive(os.getcwd())[0]
    print(drive)
    return drive


def read_txt(file_path):
    #read_txt("song.txt")
    #text = read_txt("file.txt")
    # Add encoding='utf-8' here:
    with open(file_path, 'r', encoding='utf-8') as file:
        content = file.read()
    return content
    #A:\Users\-\code\utils.py

def open_browser_to_url(browser, bits,wait_time,url):
    #open_browser_to_url("firefox", 64,2,"www.pythonanywhere.com")
    import pyautogui
    drive = "A:"
    if bits == 32:
        program_files = "Program Files (x86)"
    elif bits == 64:
        program_files = "Program Files"
    else:
        print("Invalid bit size. Choose 32 or 64.")
        return
    browser = browser.lower()
    if "chrome" in browser:
        chrome_location = f"{drive}\\{program_files}\\Google\\Chrome\\Application\\chrome.exe"
        print(f"Launching Chrome from: {chrome_location}")
        os.startfile(chrome_location)
    elif "firefox" in browser:
        firefox_location = f"{drive}\\{program_files}\\Mozilla Firefox\\private_browsing.exe"
        print(f"Launching Firefox from: {firefox_location}")
        os.startfile(firefox_location)
    else:
        print(f"Browser '{browser}' not recognized.")
    pyperclip.copy(url)
    time.sleep(wait_time)
    pyautogui.hotkey("alt", "d")    
    pyautogui.hotkey("ctrl", "v")  
    pyautogui.press('enter') 

      

def click_buttons(array):
    #click_buttons(["esc","tab","enter"])
    import pyautogui
    for a in range(0,len(array)):
       pyautogui.press(array[a])  

def print_array(array):
    #print_array(array)
    for a,val in enumerate(array):
        print(a,val)


def navigate_to_window(window_contains):
    #navigate_to_window("meow")
    import win32gui
    import win32con
    #navigate_to_window("Google Accounts")
    windows = []
    def enum_handler(hwnd, ctx):
        if win32gui.IsWindowVisible(hwnd) and win32gui.GetWindowText(hwnd):
            windows.append((hwnd, win32gui.GetWindowText(hwnd)))
    win32gui.EnumWindows(enum_handler, None)
    print_array(windows)
    for hwnd, title in windows:
        if window_contains in title:
            print(f"\nSwitching to: {title} (Handle: {hwnd})")
            # Restore window if minimized
            win32gui.ShowWindow(hwnd, win32con.SW_RESTORE)
            # Bring to foreground
            win32gui.SetForegroundWindow(hwnd)
            break


def paste_text(text):
    import pyautogui
    #paste_text("meow")
    pyperclip.copy(text)
    pyautogui.hotkey("ctrl", "v")  
    #pyautogui.press('enter') 


def nav_to_window(window_iden):
  import pygetwindow as gw
  #nav_to_window("cmd")
  # Find all windows that contain "Play Books" in their title
  windows = gw.getWindowsWithTitle(window_iden)
  if windows:
      # Select the first matching window
      play_books_window = windows[0]
      # Unminimize if it's minimized, then bring to the front
      if play_books_window.isMinimized:
          play_books_window.restore()
      play_books_window.activate()
      print(f"Navigated to: {play_books_window.title}")
  else:
      print("No window with "+window_iden+" found.")


def select_file():
    #file = select_file()
    current_operating_system = identify_os()
    if "Linux" in current_operating_system:
        file_path = input("enter file = ")
    if "Windows" in current_operating_system:
        from tkinter import Tk, filedialog
        from pathlib import Path    
        root = Tk()
        root.withdraw()      # Hide the main window
        root.update()        # Required in some environments
        file_path = filedialog.askopenfilename()
        root.destroy()
        #if file_path:
        #    return Path(file_path)
        #return None
    print("file_path=",file_path)
    return file_path