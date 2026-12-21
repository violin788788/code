from __future__ import annotations

import html
from pathlib import Path
from ebooklib import epub

try:
    import tkinter as tk
    from tkinter import filedialog
except Exception:
    tk = None
    filedialog = None


def select_file(
    title: str,
    filetypes: list[tuple[str, str]],
    prompt_text: str,
    initial_dir: Path | None = None,
) -> Path | None:
    """Open a file dialog starting in initial_dir, with a terminal fallback."""
    start_dir = str(initial_dir if initial_dir else Path.cwd())

    if tk is not None and filedialog is not None:
        try:
            root = tk.Tk()
            root.withdraw()
            root.attributes("-topmost", True)

            selected = filedialog.askopenfilename(
                title=title,
                initialdir=start_dir,
                filetypes=filetypes,
            )
            root.destroy()
            return Path(selected) if selected else None
        except Exception:
            pass

    raw_path = input(prompt_text).strip().strip('"').strip("'")
    if not raw_path:
        return None
    return Path(raw_path).expanduser().resolve()


def select_txt_file() -> Path | None:
    return select_file(
        title="Select a TXT file",
        filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
        prompt_text="Enter the path to the TXT file (or press Enter to cancel): ",
        initial_dir=Path.cwd(),
    )


def select_cover_image(initial_dir: Path | None = None) -> Path | None:
    return select_file(
        title="Select a cover image (optional)",
        filetypes=[
            ("Image files", "*.jpg *.jpeg *.png *.webp *.gif"),
            ("JPEG files", "*.jpg *.jpeg"),
            ("PNG files", "*.png"),
            ("All files", "*.*"),
        ],
        prompt_text="Enter the path to a cover image, or press Enter to skip: ",
        initial_dir=initial_dir,
    )


def convert_txt_to_epub(txt_path: Path, cover_path: Path | None = None) -> Path:
    """Split text on \\n\\n into chapters and write an .epub file."""
    raw_text = txt_path.read_text(encoding="utf-8")
    raw_text = raw_text.replace("Machine Translated by Google", "")
    raw_chunks = [chunk.strip() for chunk in raw_text.split("\n\n") if chunk.strip()]

    book = epub.EpubBook()
    book.set_identifier(f"urn:uuid:{txt_path.stem}")
    book.set_title(txt_path.stem)
    book.set_language("en")

    if cover_path is not None:
        if not cover_path.exists() or not cover_path.is_file():
            print(f"Cover image not found ({cover_path}), skipping cover.")
        else:
            ext = cover_path.suffix.lower()
            cover_filename = f"cover{ext if ext in {'.jpg', '.jpeg', '.png', '.webp', '.gif'} else '.jpg'}"
            book.set_cover(cover_filename, cover_path.read_bytes())

    epub_chapters = []
    total_chapters = len(raw_chunks)

    for index, chunk in enumerate(raw_chunks, start=1):
        print(f"Building chapter {index} of {total_chapters}...")
        title = f"Chapter {index}"
        filename = f"chap_{index:04d}.xhtml"

        lines = [line.strip() for line in chunk.splitlines() if line.strip()]
        paragraphs_html = "".join(f"<p>{html.escape(line)}</p>" for line in lines)

        chapter = epub.EpubHtml(title=title, file_name=filename, lang="en")
        chapter.content = f"<h1>{html.escape(title)}</h1>{paragraphs_html}"

        book.add_item(chapter)
        epub_chapters.append(chapter)

    book.toc = tuple(epub_chapters)
    book.add_item(epub.EpubNcx())
    book.add_item(epub.EpubNav())
    book.spine = ["nav"] + epub_chapters

    output_path = txt_path.with_suffix(".epub")
    epub.write_epub(str(output_path), book)
    return output_path


def main() -> None:
    txt_path = select_txt_file()
    if not txt_path:
        print("No file selected. Exiting.")
        return

    if not txt_path.exists() or not txt_path.is_file():
        print(f"File not found: {txt_path}")
        return

    cover_path = select_cover_image(initial_dir=txt_path.parent)

    try:
        output_path = convert_txt_to_epub(txt_path, cover_path=cover_path)
    except Exception as exc:
        print(f"Error converting TXT to EPUB: {exc}")
        return

    print(f"Saved EPUB to: {output_path}")


if __name__ == "__main__":
    main()


"""
from __future__ import annotations

import html
from pathlib import Path
from ebooklib import epub

try:
    import tkinter as tk
    from tkinter import filedialog
except Exception:
    tk = None
    filedialog = None


def select_txt_file() -> Path | None:
    if tk is not None and filedialog is not None:
        try:
            root = tk.Tk()
            root.withdraw()
            root.attributes("-topmost", True)

            selected = filedialog.askopenfilename(
                title="Select a TXT file",
                initialdir=str(Path.cwd()),
                filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
            )
            root.destroy()
            return Path(selected) if selected else None
        except Exception:
            pass

    raw_path = input("Enter the path to the TXT file (or press Enter to cancel): ").strip().strip('"').strip("'")
    if not raw_path:
        return None
    return Path(raw_path).expanduser().resolve()


def convert_txt_to_epub(txt_path: Path) -> Path:
  
    raw_text = txt_path.read_text(encoding="utf-8")
    #replace "Machine Translated by Google" with ""
    raw_chunks = [chunk.strip() for chunk in raw_text.split("\n\n") if chunk.strip()]

    book = epub.EpubBook()
    book.set_identifier(f"urn:uuid:{txt_path.stem}")
    book.set_title(txt_path.stem)
    book.set_language("en")

    epub_chapters = []
    total_chapters = len(raw_chunks)

    for index, chunk in enumerate(raw_chunks, start=1):
        print(f"Building chapter {index} of {total_chapters}...")
        title = f"Chapter {index}"
        filename = f"chap_{index:04d}.xhtml"

        lines = [line.strip() for line in chunk.splitlines() if line.strip()]
        paragraphs_html = "".join(f"<p>{html.escape(line)}</p>" for line in lines)

        chapter = epub.EpubHtml(title=title, file_name=filename, lang="en")
        chapter.content = f"<h1>{html.escape(title)}</h1>{paragraphs_html}"

        book.add_item(chapter)
        epub_chapters.append(chapter)

    book.toc = tuple(epub_chapters)
    book.add_item(epub.EpubNcx())
    book.add_item(epub.EpubNav())
    book.spine = ["nav"] + epub_chapters

    output_path = txt_path.with_suffix(".epub")
    epub.write_epub(str(output_path), book)
    return output_path


def main() -> None:
    txt_path = select_txt_file()
    if not txt_path:
        print("No file selected. Exiting.")
        return

    if not txt_path.exists() or not txt_path.is_file():
        print(f"File not found: {txt_path}")
        return

    try:
        output_path = convert_txt_to_epub(txt_path)
    except Exception as exc:
        print(f"Error converting TXT to EPUB: {exc}")
        return

    print(f"Saved EPUB to: {output_path}")


if __name__ == "__main__":
    main()
    """