
import pytest
from src.resume_parser import ResumeParser


def test_parser_rejects_unsupported_file():
    class FakeFile:
        name = "resume.txt"

    with pytest.raises(ValueError):
        ResumeParser.parse_resume(FakeFile())
