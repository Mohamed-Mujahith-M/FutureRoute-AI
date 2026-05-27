import PyPDF2

def extract_text_from_pdf(file):

    text = ""

    pdf_reader = PyPDF2.PdfReader(file.file)

    for page in pdf_reader.pages:

        extracted = page.extract_text()

        if extracted:
            text += extracted

    return text.lower()