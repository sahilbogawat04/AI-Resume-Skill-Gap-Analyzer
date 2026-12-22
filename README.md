# 🤖 AI-Powered Resume & Job Skill Gap Analyzer

An interactive AI/ML-powered web application built using Python and Streamlit that analyzes resumes against job descriptions, identifies matching and missing skills, evaluates semantic relevance, and provides insights to help candidates improve their employability.

## 🌐 Live Demo

**Try the application here:**

[AI-Powered Resume & Job Skill Gap Analyzer](https://ai-resume-skill-gap-analyzer-jcosxmm8rdzqqmtdg8v7ad.streamlit.app/)

## 📌 Project Overview

Finding out whether your resume matches a job description can be challenging.

This project aims to simplify that process by allowing users to upload their resumes and compare them with specific job descriptions.

The application extracts relevant skills, identifies skill gaps, calculates a job skill match percentage, and uses semantic analysis to understand the contextual similarity between resume content and job requirements.

It also provides visual insights, learning recommendations, and downloadable PDF reports.

## ✨ Features

### 1. Resume Upload and Text Extraction
- Upload resumes in PDF and DOCX formats.
- Extract text from uploaded documents.
- Process resume content for further analysis.

### 2. Skill Extraction
- Extract technical skills from resumes and job descriptions.
- Identify skills using Python regular expressions and a predefined skill dictionary.
- Recognize common skill aliases.

### 3. Job Skill Matching
- Identify matching skills between the resume and job description.
- Detect missing or unmatched skills.
- Calculate an overall job skill match percentage.

### 4. AI-Based Semantic Analysis
- Uses Sentence Transformers for semantic text analysis.
- Implements the `all-MiniLM-L6-v2` model.
- Uses cosine similarity to compare job requirements with resume content.
- Identifies potentially relevant resume evidence.

### 5. Resume Section Detection
Detects the presence of important resume sections:
- Skills
- Projects
- Education
- Experience
- Certifications

Displays section coverage to help users identify missing sections.

### 6. ESCO API Integration
- Uses the European Skills, Competences, Qualifications and Occupations (ESCO) API.
- Searches for relevant skills.
- Helps provide additional information about missing skills.

### 7. Learning Recommendations
- Provides learning roadmaps for identified skill gaps.
- Suggests topics and learning resources to help users improve their skills.

### 8. Data Visualization
- Displays matching and missing skill information.
- Uses charts to make analysis results easier to understand.
- Provides visual insights into resume-job compatibility.

### 9. PDF Report Generation
- Generates downloadable PDF reports.
- Includes resume analysis results, matching skills, missing skills, and match percentage.

### 10. Analysis History
- Maintains a session-based history of previous resume analyses.
- Allows users to review earlier analysis results during the session.

### 11. Interactive Streamlit Dashboard
- User-friendly interface.
- Custom styling and dashboard layout.
- Interactive analysis results.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application development |
| Sentence Transformers | Semantic text analysis |
| Scikit-learn utilities / cosine similarity | Similarity-based comparison |
| Regular Expressions | Skill extraction |
| Pandas | Data handling |
| Matplotlib | Data visualization |
| PyPDF | PDF text extraction |
| python-docx | DOCX text extraction |
| ReportLab | PDF report generation |
| Requests | API integration |
| ESCO API | Skill information retrieval |
| Git & GitHub | Version control and project hosting |
| Streamlit Community Cloud | Application deployment |

## ⚙️ Installation and Setup

Follow these steps to run the project locally.

### 1. Clone the repository

```bash
git clone https://github.com/sahilbogawat04/AI-Resume-Skill-Gap-Analyzer.git
```

### 2. Navigate to the project directory

```bash
cd AI-Resume-Skill-Gap-Analyzer
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

**Windows:**

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run main.py
```

The application will open in your browser.

**Note:** The Sentence Transformers model may need to download the first time the application runs.

## 📖 How to Use

1. Open the application.
2. Upload your resume in PDF or DOCX format.
3. Paste the job description into the provided text area.
4. Click the **Analyze Skills** button.
5. View matching skills and missing skills.
6. Explore the job skill match percentage.
7. Review semantic analysis results.
8. Check resume section coverage.
9. Explore learning recommendations.
10. Download your resume analysis report as a PDF.

## 📂 Project Structure

```text
AI-Resume-Skill-Gap-Analyzer/
│
├── main.py
│   └── Main Streamlit application
│
├── requirements.txt
│   └── Project dependencies
│
└── README.md
    └── Project documentation
```

## 🧠 Concepts Learned

This project helped me gain practical experience with:

- Python programming and functions
- File handling and document processing
- Regular expressions
- API integration
- Natural Language Processing fundamentals
- Sentence Transformers
- Semantic similarity and cosine similarity
- Data visualization
- Streamlit application development
- Git and GitHub
- Application deployment

## ⚠️ Limitations

- Skill extraction depends partly on a predefined skill dictionary.
- Semantic similarity scores indicate textual similarity, not guaranteed skill proficiency.
- Resume section coverage checks for section headings and does not measure overall resume quality.
- Analysis results should be treated as guidance rather than a definitive hiring assessment.

## 🚀 Future Scope

Possible future improvements include:

- More advanced resume analysis.
- Improved skill extraction.
- Additional job role recommendations.
- Enhanced semantic matching.
- More comprehensive resume feedback.

## 👨‍💻 Author

Developed as an AI/ML engineering portfolio project.

**GitHub:** [sahilbogawat04](https://github.com/sahilbogawat04)

**Project Repository:** [AI-Resume-Skill-Gap-Analyzer](https://github.com/sahilbogawat04/AI-Resume-Skill-Gap-Analyzer)

**Live Application:** [Try SkillMatch AI](https://ai-resume-skill-gap-analyzer-jcosxmm8rdzqqmtdg8v7ad.streamlit.app/)