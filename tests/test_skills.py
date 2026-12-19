
from src.skills_extractor import SkillsExtractor


def test_extract_python_skill():
    extractor = SkillsExtractor()

    result = extractor.extract_skills(
        "I have experience in Python programming."
    )

    assert "programming_languages" in result
    assert "python" in result["programming_languages"]


def test_extract_multiple_skills():
    extractor = SkillsExtractor()

    result = extractor.extract_skills(
        "Python, SQL, Pandas and Flask"
    )

    all_skills = [
        skill
        for skills in result.values()
        for skill in skills
    ]

    assert "python" in all_skills
    assert "sql" in all_skills
    assert "pandas" in all_skills
    assert "flask" in all_skills


def test_empty_text_returns_no_skills():
    extractor = SkillsExtractor()

    result = extractor.extract_skills("")

    assert result == {}
