# AI Resume Analyzer 🚀

An intelligent resume analysis web application built using Python and Streamlit. It helps users analyze their resumes, identify relevant skills, compare resumes with job descriptions, and receive actionable improvement suggestions.

## 📸 Project Screenshots

### Dashboard
![Dashboard](assets/screenshots/dashboard.png)

### Skills Analysis
![Skills Analysis](assets/screenshots/skill-analysis.png)

### Resume Recommendations
![Recommendations](assets/screenshots/recommendations.png)

## ✨ Features

- **Resume Parsing:** Extract text from PDF and DOCX resumes.
- **Skill Extraction:** Identify technical skills using a predefined skills database.
- **Job Description Matching:** Compare resume skills with job requirements.
- **Text Similarity:** Calculate TF-IDF-based text similarity.
- **Resume Scoring:** Generate a rule-based resume score.
- **Missing Skills Detection:** Identify skills missing from the resume.
- **Smart Recommendations:** Provide suggestions to improve the resume.
- **Interactive Dashboard:** Visualize analysis results using charts.
- **CSV Report:** Download analysis results.

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- Scikit-learn
- PyPDF2
- python-docx
- Plotly
- NLTK
- spaCy

## 📂 Project Structure

```text
AI-Resume-Analyzer/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── skills.json
│
├── src/
│   ├── resume_parser.py
│   ├── text_cleaner.py
│   ├── skills_extractor.py
│   ├── job_matcher.py
│   ├── resume_scorer.py
│   └── recommendations.py
│
├── tests/
├── assets/
│   └── screenshots/
│
└── sample_resume.pdf
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Itzraviranjan123/AI-Resume-Analyzer.git
```

### 2. Navigate to Project Folder

```bash
cd AI-Resume-Analyzer
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## 📊 How It Works

1. Upload a resume in PDF or DOCX format.
2. Enter the target job description.
3. Click the Analyze Resume button.
4. View extracted skills and resume score.
5. Check matched and missing job skills.
6. Read recommendations for improvement.
7. Download the analysis report.

## ⚠️ Limitations

- Resume scoring uses predefined rules and is not an official ATS score.
- Skill extraction depends on the available skills database.
- Job matching uses TF-IDF text similarity and skill overlap.
- Results are indicative and do not guarantee interview selection.

## 👨‍💻 Author

**Ravi Ranjan**

GitHub: [Itzraviranjan123](https://github.com/Itzraviranjan123)

---

⭐ If you find this project useful, consider giving it a star on GitHub!
