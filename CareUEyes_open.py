

import sys,os
current_directory = os.getcwd()
folder_utils_location = os.path.dirname(current_directory)
sys.path.insert(0, folder_utils_location)
from utils import *

import pyautogui, time

pyautogui.hotkey('win', 'm')
time.sleep(0.3)

pyautogui.press('tab', presses=1)
time.sleep(1)
pyautogui.press('tab', presses=1)
time.sleep(0.2)

pyautogui.press('enter')
time.sleep(0.2)

pyautogui.press('up', presses=4)
time.sleep(0.2)

pyautogui.hotkey('shift', 'f10')