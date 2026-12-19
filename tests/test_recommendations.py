
from src.recommendations import RecommendationEngine


def test_missing_skills_recommendation():
    result = RecommendationEngine.generate_recommendations(
        "Education Experience Projects",
        ["python", "docker"],
        80
    )

    assert any(
        "python" in item and "docker" in item
        for item in result
    )


def test_missing_projects_recommendation():
    result = RecommendationEngine.generate_recommendations(
        "Education Experience",
        [],
        80
    )

    assert any("projects" in item.lower() for item in result)


def test_low_score_recommendation():
    result = RecommendationEngine.generate_recommendations(
        "Education Experience Projects",
        [],
        30
    )

    assert any("improve your resume" in item.lower() for item in result)


def test_high_score_recommendation():
    result = RecommendationEngine.generate_recommendations(
        "Education Experience Projects",
        [],
        90
    )

    assert any("good basic structure" in item.lower() for item in result)
