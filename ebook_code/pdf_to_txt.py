from __future__ import annotations

from pathlib import Path
from pypdf import PdfReader

try:
    import tkinter as tk
    from tkinter import filedialog
except Exception:
    tk = None
    filedialog = None


def select_pdf_file() -> Path | None:
    """Open a file dialog starting in the current directory, with a terminal fallback."""
    if tk is not None and filedialog is not None:
        try:
            root = tk.Tk()
            root.withdraw()
            root.attributes("-topmost", True)

            selected = filedialog.askopenfilename(
                title="Select a PDF file",
                initialdir=str(Path.cwd()),
                filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")],
            )
            root.destroy()
            return Path(selected) if selected else None
        except Exception:
            pass

    raw_path = input("Enter the path to the PDF file (or press Enter to cancel): ").strip().strip('"').strip("'")
    if not raw_path:
        return None
    return Path(raw_path).expanduser().resolve()


def convert_pdf_to_text(pdf_path: Path) -> Path:
    """Extract text from all pages of a PDF and save as a .txt file."""
    reader = PdfReader(str(pdf_path))
    if reader.is_encrypted:
        reader.decrypt("")

    total_pages = len(reader.pages)
    pages_text = []

    for index, page in enumerate(reader.pages, start=1):
        print(f"Processing page {index} of {total_pages}...")
        extracted = page.extract_text() or ""
        pages_text.append(f"--- Page {index} ---\n{extracted.strip()}")

    output_path = pdf_path.with_suffix(".txt")
    output_path.write_text("\n\n".join(pages_text), encoding="utf-8")
    return output_path


def main() -> None:
    pdf_path = select_pdf_file()
    if not pdf_path:
        print("No file selected. Exiting.")
        return

    if not pdf_path.exists() or not pdf_path.is_file():
        print(f"File not found: {pdf_path}")
        return

    try:
        output_path = convert_pdf_to_text(pdf_path)
    except Exception as exc:
        print(f"Error converting PDF: {exc}")
        return

    print(f"Saved converted file to: {output_path}")


if __name__ == "__main__":
    main()