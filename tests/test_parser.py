
from src.resume_parser import ResumeParser

with open("sample_resume.pdf", "rb") as file:

    text = ResumeParser.parse_resume(file)

    print("\n RESUME TEXT EXTRACTED SUCCESSFULLY!\n")

    print(text)
