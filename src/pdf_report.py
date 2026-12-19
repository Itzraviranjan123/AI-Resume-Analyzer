
from io import BytesIO

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    HRFlowable
)


def generate_pdf_report(
    resume_score,
    similarity_score,
    skill_result,
    feedback=None,
    recommendations=None
):
    """Generate a downloadable PDF resume analysis report."""

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=45,
        leftMargin=45,
        topMargin=45,
        bottomMargin=45
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        fontSize=22,
        textColor=colors.HexColor("#1E3A8A"),
        alignment=TA_CENTER,
        spaceAfter=8
    )

    heading_style = ParagraphStyle(
        "SectionHeading",
        parent=styles["Heading2"],
        fontSize=13,
        textColor=colors.HexColor("#1E3A8A"),
        spaceBefore=14,
        spaceAfter=8
    )

    normal_style = styles["BodyText"]

    story = []

    # Title
    story.append(Paragraph("AI Resume Analyzer", title_style))
    story.append(
        Paragraph("Resume Analysis Report", styles["Heading3"])
    )
    story.append(Spacer(1, 12))

    story.append(HRFlowable(
        width="100%",
        thickness=1,
        color=colors.HexColor("#CBD5E1")
    ))

    # Analysis scores
    story.append(
        Paragraph("Analysis Overview", heading_style)
    )

    matched_count = len(skill_result.get("matched_skills", []))
    missing_count = len(skill_result.get("missing_skills", []))
    match_percentage = skill_result.get("percentage", 0)

    score_data = [
        ["Metric", "Result"],
        ["Resume Score", f"{resume_score}/100"],
        ["Text Similarity", f"{similarity_score}%"],
        ["Skills Match", f"{match_percentage}%"],
        ["Matched Skills", str(matched_count)],
        ["Missing Skills", str(missing_count)]
    ]

    score_table = Table(
        score_data,
        colWidths=[3.2 * inch, 2.2 * inch]
    )

    score_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1E3A8A")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
        ("PADDING", (0, 0), (-1, -1), 9),
        ("BACKGROUND", (0, 1), (-1, -1), colors.HexColor("#F1F5F9"))
    ]))

    story.append(score_table)
    story.append(Spacer(1, 12))

    # Matched skills
    story.append(
        Paragraph("Matched Skills", heading_style)
    )

    matched_skills = skill_result.get("matched_skills", [])

    if matched_skills:
        story.append(
            Paragraph(", ".join(matched_skills), normal_style)
        )
    else:
        story.append(
            Paragraph("No matching skills found.", normal_style)
        )

    # Missing skills
    story.append(
        Paragraph("Missing Skills", heading_style)
    )

    missing_skills = skill_result.get("missing_skills", [])

    if missing_skills:
        story.append(
            Paragraph(", ".join(missing_skills), normal_style)
        )
    else:
        story.append(
            Paragraph("No missing skills identified.", normal_style)
        )

    # Feedback
    story.append(
        Paragraph("Resume Feedback", heading_style)
    )

    if feedback:
        for item in feedback:
            story.append(
                Paragraph(f"• {item}", normal_style)
            )
            story.append(Spacer(1, 4))
    else:
        story.append(
            Paragraph("No additional feedback available.", normal_style)
        )

    # Recommendations
    story.append(
        Paragraph("Recommendations", heading_style)
    )

    if recommendations:
        if isinstance(recommendations, (list, tuple)):
            recommendation_items = recommendations
        else:
            recommendation_items = [recommendations]

        for item in recommendation_items:
            story.append(
                Paragraph(f"• {item}", normal_style)
            )
            story.append(Spacer(1, 4))
    else:
        story.append(
            Paragraph("No additional recommendations available.", normal_style)
        )

    # Disclaimer
    story.append(Spacer(1, 20))
    story.append(HRFlowable(
        width="100%",
        thickness=0.5,
        color=colors.HexColor("#CBD5E1")
    ))
    story.append(Spacer(1, 8))

    disclaimer = (
        "Disclaimer: This report uses rule-based resume scoring, "
        "TF-IDF text similarity and predefined skill matching. "
        "It is not an official ATS score and does not guarantee "
        "job selection."
    )

    story.append(
        Paragraph(disclaimer, styles["Italic"])
    )

    document.build(story)

    pdf_bytes = buffer.getvalue()
    buffer.close()

    return pdf_bytes
