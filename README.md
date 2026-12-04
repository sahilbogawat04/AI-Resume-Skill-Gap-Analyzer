# AI-Powered Resume & Job Skill Gap Analyzer

Deployed url of the same - https://ai-resume-skill-gap-analyzer-jcosxmm8rdzqqmtdg8v7ad.streamlit.app/
An interactive Python application that analyzes resumes against job descriptions, identifies matching and missing skills, and provides personalized learning recommendations.

## Features

- **Resume Upload:** Supports PDF and DOCX files.
- **Skill Extraction:** Extracts technical skills from resumes and job descriptions.
- **Skill Matching:** Identifies matching and missing skills.
- **Match Percentage:** Calculates how closely a resume matches a job description.
- **Interactive Dashboard:** Displays skill analysis using charts and metrics.
- **ESCO API Integration:** Retrieves additional information about missing skills.
- **Learning Roadmap:** Suggests learning resources and skills to improve.
- **Analysis History:** Maintains previous analyses during the current session.
- **PDF Report:** Generates a downloadable analysis report.

## Tech Stack

- Python
- Streamlit
- Requests
- Matplotlib
- PyPDF
- Python-docx
- ReportLab
- ESCO API

## Installation and Setup

1. Clone this repository:

   ```bash
   git clone YOUR_GITHUB_REPOSITORY_URL
   ```

2. Navigate to the project folder:

   ```bash
   cd YOUR_PROJECT_FOLDER
   ```

3. Create a virtual environment:

   ```bash
   python -m venv .venv
   ```

4. Activate the environment on Windows:

   ```bash
   .venv\Scripts\activate
   ```

5. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

6. Run the application:

   ```bash
   streamlit run main.py
   ```

## How It Works

1. Upload your resume in PDF or DOCX format.
2. Paste the target job description.
3. Click the Analyze button.
4. View matching skills, missing skills, and match percentage.
5. Explore ESCO skill information and the recommended learning roadmap.
6. Download your analysis report as a PDF.

## Project Structure

```text
AI-Resume-Skill-Gap-Analyzer/
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
└── .venv/
```

## Current Limitations

- Skill matching currently uses keyword-based extraction rather than a trained machine learning model.
- ESCO information requires an internet connection.
- Analysis history is maintained for the current Streamlit session.

## Future Improvements

- Semantic skill matching using NLP.
- Machine learning-based resume analysis.
- Persistent user analysis history.
- More detailed career and job recommendations.

## Author

Developed as an AI/ML engineering portfolio project.
