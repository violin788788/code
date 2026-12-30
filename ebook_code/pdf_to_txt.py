
import sys,os
#folder_utils_location = os.path.join("A:","Users","--","code")
folder_utils_location = r"A:\Users\--\code"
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
        print(page)
        raw = page.get_text("text")
        text += raw + "\n"
    # Fix spaced-out characters: "t h i s" → "this"
    cleaned = re.sub(r"(?<=\w)\s(?=\w)", "", text)
    # Collapse excessive whitespace between words
    cleaned = re.sub(r"\s{2,}", " ", cleaned)
    with open(txt_path, "w", encoding="utf-8") as f:
        f.write(cleaned)

    return txt_path


#file = select_pdf_file()
file = select_file()
output = pdf_to_txt(file)
#output = pdf_to_txt("pdf-erzberger.pdf")
print("Saved as:", output)