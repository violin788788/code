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