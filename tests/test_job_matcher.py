
from src.resume_parser import ResumeParser
from src.skills_extractor import SkillsExtractor
from src.job_matcher import JobMatcher


# Read Resume
with open("sample_resume.pdf", "rb") as file:
    resume_text = ResumeParser.parse_resume(file)


# Sample Job Description
job_description = """
We need a Python Developer with Python, SQL, Flask,
Django, REST APIs, Machine Learning, Pandas, NumPy,
MySQL, Git, Docker and AWS.
"""


# Extract Skills
extractor = SkillsExtractor()

resume_skills = extractor.extract_skills(resume_text)
job_skills = extractor.extract_skills(job_description)


# Calculate Text Similarity
score = JobMatcher.calculate_similarity(
    resume_text,
    job_description
)


# Calculate Skills Match
skill_result = JobMatcher.calculate_skill_match(
    resume_skills,
    job_skills
)


print("\n===== JOB MATCHING RESULT =====\n")

print(f"Text Similarity Score: {score}%")

print(
    f"Skills Match Percentage: "
    f"{skill_result['percentage']}%"
)

print("\nMatched Skills:")

for skill in skill_result["matched_skills"]:
    print("-", skill)

print("\nMissing Skills:")

for skill in skill_result["missing_skills"]:
    print("-", skill)
