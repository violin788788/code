

import sys,os
current_directory = os.getcwd()
folder_utils_location = os.path.dirname(current_directory)
sys.path.insert(0, folder_utils_location)
from utils import *

import fitz
import os
import re

def pdf_to_txt(pdf_path):
    base, _ = os.path.splitext(pdf_path)
    txt_path = base + ".txt"

    doc = fitz.open(pdf_path)
    text = ""

    for page in doc:
        blocks = page.get_text("blocks")
        print(page)
        for b in blocks:
            text += b[4] + "\n"

    with open(txt_path, "w", encoding="utf-8") as f:
        f.write(text)

    return txt_path


#file = select_pdf_file()
pdf_file = select_file("pdf_file")
output_file = pdf_to_txt(pdf_file)
#output = pdf_to_txt("pdf-erzberger.pdf")
print("Saved as:", output_file)