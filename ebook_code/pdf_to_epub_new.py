



import os
import tkinter as tk
from tkinter import filedialog
from pypdf import PdfReader
from ebooklib import epub

root = tk.Tk()
root.withdraw()
pdf_path = filedialog.askopenfilename(
    title="Select a PDF file",
    filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")],
)

if pdf_path:
    base_name = os.path.splitext(os.path.basename(pdf_path))[0]
    epub_path = os.path.splitext(pdf_path)[0] + ".epub"

    reader = PdfReader(pdf_path)
    full_text = ""

    count = 0
    for page in reader.pages:
        count = count + 1
        print(count)
        full_text += (page.extract_text() or "") + "\n"

    print(full_text)

    book = epub.EpubBook()
    book.set_identifier(f"{base_name}-pdf-epub")
    book.set_title(base_name)
    book.set_language("en")
    book.add_author("Converted from PDF")

    safe_html = (
        full_text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace("\n", "<br/>")
    )

    chapter = epub.EpubHtml(
        title="Full Text",
        file_name="full_text.xhtml",
        lang="en",
    )
    chapter.content = f"<h1>{base_name}</h1><p>{safe_html}</p>"

    book.add_item(chapter)
    book.toc = (chapter,)
    book.add_item(epub.EpubNcx())
    book.add_item(epub.EpubNav())
    book.spine = ["nav", chapter]

    epub.write_epub(epub_path, book)
    print(f"Saved {epub_path}")
else:
    print("No file selected.")




"""
from pypdf import PdfReader

reader = PdfReader("rev.pdf")
full_text = ""

count = 0
for page in reader.pages:
    count = count+1
    print(count)
    full_text += page.extract_text() + "\n"

print(full_text)

# --- Turn full_text into an EPUB ---
from ebooklib import epub

book = epub.EpubBook()
book.set_identifier("rev-pdf-epub")
book.set_title("rev")
book.set_language("en")
book.add_author("Converted from PDF")

safe_html = (
    full_text.replace("&", "&amp;")
    .replace("<", "&lt;")
    .replace(">", "&gt;")
    .replace("\n", "<br/>")
)

chapter = epub.EpubHtml(
    title="Full Text",
    file_name="full_text.xhtml",
    lang="en",
)
chapter.content = f"<h1>rev</h1><p>{safe_html}</p>"

book.add_item(chapter)
book.toc = (chapter,)
book.add_item(epub.EpubNcx())
book.add_item(epub.EpubNav())
book.spine = ["nav", chapter]

epub.write_epub("rev.epub", book)
print("Saved rev.epub")

"""