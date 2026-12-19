
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class JobMatcher:

    @staticmethod
    def calculate_similarity(resume_text, job_description):

        documents = [resume_text, job_description]

        vectorizer = TfidfVectorizer(
            stop_words="english",
            ngram_range=(1, 2),
            sublinear_tf=True
        )

        tfidf_matrix = vectorizer.fit_transform(documents)

        similarity = cosine_similarity(
            tfidf_matrix[0:1],
            tfidf_matrix[1:2]
        )[0][0]

        return round(similarity * 100, 2)

    @staticmethod
    def calculate_skill_match(resume_skills, job_skills):

        resume_skill_set = {
            skill.lower()
            for skills in resume_skills.values()
            for skill in skills
        }

        job_skill_set = {
            skill.lower()
            for skills in job_skills.values()
            for skill in skills
        }

        if not job_skill_set:
            return {
                "percentage": 0,
                "matched_skills": [],
                "missing_skills": [],
                "total_required": 0,
                "total_matched": 0
            }

        matched = resume_skill_set & job_skill_set
        missing = job_skill_set - resume_skill_set

        percentage = (
            len(matched) / len(job_skill_set)
        ) * 100

        return {
            "percentage": round(percentage, 2),
            "matched_skills": sorted(matched),
            "missing_skills": sorted(missing),
            "total_required": len(job_skill_set),
            "total_matched": len(matched)
        }

    @staticmethod
    def find_missing_skills(resume_skills, job_skills):

        result = JobMatcher.calculate_skill_match(
            resume_skills,
            job_skills
        )

        return result["missing_skills"]
