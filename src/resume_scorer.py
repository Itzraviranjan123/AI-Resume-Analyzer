
class ResumeScorer:

    @staticmethod
    def calculate_score(resume_text, extracted_skills):

        score = 0
        feedback = []

        text = resume_text.lower()

        # 1. Skills Score (40 Marks)
        total_skills = sum(
            len(skills)
            for skills in extracted_skills.values()
        )

        if total_skills >= 10:
            score += 40
        elif total_skills >= 7:
            score += 30
        elif total_skills >= 4:
            score += 20
        else:
            score += 10
            feedback.append("Add more relevant technical skills.")

        # 2. Education Score (15 Marks)
        if "education" in text:
            score += 15
        else:
            feedback.append("Add an Education section.")

        # 3. Experience Score (15 Marks)
        if "experience" in text or "intern" in text:
            score += 15
        else:
            feedback.append("Add internship or experience details.")

        # 4. Projects Score (20 Marks)
        if "projects" in text:
            score += 20
        else:
            feedback.append("Add relevant projects.")

        # 5. Contact Details Score (10 Marks)
        if "@" in text and any(
            digit.isdigit() for digit in text
        ):
            score += 10
        else:
            feedback.append("Add valid email and phone details.")

        return {
            "score": score,
            "feedback": feedback
        }
