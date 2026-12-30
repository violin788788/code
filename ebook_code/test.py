import sys,os
#folder_utils_location = os.path.join("A:","Users","--","code")
current_directory = os.getcwd()
folder_utils_location = os.path.dirname(current_directory)
sys.path.insert(0, folder_utils_location)
from utils import *

current_directory = os.getcwd()
parent = os.path.dirname(current_directory)


print("current_directory",current_directory)
print("parent",parent)

file = select_file()