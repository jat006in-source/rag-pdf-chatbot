from pathlib import Path
import pdfplumber

def load_pdf(path, source_name=None):
    name = source_name or Path(path).name
    pages = []
    with pdfplumber.open(path) as pdf:
        for i, page in enumerate(pdf.pages, start=1):
            text = (page.extract_text() or "").strip()
            if text:
                pages.append({"text": text, "page": i, "source": name})
    if not pages:
        raise ValueError("No text found. The PDF may be a scanned image.")
    return pages