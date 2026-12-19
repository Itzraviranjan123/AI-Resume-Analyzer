
import json
import re
from pathlib import Path


class SkillsExtractor:

    def __init__(self, skills_file="data/skills.json"):

        path = Path(skills_file)

        with path.open("r", encoding="utf-8") as file:
            self.skills = json.load(file)

        # Skill aliases
        self.aliases = {
            "object oriented programming": "oop",
            "object-oriented programming": "oop",
            "machine learning": "machine learning",
            "artificial intelligence": "artificial intelligence",
            "powerbi": "power bi",
            "scikit learn": "scikit-learn",
            "rest api": "rest apis",
            "restful api": "rest apis",
            "postgres": "postgresql",
            "js": "javascript",
            "ml": "machine learning",
            "ai": "artificial intelligence"
        }

    def normalize_text(self, text):

        text = text.lower()

        text = re.sub(
            r'http\S+|www\S+',
            ' ',
            text
        )

        text = re.sub(
            r'[^a-z0-9+#.\s-]',
            ' ',
            text
        )

        text = re.sub(
            r'\s+',
            ' ',
            text
        )

        return text.strip()

    def extract_skills(self, text):

        text = self.normalize_text(text)

        extracted = {}

        # Apply aliases
        for alias, standard_skill in self.aliases.items():

            pattern = (
                r'(?<![a-z0-9])'
                + re.escape(alias)
                + r'(?![a-z0-9])'
            )

            if re.search(pattern, text):

                text += " " + standard_skill

        # Search skills category-wise
        for category, skill_list in self.skills.items():

            found = []

            for skill in skill_list:

                pattern = (
                    r'(?<![a-z0-9])'
                    + re.escape(skill.lower())
                    + r'(?![a-z0-9])'
                )

                if re.search(pattern, text):

                    if skill not in found:
                        found.append(skill)

            if found:
                extracted[category] = sorted(found)

        return extracted
