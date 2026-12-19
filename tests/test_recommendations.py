
from src.resume_parser import ResumeParser
from src.skills_extractor import SkillsExtractor
from src.job_matcher import JobMatcher
from src.resume_scorer import ResumeScorer
from src.recommendations import RecommendationEngine


# Read Resume
with open("sample_resume.pdf", "rb") as file:
    resume_text = ResumeParser.parse_resume(file)


# Extract Resume Skills
extractor = SkillsExtractor()
resume_skills = extractor.extract_skills(resume_text)


# Sample Job Description
job_description = """
We need a Python Developer with Python, SQL, Flask,
Django, REST APIs, Machine Learning, Pandas, NumPy,
MySQL, Git, Docker and AWS.
"""


# Extract Job Skills
job_skills = extractor.extract_skills(job_description)


# Find Missing Skills
missing_skills = JobMatcher.find_missing_skills(
    resume_skills,
    job_skills
)


# Calculate Resume Score
result = ResumeScorer.calculate_score(
    resume_text,
    resume_skills
)


# Generate Recommendations
recommendations = RecommendationEngine.generate_recommendations(
    resume_text,
    missing_skills,
    result["score"]
)


print("\n===== RESUME RECOMMENDATIONS =====\n")

for index, recommendation in enumerate(
    recommendations, start=1
):
    print(f"{index}. {recommendation}")
