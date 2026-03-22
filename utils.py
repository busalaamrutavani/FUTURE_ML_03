import PyPDF2
import io

def extract_text_from_pdf(pdf_file):
    """
    Extracts text from a PDF file-like object.
    """
    try:
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        text = ""
        for page in pdf_reader.pages:
            content = page.extract_text()
            if content:
                text += content + "\n"
        return text.strip()
    except Exception as e:
        return f"Error extracting PDF: {str(e)}"
