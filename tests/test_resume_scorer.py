
from src.resume_scorer import ResumeScorer


def test_resume_score_with_all_sections():
    resume_text = """
    Education
    Experience
    Projects
    Email: test@example.com
    Phone: 9876543210
    """

    skills = {
        "programming_languages": [
            "python", "java", "sql", "c++",
            "javascript", "php", "ruby",
            "go", "rust", "typescript"
        ]
    }

    result = ResumeScorer.calculate_score(
        resume_text,
        skills
    )

    assert result["score"] == 100
    assert result["feedback"] == []


def test_resume_score_with_missing_sections():
    result = ResumeScorer.calculate_score(
        "Hello, I am a student.",
        {}
    )

    assert 0 <= result["score"] <= 100
    assert len(result["feedback"]) > 0


def test_resume_score_without_skills():
    result = ResumeScorer.calculate_score(
        "Education Experience Projects",
        {}
    )

    assert result["score"] == 60
    assert "Add more relevant technical skills." in result["feedback"]
