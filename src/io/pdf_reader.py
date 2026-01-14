from pathlib import Path
from pypdf import PdfReader

def read_pdf_text(path: Path) -> str:
    reader = PdfReader(str(path))
    pages_text = []
    for i, page in enumerate(reader.pages):
        t = page.extract_text() or ""
        pages_text.append(f"\n\n--- PAGE {i+1} ---\n{t}")
    return "\n".join(pages_text)
