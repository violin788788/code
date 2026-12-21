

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

    for page_num, page in enumerate(reader.pages, start=1):
        print("working on page ",page_num)
        full_text += (page.extract_text() or "") + "\n"

    # Normalize \r\n to \n first so triple line breaks match reliably
    normalized_text = full_text.replace("\r\n", "\n")
    raw_chapters = normalized_text.split("\n\n\n")
    chapter_texts = [section.strip() for section in raw_chapters if section.strip()]

    # Fallback in case no \n\n\n delimiter was found
    if not chapter_texts and normalized_text.strip():
        chapter_texts = [normalized_text.strip()]

    book = epub.EpubBook()
    book.set_identifier(f"{base_name}-pdf-epub")
    book.set_title(base_name)
    book.set_language("en")
    book.add_author("Converted from PDF")

    chapters = []
    for idx, chunk in enumerate(chapter_texts, start=1):
        first_line = chunk.splitlines()[0].strip()
        chapter_title = first_line[:60] if first_line else f"Chapter {idx}"

        safe_html = (
            chunk.replace("&", "&amp;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
            .replace("\n", "<br/>")
        )

        chapter = epub.EpubHtml(
            title=chapter_title,
            file_name=f"chapter_{idx}.xhtml",
            lang="en",
        )
        chapter.content = f"<h1>{chapter_title}</h1><p>{safe_html}</p>"

        book.add_item(chapter)
        chapters.append(chapter)

    book.toc = tuple(chapters)
    book.add_item(epub.EpubNcx())
    book.add_item(epub.EpubNav())
    book.spine = ["nav"] + chapters

    epub.write_epub(epub_path, book)
    print(f"Saved {epub_path} with {len(chapters)} chapter(s).")
else:
    print("No file selected.")


"""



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