
from src.job_matcher import JobMatcher


def test_text_similarity():
    score = JobMatcher.calculate_similarity(
        "Python developer with SQL skills",
        "Python developer with SQL experience"
    )

    assert 0 <= score <= 100
    assert score > 0


def test_skill_match_percentage():
    resume_skills = {
        "programming_languages": ["python", "sql"]
    }

    job_skills = {
        "programming_languages": ["python", "java", "sql"]
    }

    result = JobMatcher.calculate_skill_match(
        resume_skills,
        job_skills
    )

    assert result["percentage"] == 66.67
    assert result["total_required"] == 3
    assert result["total_matched"] == 2


def test_missing_skills():
    resume_skills = {
        "programming_languages": ["python"]
    }

    job_skills = {
        "programming_languages": ["python", "java"]
    }

    missing = JobMatcher.find_missing_skills(
        resume_skills,
        job_skills
    )

    assert missing == ["java"]


def test_empty_job_skills():
    result = JobMatcher.calculate_skill_match(
        {"programming_languages": ["python"]},
        {}
    )

    assert result["percentage"] == 0
    assert result["missing_skills"] == []
