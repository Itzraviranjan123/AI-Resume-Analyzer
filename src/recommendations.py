
class RecommendationEngine:

    @staticmethod
    def generate_recommendations(
        resume_text,
        missing_skills,
        score
    ):

        recommendations = []

        text = resume_text.lower()

        # 1. Missing Skills Recommendations
        if missing_skills:
            recommendations.append(
                "Learn and add these relevant missing skills: "
                + ", ".join(missing_skills)
            )

        # 2. Project Recommendations
        if "projects" not in text:
            recommendations.append(
                "Add practical projects to demonstrate your skills."
            )

        # 3. Experience Recommendations
        if "experience" not in text and "intern" not in text:
            recommendations.append(
                "Add internship or work experience if available."
            )

        # 4. Education Recommendations
        if "education" not in text:
            recommendations.append(
                "Include a proper education section."
            )

        # 5. Resume Score Recommendations
        if score < 50:
            recommendations.append(
                "Improve your resume by adding relevant skills, "
                "projects and experience."
            )

        elif score < 75:
            recommendations.append(
                "Your resume is progressing well. "
                "Add more relevant details and improve project descriptions."
            )

        else:
            recommendations.append(
                "Your resume has a good basic structure. "
                "Focus on tailoring it to each job description."
            )

        return recommendations
