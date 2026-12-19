from src.resume_parser import ResumeParser
from src.skills_extractor import SkillsExtractor

with open("sample_resume.pdf", "rb") as file:

    resume_text = ResumeParser.parse_resume(file)

extractor = SkillsExtractor()

skills = extractor.extract_skills(resume_text)

print("\n===== EXTRACTED RESUME SKILLS =====\n")

for category, skill_list in skills.items():

    print(category.upper())

    for skill in skill_list:
        print("-", skill)