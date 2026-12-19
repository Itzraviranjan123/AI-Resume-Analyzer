
from PyPDF2 import PdfReader
from docx import Document


class ResumeParser:

    @staticmethod
    def extract_pdf(file):

        reader = PdfReader(file)

        if reader.is_encrypted:
            raise ValueError("Encrypted PDF is not supported")

        text = []

        for page in reader.pages:

            page_text = page.extract_text() or ""

            text.append(page_text)

        return "\n".join(text)

    @staticmethod
    def extract_docx(file):

        document = Document(file)

        paragraphs = [
            paragraph.text
            for paragraph in document.paragraphs
            if paragraph.text.strip()
        ]

        return "\n".join(paragraphs)

    @classmethod
    def parse_resume(cls, file):

        filename = file.name.lower()

        if filename.endswith(".pdf"):

            return cls.extract_pdf(file)

        elif filename.endswith(".docx"):

            return cls.extract_docx(file)

        else:

            raise ValueError(
                "Only PDF and DOCX files are supported"
            )
