import fitz  # PyMuPDF
from ebooklib import epub

def pdf_to_epub(pdf_path, epub_path, title="Converted Book", author="Unknown"):
    doc = fitz.open(pdf_path)
    book = epub.EpubBook()
    book.set_title(title)
    book.add_author(author)

    chapters = []
    for i, page in enumerate(doc):
        print("page",page,"of",len(doc))
        # Extract text as basic HTML to preserve paragraphs
        html_content = page.get_text("html")
        chapter = epub.EpubHtml(
            title=f"Page {i + 1}",
            file_name=f"page_{i + 1}.xhtml",
            content=html_content
        )
        book.add_item(chapter)
        chapters.append(chapter)

    book.toc = tuple(chapters)
    book.spine = ["nav"] + chapters
    book.add_item(epub.EpubNcx())
    book.add_item(epub.EpubNav())

    epub.write_epub(epub_path, book)

pdf_to_epub("rev.pdf", "rev.epub")
