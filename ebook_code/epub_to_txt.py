from pathlib import Path
from typing import Optional
import tkinter as tk
from tkinter import filedialog
from bs4 import BeautifulSoup
import ebooklib
from ebooklib import epub


def select_epub_file() -> Optional[str]:
    root = tk.Tk()
    root.withdraw()  # Hide the empty root window
    root.attributes("-topmost", True)  # Bring the dialog to the front

    file_path = filedialog.askopenfilename(
        title="Select an EPUB file to convert",
        filetypes=[("EPUB files", "*.epub"), ("All files", "*.*")],
    )

    root.destroy()
    return file_path or None


def epub_to_txt(epub_path: str, txt_path: Optional[str] = None) -> Path:
    source = Path(epub_path)
    target = Path(txt_path) if txt_path else source.with_suffix(".txt")

    book = epub.read_epub(str(source))
    chapters = []

    for item in book.get_items_of_type(ebooklib.ITEM_DOCUMENT):
        soup = BeautifulSoup(item.get_body_content(), "html.parser")

        for tag in soup(["script", "style"]):
            tag.decompose()

        text = soup.get_text(separator="\n")
        lines = [line.strip() for line in text.splitlines()]
        cleaned = "\n".join(line for line in lines if line)

        if cleaned:
            chapters.append(cleaned)

    output = "\n\n---\n\n".join(chapters)
    target.write_text(output, encoding="utf-8")
    return target


if __name__ == "__main__":
    selected_epub = select_epub_file()
    if not selected_epub:
        print("No file selected. Exiting.")
    else:
        saved_file = epub_to_txt(selected_epub)
        print(f"Saved text file to: {saved_file}")