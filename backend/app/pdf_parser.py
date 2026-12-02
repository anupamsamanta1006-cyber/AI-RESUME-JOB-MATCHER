import fitz


def extract_text_from_pdf(pdf_bytes: bytes) -> str:
    """
    Extract text from a PDF resume.
    """

    text = ""

    # Open the PDF from the uploaded bytes
    pdf_document = fitz.open(
        stream=pdf_bytes,
        filetype="pdf"
    )

    # Read every page
    for page in pdf_document:
        text += page.get_text() + "\n"

    pdf_document.close()

    # Remove unnecessary spaces
    text = text.strip()

    return text