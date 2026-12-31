import sys, os
current_directory = os.getcwd()
folder_utils_location = os.path.dirname(current_directory)
sys.path.insert(0, folder_utils_location)
from utils import *

import pytesseract
from PIL import Image
import glob
import os

# Tell pytesseract where Tesseract is installed
pytesseract.pytesseract.tesseract_cmd = r"A:\Program Files (x86)\Tesseract-OCR\tesseract.exe"

folder = select_folder()

output_file = folder + ".txt"

all_text = []

# Process all PNG/JPG/JPEG images
for file in glob.glob(os.path.join(folder, "*")):
    if file.lower().endswith((".png", ".jpg", ".jpeg")):
        print(f"OCR: {file}")
        img = Image.open(file)
        text = pytesseract.image_to_string(img)
        all_text.append(f"--- {os.path.basename(file)} ---\n{text}\n")

# Save everything to a text file
with open(output_file, "w", encoding="utf-8") as f:
    f.write("\n".join(all_text))

print("Done. Text saved to", output_file)