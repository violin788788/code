import sys,os
current_directory = os.getcwd()
folder_utils_location = os.path.dirname(current_directory)
sys.path.insert(0, folder_utils_location)
from utils import *


from ebooklib import epub

txt_file = select_file("txt_file")
epub_file = txt_file.replace(".txt", ".epub")
cover_image = select_file("cover_image")

text = open(txt_file, encoding="utf-8", errors="replace").read()
chunks = [text[i:i + 9000] for i in range(0, len(text), 9000)]

book = epub.EpubBook()
book.set_title(txt_file.split("/")[-1].replace(".txt", ""))
book.toc = []
book.spine = ["nav"]

if cover_image:
    cover_name = os.path.basename(cover_image)
    with open(cover_image, "rb") as f:
        book.set_cover(cover_name, f.read())

for i, chunk in enumerate(chunks, 1):
    c = epub.EpubHtml(title=f"Chapter {i}", file_name=f"c{i}.xhtml")
    c.content = f"<h1>Chapter {i}</h1>" + "".join(f"<p>{p}</p>" for p in chunk.splitlines() if p.strip())
    book.add_item(c)
    book.toc.append(c)
    book.spine.append(c)

book.add_item(epub.EpubNcx())
book.add_item(epub.EpubNav())
epub.write_epub(epub_file, book)
print("created",epub_file)
