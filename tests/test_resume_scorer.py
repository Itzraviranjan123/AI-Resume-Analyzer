
from src.resume_parser import ResumeParser
from src.skills_extractor import SkillsExtractor
from src.resume_scorer import ResumeScorer


# Read Resume
with open("sample_resume.pdf", "rb") as file:
    resume_text = ResumeParser.parse_resume(file)


# Extract Skills
extractor = SkillsExtractor()
skills = extractor.extract_skills(resume_text)


# Calculate Resume Score
result = ResumeScorer.calculate_score(
    resume_text,
    skills
)


print("\n===== RESUME ANALYSIS REPORT =====\n")

print(f"Overall Resume Score: {result['score']}/100")

print("\nFeedback:")

if result["feedback"]:
    for item in result["feedback"]:
        print("-", item)
else:
    print("Great! Your resume contains all basic sections.")
