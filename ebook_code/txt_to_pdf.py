import sys,os
#sys.path.insert(0, r"A:\Users\-\code")
#from utils import *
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


import os
import re
import tkinter as tk
from tkinter import filedialog
from fpdf import FPDF
root = tk.Tk()
root.withdraw()
txt_path = filedialog.askopenfilename(title="Select a TXT file", filetypes=[("Text files", "*.txt"), ("All files", "*.*")])
if txt_path:
    with open(txt_path, "r", encoding="cp1252", errors="replace") as file:
        raw_text = file.read().replace("\r\n", "\n").replace("\r", "\n")
    no_space_blanks = re.sub(r"\n[ \t]+\n", "\n\n", raw_text)
    cleaned_text = re.sub(r"\n{3,}", "\n\n", no_space_blanks)
    safe_text = cleaned_text.encode("latin-1", errors="replace").decode("latin-1")
    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.set_font("Helvetica", size=11)
    pdf.multi_cell(0, 5, safe_text)
    pdf_path = os.path.splitext(txt_path)[0] + ".pdf"
    pdf.output(pdf_path)
    print(f"Saved PDF to: {pdf_path}")
else:
    print("No file selected.")