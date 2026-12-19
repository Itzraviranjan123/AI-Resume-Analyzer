import streamlit as st
import pandas as pd
import plotly.express as px

from src.resume_parser import ResumeParser
from src.skills_extractor import SkillsExtractor
from src.job_matcher import JobMatcher
from src.resume_scorer import ResumeScorer
from src.recommendations import RecommendationEngine
from src.pdf_report import generate_pdf_report


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Resume Analyzer V2.0",
    page_icon="📄",
    layout="wide"
)


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.main {
    background-color: #f8fafc;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.stButton>button {
    width: 100%;
    background-color: #2563eb;
    color: white;
    border-radius: 10px;
    height: 48px;
    font-weight: bold;
    border: none;
}

.stButton>button:hover {
    background-color: #1d4ed8;
    color: white;
}

[data-testid="stMetric"] {
    background-color: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #e2e8f0;
    box-shadow: 0 2px 5px rgba(0,0,0,0.04);
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# HEADER
# ==========================================

st.title("📄 AI Resume Analyzer")

st.markdown(
    "### Intelligent Resume Analysis & Job Matching"
)

st.write(
    "Analyze your resume, discover skill gaps, "
    "and improve your job readiness."
)

st.divider()


# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("📄 Resume Analyzer")

st.sidebar.success("Version 2.0")

st.sidebar.markdown("""
### Features

- Resume Parsing
- Advanced Skill Detection
- Job Matching
- Resume Scoring
- Interactive Charts
- Skill Gap Analysis
- Downloadable Report
""")

st.sidebar.divider()

st.sidebar.caption(
    "Built with Python, Streamlit, Scikit-learn and Plotly."
)


# ==========================================
# INPUT SECTION
# ==========================================

st.header("📤 Upload Resume")

uploaded_file = st.file_uploader(
    "Upload your resume (PDF or DOCX)",
    type=["pdf", "docx"]
)

st.header("💼 Job Description")

job_description = st.text_area(
    "Paste your target job description:",
    height=220,
    placeholder="Paste the complete job description here..."
)


# ==========================================
# ANALYSIS
# ==========================================

if st.button("🚀 Analyze Resume"):

    if uploaded_file is None:

        st.error("Please upload your resume.")

    elif not job_description.strip():

        st.error("Please enter a job description.")

    else:

        try:

            with st.spinner("Analyzing your resume..."):

                # Resume Parsing
                resume_text = ResumeParser.parse_resume(
                    uploaded_file
                )

                if not resume_text.strip():
                    st.error("No readable text found in resume.")
                    st.stop()

                # Skill Extraction
                extractor = SkillsExtractor()

                resume_skills = extractor.extract_skills(
                    resume_text
                )

                job_skills = extractor.extract_skills(
                    job_description
                )

                # Text Similarity
                match_score = JobMatcher.calculate_similarity(
                    resume_text,
                    job_description
                )

                # Skill Matching
                skill_result = JobMatcher.calculate_skill_match(
                    resume_skills,
                    job_skills
                )

                missing_skills = skill_result["missing_skills"]

                # Resume Scoring
                score_result = ResumeScorer.calculate_score(
                    resume_text,
                    resume_skills
                )

                # Recommendations
                recommendations = (
                    RecommendationEngine.generate_recommendations(
                        resume_text,
                        missing_skills,
                        score_result["score"]
                    )
                )

            st.success("Resume analyzed successfully!")

            st.divider()


            # ==========================================
            # SCORE CARDS
            # ==========================================

            st.header("📊 Analysis Overview")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric(
                    "Text Similarity",
                    f"{match_score}%"
                )

            with col2:
                st.metric(
                    "Skills Match",
                    f"{skill_result['percentage']}%"
                )

            with col3:
                st.metric(
                    "Resume Score",
                    f"{score_result['score']}/100"
                )

            st.caption(
                "These are analytical indicators, not hiring probabilities."
            )

            st.divider()


            # ==========================================
            # VISUAL ANALYTICS
            # ==========================================

            st.header("📈 Visual Analytics")

            chart_col1, chart_col2 = st.columns(2)

            with chart_col1:

                st.subheader("Skills Match Distribution")

                matched_count = skill_result["total_matched"]

                missing_count = skill_result["total_required"] - matched_count

                if skill_result["total_required"] > 0:

                    pie_df = pd.DataFrame({
                        "Status": ["Matched", "Missing"],
                        "Skills": [matched_count, missing_count]
                    })

                    fig = px.pie(
                        pie_df,
                        names="Status",
                        values="Skills",
                        hole=0.55,
                        color="Status",
                        color_discrete_map={
                            "Matched": "#16a34a",
                            "Missing": "#ef4444"
                        }
                    )

                    fig.update_layout(
                        showlegend=True,
                        margin=dict(t=20, b=20, l=20, r=20)
                    )

                    st.plotly_chart(
                        fig,
                        width="stretch"
                    )

                else:
                    st.info("No job skills detected for comparison.")


            with chart_col2:

                st.subheader("Resume Score")

                score_df = pd.DataFrame({
                    "Metric": ["Resume Score", "Remaining"],
                    "Score": [
                        score_result["score"],
                        100 - score_result["score"]
                    ]
                })

                score_fig = px.bar(
                    score_df,
                    x="Metric",
                    y="Score",
                    color="Metric",
                    color_discrete_map={
                        "Resume Score": "#2563eb",
                        "Remaining": "#cbd5e1"
                    },
                    text="Score"
                )

                score_fig.update_layout(
                    showlegend=False,
                    yaxis_range=[0, 100],
                    margin=dict(t=20, b=20)
                )

                st.plotly_chart(
                    score_fig,
                    width="stretch"
                )


            # ==========================================
            # SKILL CATEGORY CHART
            # ==========================================

            st.divider()

            st.subheader("Skills by Category")

            if resume_skills:

                category_data = []

                for category, skills in resume_skills.items():

                    category_data.append({
                        "Category": category.replace(
                            "_", " "
                        ).title(),
                        "Number of Skills": len(skills)
                    })

                category_df = pd.DataFrame(category_data)

                category_fig = px.bar(
                    category_df,
                    x="Category",
                    y="Number of Skills",
                    color="Category",
                    text="Number of Skills"
                )

                category_fig.update_layout(
                    showlegend=False,
                    margin=dict(t=20, b=20)
                )

                st.plotly_chart(
                    category_fig,
                    width="stretch"
                )


            # ==========================================
            # EXTRACTED SKILLS
            # ==========================================

            st.divider()

            st.header("🧠 Extracted Resume Skills")

            if resume_skills:

                for category, skills in resume_skills.items():

                    with st.expander(
                        category.replace("_", " ").title(),
                        expanded=True
                    ):

                        st.write(", ".join(skills))

            else:
                st.warning("No matching skills found.")


            # ==========================================
            # MATCHED SKILLS
            # ==========================================

            st.divider()

            st.header("✅ Matched Skills")

            if skill_result["matched_skills"]:

                st.success(
                    ", ".join(skill_result["matched_skills"])
                )

            else:
                st.info("No matching skills found.")


            # ==========================================
            # MISSING SKILLS
            # ==========================================

            st.divider()

            st.header("❌ Missing Skills")

            if missing_skills:

                for skill in missing_skills:
                    st.write(f"- {skill}")

            else:
                st.success("No missing skills detected.")


            # ==========================================
            # SKILL MATCH PROGRESS
            # ==========================================

            st.subheader("📈 Skill Match Progress")

            st.progress(
                skill_result["percentage"] / 100
            )

            st.caption(
                f"{skill_result['total_matched']} out of "
                f"{skill_result['total_required']} detected job skills matched."
            )


            # ==========================================
            # RESUME FEEDBACK
            # ==========================================

            st.divider()

            st.header("📝 Resume Feedback")

            if score_result["feedback"]:

                for feedback in score_result["feedback"]:
                    st.warning(feedback)

            else:
                st.success("All basic resume checks passed!")


            # ==========================================
            # RECOMMENDATIONS
            # ==========================================

            st.divider()

            st.header("💡 Recommendations")

            for recommendation in recommendations:
                st.info(recommendation)


            # ==========================================
            # DOWNLOADABLE REPORT
            # ==========================================

            st.divider()

            st.header("📥 Download Analysis Report")

            report_data = {
                "Metric": [
                    "Text Similarity",
                    "Skills Match",
                    "Resume Score",
                    "Matched Skills",
                    "Missing Skills"
                ],
                "Result": [
                    f"{match_score}%",
                    f"{skill_result['percentage']}%",
                    f"{score_result['score']}/100",
                    ", ".join(skill_result["matched_skills"]),
                    ", ".join(missing_skills)
                ]
            }

            report_df = pd.DataFrame(report_data)

            csv_data = report_df.to_csv(index=False).encode("utf-8")

            st.download_button(
                label="⬇️ Download CSV Report",
                data=csv_data,
                file_name="resume_analysis_report.csv",
                mime="text/csv"
            )

            # Generate PDF report
            pdf_data = generate_pdf_report(
                resume_score=score_result["score"],
                similarity_score=match_score,
                skill_result=skill_result,
                feedback=score_result["feedback"],
                recommendations=recommendations
            )

            st.download_button(
                label="📄 Download PDF Report",
                data=pdf_data,
                file_name="resume_analysis_report.pdf",
                mime="application/pdf"
            )


            # ==========================================
            # RESUME TEXT PREVIEW
            # ==========================================

            with st.expander("📄 View Extracted Resume Text"):
                st.text(resume_text)


        except Exception as error:

            st.error(
                f"Something went wrong: {error}"
            )
