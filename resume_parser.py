from PyPDF2 import PdfReader


def extract_text(pdf_file):
    """Read an uploaded PDF in memory and return its text. Nothing is saved to disk."""
    try:
        reader = PdfReader(pdf_file)
        if reader.is_encrypted:
            reader.decrypt("")
        text = "\n".join(page.extract_text() or "" for page in reader.pages).strip()
    except Exception:
        raise ValueError("Could not read this PDF. It may be damaged or password protected.")
    if len(text) < 50:
        raise ValueError("No readable text found. Scanned or image PDFs are not supported; "
                         "export your resume as a text PDF.")
    return text
