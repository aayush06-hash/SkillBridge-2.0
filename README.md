# SkillBridge 2.0

### Intelligent Internship Recommendation & Skill Gap Analysis System

SkillBridge is a Python-based application designed to help students identify suitable internship opportunities by analysing their resumes against internship descriptions.

It extracts relevant skills, identifies skill gaps and calculates compatibility scores to help users understand how well their profiles align with different opportunities.

---

## Application Preview

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Skill Analysis
![Skill Analysis](screenshots/skill_analysis.png)

### Internship Matching
![Internship Matching](screenshots/internship_matching_1.png)
![Internship Matching](screenshots/internship_matching_2.png)
![Internship Matching](screenshots/internship_matching_3.png)

## Problem Statement

Students often struggle to identify internships that match their existing skills. They may also find it difficult to understand which skills they need to develop to become better candidates.

SkillBridge aims to simplify this process through automated resume analysis and internship matching.

## Features

- **Resume Parsing:** Extracts text from uploaded PDF resumes.
- **Skill Extraction:** Identifies technical skills using keyword-based extraction.
- **Skill Gap Analysis:** Identifies matched and missing skills.
- **Resume Matching:** Uses TF-IDF and cosine similarity to compare resumes with internship descriptions.
- **Compatibility Scoring:** Combines skill matching and text similarity.
- **Internship Recommendation:** Compares multiple internships and ranks them based on compatibility.
- **Interactive Dashboard:** Displays analysis results through a Streamlit interface.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | User interface |
| Scikit-learn | TF-IDF and cosine similarity |
| PyMuPDF | PDF text extraction |
| Pandas | Data handling |
| Regular Expressions | Text processing and skill extraction |
| Git & GitHub | Version control |

## How It Works

1. User uploads a PDF resume.
2. The application extracts resume text.
3. Text is cleaned and processed.
4. Relevant skills are identified.
5. The user enters internship descriptions.
6. Skill matching and text similarity are calculated.
7. Internships are ranked using a combined compatibility score.

### Compatibility Score

The current system uses the following weighted formula:

**Combined Score = (Skill Match × 0.70) + (Text Similarity × 0.30)**

The weights are heuristic choices and are not trained or statistically validated.

## Project Structure

```text
SkillBridge/
│
├── app.py
├── ui_app.py
├── REQUIREMENTS.txt
│
├── DATA/
│   ├── resumes/
│   └── job_descriptions/
│
├── SRC/
│   ├── resume_parser.py
│   ├── text_processing.py
│   ├── skill_extractor.py
│   ├── skill_gap_analyzer.py
│   ├── internship_parser.py
│   ├── matching_engine.py
│   └── recommender.py
│
└── README.md
```

## Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/aayush06-hash/SkillBridge-2.0.git
```

### 2. Navigate into the project

```bash
cd SkillBridge-2.0
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows:

```powershell
.\venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r REQUIREMENTS.txt
```

### 6. Run the application

```bash
streamlit run ui_app.py
```

## Current Limitations

- Skill extraction currently relies on a predefined keyword list.
- TF-IDF measures textual similarity rather than actual hiring probability.
- Compatibility weights are manually selected.
- Matching quality depends on the information available in the resume and internship description.

## Future Improvements

- Semantic matching using Sentence Transformers.
- Improved skill extraction.
- Explainable internship recommendations.
- More extensive testing and evaluation.
- Expanded skill database.
- Improved recommendation accuracy.

## Project Status

Currently under development.

## Author

**Aayush Babaria**

Artificial Intelligence & Machine Learning Undergraduate

GitHub: https://github.com/aayush06-hash

---

*Built as a learning project focused on Python, machine learning concepts, NLP and practical application development.*