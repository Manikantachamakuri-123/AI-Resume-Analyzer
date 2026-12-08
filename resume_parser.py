
import PyPDF2

def extract_resume_text(pdf_file):

    reader = PyPDF2.PdfReader(pdf_file)

    resume_text = ""

    for page in reader.pages:
        text = page.extract_text()

        if text:
            resume_text += text + "\n"

    return resume_text
