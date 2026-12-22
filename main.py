import streamlit as st
import requests
import re
import matplotlib.pyplot as plt

from sentence_transformers import SentenceTransformer, util

from io import BytesIO
from pypdf import PdfReader
from docx import Document

from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from xml.sax.saxutils import escape


# ---------------------------------------------------------
# 1. STREAMLIT PAGE CONFIGURATION
# This must be the first Streamlit command in the app.
# ---------------------------------------------------------
st.set_page_config(
    page_title="SkillMatch AI | Resume Analyzer",
    page_icon="📄",
    layout="wide"
)


# ---------------------------------------------------------
# LOAD THE PRETRAINED SEMANTIC AI MODEL
# Streamlit caches this model so it is not reloaded on every rerun.
# ---------------------------------------------------------
@st.cache_resource
def load_semantic_model():
    return SentenceTransformer("all-MiniLM-L6-v2")

# ---------------------------------------------------------
# PROFESSIONAL DASHBOARD DESIGN (visual layer only)
# This CSS changes appearance, not the analysis logic.
# ---------------------------------------------------------



# ================= PREMIUM UI DESIGN =================

st.markdown("""
<style>

/* ---------- MAIN BACKGROUND ---------- */

.stApp {
    background: #f5f6fb;
    color: #20243a;
    font-family: 'Segoe UI', sans-serif;
}

/* Main content width and spacing */
.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* ---------- SIDEBAR ---------- */

[data-testid="stSidebar"] {
    background: #111827;
    border-right: 1px solid #252d40;
}


/* ===== SIDEBAR DESIGN FIX ===== */

[data-testid="stSidebar"] {
    background: #111827 !important;
}

/* Force all sidebar text to white */
[data-testid="stSidebar"],
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] div,
[data-testid="stSidebar"] li,
[data-testid="stSidebar"] a,
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] strong {
    color: #f9fafb !important;
    opacity: 1 !important;
}

/* Sidebar description */
[data-testid="stSidebar"] p {
    color: #cbd5e1 !important;
}

/* Sidebar navigation hover */
[data-testid="stSidebar"] a:hover {
    color: #a78bfa !important;
}

/* Sidebar horizontal lines */
[data-testid="stSidebar"] hr {
    border-color: #374151 !important;
}

/* Sidebar icons */
[data-testid="stSidebar"] svg {
    fill: currentColor;
    color: #a78bfa !important;
}


[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #ffffff !important;
}

/* ---------- HEADINGS ---------- */

.stApp h1 {
    color: #24204f !important;
    font-weight: 800 !important;
    letter-spacing: -1px;
}

.stApp h2 {
    color: #312e81 !important;
    font-weight: 700 !important;
}

.stApp h3 {
    color: #4338ca !important;
    font-weight: 650 !important;
}

/* ---------- NORMAL TEXT ---------- */

.stApp p,
.stApp label,
.stApp [data-testid="stMarkdownContainer"] {
    color: #374151;
}

/* ---------- TEXT AREA ---------- */

.stTextArea textarea {
    background-color: #ffffff !important;
    color: #20243a !important;
    -webkit-text-fill-color: #20243a !important;
    border: 1px solid #d8dbea !important;
    border-radius: 12px !important;
    padding: 15px !important;
    font-size: 15px !important;
}

.stTextArea textarea:focus {
    border: 2px solid #7c3aed !important;
    box-shadow: 0 0 0 3px rgba(124,58,237,0.12) !important;
}

/* ---------- TEXT INPUT ---------- */

.stTextInput input {
    background: #ffffff !important;
    color: #20243a !important;
    -webkit-text-fill-color: #20243a !important;
    border: 1px solid #d8dbea !important;
    border-radius: 10px !important;
}

/* ---------- FILE UPLOADER ---------- */

[data-testid="stFileUploader"] {
    background: #ffffff;
    border: 1px dashed #8b5cf6;
    border-radius: 14px;
    padding: 15px;
}

[data-testid="stFileUploader"] section {
    background: #ffffff;
}

/* ---------- BUTTONS ---------- */

.stButton > button {
    background: linear-gradient(135deg, #6366f1, #9333ea);
    color: #ffffff !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 11px 25px !important;
    font-weight: 650 !important;
    transition: all 0.25s ease;
}

.stButton > button:hover {
    background: linear-gradient(135deg, #4f46e5, #7e22ce);
    box-shadow: 0 5px 15px rgba(99,102,241,0.3);
    transform: translateY(-2px);
}

/* ---------- DOWNLOAD BUTTON ---------- */

.stDownloadButton > button {
    background: #059669 !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 11px 20px !important;
    font-weight: 600 !important;
}

/* ---------- METRIC CARDS ---------- */

[data-testid="stMetric"] {
    background: #ffffff;
    border: 1px solid #e5e7eb;
    border-radius: 15px;
    padding: 20px;
    box-shadow: 0 4px 15px rgba(31,41,55,0.04);
}

[data-testid="stMetricLabel"] {
    color: #6b7280 !important;
}

[data-testid="stMetricValue"] {
    color: #4f46e5 !important;
    font-weight: 750 !important;
}

/* ---------- EXPANDERS ---------- */

[data-testid="stExpander"] {
    background: #ffffff;
    border: 1px solid #e5e7eb;
    border-radius: 12px;
}

/* ---------- DATAFRAMES ---------- */

[data-testid="stDataFrame"] {
    border: 1px solid #e5e7eb;
    border-radius: 12px;
    overflow: hidden;
}

/* ---------- TABS ---------- */

.stTabs [data-baseweb="tab"] {
    color: #4b5563;
    font-weight: 600;
}

.stTabs [aria-selected="true"] {
    color: #6d28d9 !important;
}

/* ---------- DIVIDERS ---------- */

hr {
    border-color: #e5e7eb !important;
}

/* ---------- SCROLLBAR ---------- */

::-webkit-scrollbar {
    width: 8px;
}

::-webkit-scrollbar-thumb {
    background: #a78bfa;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

# =====================================================




# Sidebar branding and quick guide
with st.sidebar:
    st.markdown("## ✦ SkillMatch AI")
    st.caption("RESUME & JOB SKILL ANALYZER")
    st.markdown("---")
    st.markdown("**Workspace**")
    st.markdown("📊  Skill analysis")
    st.markdown("🧩  Skill gap detection")
    st.markdown("🌱  Learning roadmap")
    st.markdown("📄  PDF report")
    st.markdown("---")
    st.markdown("**How it works**")
    st.caption("1. Upload a PDF or DOCX resume\n\n2. Paste a job description\n\n3. Review your skill match and recommendations")
    st.markdown("---")
    st.caption("Skill matching uses a curated keyword dictionary. ESCO provides supplementary skill information.")

st.markdown("""
<div class="dashboard-hero">
  <div class="eyebrow">CAREER READINESS WORKSPACE</div>
  <h1>AI-Powered Resume & Job Skill Gap Analyzer</h1>
  <p>Understand your fit for a role, discover skill gaps, and build a focused learning plan.</p>
</div>
""", unsafe_allow_html=True)
st.markdown("### Start a new analysis")
st.markdown('<p class="section-note">Upload your resume and add the job description you want to target.</p>', unsafe_allow_html=True)

# Keep analysis history while this Streamlit session is active.
if "analysis_history" not in st.session_state:
    st.session_state.analysis_history = []


# ---------------------------------------------------------
# 2. SKILL DICTIONARY
# The left side is the standard skill name.
# The right side contains words/short forms used to find it.
# ---------------------------------------------------------
SKILL_DICTIONARY = {
    "Python": ["python"],
    "C++": ["c++", "cpp"],
    "Java": ["java"],
    "JavaScript": ["javascript", "js"],
    "HTML": ["html"],
    "CSS": ["css"],
    "SQL": ["sql"],
    "Machine Learning": ["machine learning"],
    "Deep Learning": ["deep learning"],
    "Artificial Intelligence": ["artificial intelligence"],
    "Data Structures and Algorithms": [
        "data structures and algorithms", "dsa"
    ],
    "NumPy": ["numpy"],
    "Pandas": ["pandas"],
    "Scikit-learn": ["scikit-learn", "sklearn"],
    "TensorFlow": ["tensorflow"],
    "PyTorch": ["pytorch"],
    "Statistics": ["statistics", "statistical analysis"],
    "Natural Language Processing": [
        "natural language processing", "nlp"
    ],
    "Computer Vision": ["computer vision"],
    "Git": ["git"],
    "GitHub": ["github"],
    "Flask": ["flask"],
    "FastAPI": ["fastapi"],
    "React": ["react"],
    "Excel": ["excel"],
    "Power BI": ["power bi"]
}


# ---------------------------------------------------------
# 3. LEARNING ROADMAP
# This dictionary is outside the PDF function so that
# Streamlit can use it to display recommendations.
# ---------------------------------------------------------
LEARNING_ROADMAP = {
    "Python": {
        "priority": "High",
        "topics": "Variables, functions, OOP, NumPy and Pandas",
        "resource": "https://docs.python.org/3/tutorial/"
    },
    "C++": {
        "priority": "High",
        "topics": "Variables, functions, OOP, STL, pointers and data structures",
        "resource": "https://en.cppreference.com/w/cpp"
    },
    "Java": {
        "priority": "High",
        "topics": "Variables, OOP, inheritance, interfaces, collections and exceptions",
        "resource": "https://dev.java/learn/"
    },
    "JavaScript": {
        "priority": "High",
        "topics": "Variables, functions, arrays, objects, DOM and asynchronous JavaScript",
        "resource": "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide"
    },
    "HTML": {
        "priority": "Medium",
        "topics": "Elements, forms, tables, links, images and semantic HTML",
        "resource": "https://developer.mozilla.org/en-US/docs/Web/HTML"
    },
    "CSS": {
        "priority": "Medium",
        "topics": "Selectors, box model, flexbox, grid and responsive design",
        "resource": "https://developer.mozilla.org/en-US/docs/Web/CSS"
    },
    "SQL": {
        "priority": "High",
        "topics": "SELECT, WHERE, JOIN, GROUP BY, subqueries and database design",
        "resource": "https://www.w3schools.com/sql/"
    },
    "Machine Learning": {
        "priority": "High",
        "topics": "Supervised learning, unsupervised learning, regression, classification and model evaluation",
        "resource": "https://scikit-learn.org/stable/user_guide.html"
    },
    "Deep Learning": {
        "priority": "High",
        "topics": "Neural networks, backpropagation, CNNs, RNNs and transformers",
        "resource": "https://www.deeplearning.ai/"
    },
    "Artificial Intelligence": {
        "priority": "High",
        "topics": "AI fundamentals, search algorithms, machine learning and neural networks",
        "resource": "https://ai.google/education/"
    },
    "Data Structures and Algorithms": {
        "priority": "High",
        "topics": "Arrays, linked lists, stacks, queues, trees, graphs, sorting and searching",
        "resource": "https://www.geeksforgeeks.org/data-structures/"
    },
    "NumPy": {
        "priority": "Medium",
        "topics": "Arrays, indexing, slicing, broadcasting and mathematical operations",
        "resource": "https://numpy.org/doc/stable/user/quickstart.html"
    },
    "Pandas": {
        "priority": "Medium",
        "topics": "Series, DataFrames, filtering, grouping, merging and data cleaning",
        "resource": "https://pandas.pydata.org/docs/getting_started/"
    },
    "Scikit-learn": {
        "priority": "High",
        "topics": "Preprocessing, regression, classification, clustering and model evaluation",
        "resource": "https://scikit-learn.org/stable/user_guide.html"
    },
    "TensorFlow": {
        "priority": "High",
        "topics": "Tensors, neural networks, model building, training and evaluation",
        "resource": "https://www.tensorflow.org/learn"
    },
    "PyTorch": {
        "priority": "High",
        "topics": "Tensors, datasets, neural networks, autograd and model training",
        "resource": "https://docs.pytorch.org/tutorials/"
    },
    "Statistics": {
        "priority": "Medium",
        "topics": "Mean, median, probability, distributions, correlation and hypothesis testing",
        "resource": "https://www.khanacademy.org/math/statistics-probability"
    },
    "Natural Language Processing": {
        "priority": "High",
        "topics": "Text preprocessing, tokenization, embeddings, sentiment analysis and transformers",
        "resource": "https://huggingface.co/learn/nlp-course"
    },
    "Computer Vision": {
        "priority": "High",
        "topics": "Image processing, feature extraction, CNNs, object detection and classification",
        "resource": "https://opencv.org/"
    },
    "Git": {
        "priority": "Medium",
        "topics": "Repositories, commits, branches, merging and resolving conflicts",
        "resource": "https://git-scm.com/doc"
    },
    "GitHub": {
        "priority": "Medium",
        "topics": "Repositories, pull requests, issues, collaboration and GitHub Actions",
        "resource": "https://docs.github.com/en/get-started"
    },
    "Flask": {
        "priority": "Medium",
        "topics": "Routes, templates, requests, forms, APIs and database integration",
        "resource": "https://flask.palletsprojects.com/en/stable/tutorial/"
    },
    "FastAPI": {
        "priority": "Medium",
        "topics": "API routes, request validation, Pydantic and asynchronous APIs",
        "resource": "https://fastapi.tiangolo.com/tutorial/"
    },
    "React": {
        "priority": "High",
        "topics": "Components, JSX, props, state, hooks and events",
        "resource": "https://react.dev/learn"
    },
    "Excel": {
        "priority": "Medium",
        "topics": "Formulas, functions, lookup functions, pivot tables and charts",
        "resource": "https://support.microsoft.com/excel"
    },
    "Power BI": {
        "priority": "Medium",
        "topics": "Data import, Power Query, data modeling, DAX and dashboards",
        "resource": "https://learn.microsoft.com/en-us/training/powerplatform/power-bi/"
    }
}


# ---------------------------------------------------------
# 4. EXTRACT TEXT FROM THE UPLOADED RESUME
# Supports PDF and DOCX files.
# ---------------------------------------------------------
def extract_resume_text(uploaded_file):
    file_bytes = uploaded_file.getvalue()
    filename = uploaded_file.name.lower()

    if filename.endswith(".pdf"):
        reader = PdfReader(BytesIO(file_bytes))
        text = "\n".join(
            page.extract_text() or ""
            for page in reader.pages
        )

    elif filename.endswith(".docx"):
        document = Document(BytesIO(file_bytes))
        paragraph_text = [paragraph.text for paragraph in document.paragraphs]
        table_text = [
            cell.text
            for table in document.tables
            for row in table.rows
            for cell in row.cells
        ]
        text = "\n".join(paragraph_text + table_text)

    else:
        raise ValueError("Unsupported file format. Upload a PDF or DOCX file.")

    return text


# ---------------------------------------------------------
# 5. DETECT IMPORTANT RESUME SECTIONS
# This checks section-heading lines, not random mentions in paragraphs.
# ---------------------------------------------------------
RESUME_SECTION_KEYWORDS = {
    "Skills": [
        "skills",
        "technical skills",
        "key skills",
        "core competencies"
    ],
    "Projects": [
        "projects",
        "personal projects",
        "academic projects",
        "project experience"
    ],
    "Education": [
        "education",
        "academic background",
        "educational qualification",
        "qualifications"
    ],
    "Experience": [
        "experience",
        "work experience",
        "professional experience",
        "internship",
        "internships"
    ],
    "Certifications": [
        "certifications",
        "certificates",
        "licenses and certifications"
    ]
}


def detect_resume_sections(resume_text):
    """
    Detect common resume sections by checking individual heading lines.
    Returns the standard section names that were found.
    """
    detected_sections = []

    # Normalize each line so headings like "TECHNICAL SKILLS:" are recognized.
    resume_lines = [
        re.sub(r"[:|\\-]+$", "", line.strip().lower()).strip()
        for line in resume_text.splitlines()
        if line.strip()
    ]

    for section, heading_variants in RESUME_SECTION_KEYWORDS.items():
        normalized_variants = {
            re.sub(r"[:|\\-]+$", "", heading.lower()).strip()
            for heading in heading_variants
        }

        if any(line in normalized_variants for line in resume_lines):
            detected_sections.append(section)

    return detected_sections


def calculate_section_coverage(detected_sections):
    """
    Calculate the percentage of the five tracked section types detected.
    This measures section presence only, not resume quality.
    """
    total_sections = len(RESUME_SECTION_KEYWORDS)
    detected_count = len(set(detected_sections))

    if total_sections == 0:
        return 0.0

    return round((detected_count / total_sections) * 100, 1)


# ---------------------------------------------------------
# 6. FIND SKILLS USING OUR SKILL DICTIONARY
# This is keyword-based matching, not AI understanding.
# ---------------------------------------------------------
def extract_skills(text):
    found_skills = []
    text = text.lower()

    for skill, aliases in SKILL_DICTIONARY.items():
        for alias in aliases:
            pattern = (
                r"(?<!\w)"
                + re.escape(alias.lower())
                + r"(?!\w)"
            )

            if re.search(pattern, text):
                found_skills.append(skill)
                break

    return found_skills


# ---------------------------------------------------------
# 7. SEMANTIC ANALYSIS USING SENTENCE TRANSFORMERS
# This finds the closest resume sentence for each job skill.
# It provides supporting evidence; it does NOT replace keyword matching.
# ---------------------------------------------------------
def analyze_semantic_evidence(resume_text, job_requirements, model):
    # Split the resume into smaller text sections/sentences.
    resume_chunks = [
        chunk.strip()
        for chunk in re.split(r"[.!?\n]+", resume_text)
        if chunk.strip()
    ]

    if not resume_chunks or not job_requirements:
        return []

    # Convert resume sentences and job requirements into embeddings.
    resume_embeddings = model.encode(
        resume_chunks,
        convert_to_tensor=True
    )

    job_embeddings = model.encode(
        job_requirements,
        convert_to_tensor=True
    )

    # Compare each job requirement with every resume sentence.
    similarity_matrix = util.cos_sim(
        job_embeddings,
        resume_embeddings
    )

    semantic_results = []

    # These are initial interpretation thresholds for experimentation.
    # They are not scientifically validated skill-detection boundaries.
    for index, requirement in enumerate(job_requirements):
        best_index = similarity_matrix[index].argmax().item()
        best_score = similarity_matrix[index][best_index].item()

        if best_score >= 0.75:
            interpretation = "Strong text similarity"
        elif best_score >= 0.50:
            interpretation = "Moderate text similarity"
        else:
            interpretation = "Low text similarity"

        semantic_results.append({
            "Job requirement": requirement,
            "Closest resume text": resume_chunks[best_index],
            "Cosine similarity": round(best_score, 3),
            "Interpretation": interpretation
        })

    return semantic_results

# ---------------------------------------------------------
# 8. SEARCH ESCO FOR ONE MISSING SKILL
# ESCO is an external skills and occupations database.
# ---------------------------------------------------------
def search_esco_skill(skill_name):
    url = "https://ec.europa.eu/esco/api/search"

    params = {
        "text": skill_name,
        "type": "skill",
        "language": "en",
        "limit": 10
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=20
        )
        response.raise_for_status()

        data = response.json()
        results = data.get("_embedded", {}).get("results", [])

        matching_results = []
        search_words = skill_name.lower().split()

        for item in results:
            title = item.get("title", "")

            # Keep results whose title contains all searched words.
            title_words = title.lower().split()

            if title and all(word in title_words for word in search_words):
                matching_results.append({
                    "title": title,
                    "uri": item.get("uri", ""),
                    "description": item.get("description", "")
                })

        return matching_results

    except (requests.RequestException, ValueError) as error:
        return {
            "error": str(error)
        }


# ---------------------------------------------------------
# 9. CREATE A PDF REPORT
# The PDF includes skill analysis and ESCO search results.
# ---------------------------------------------------------
def create_pdf_report(
    resume_skills,
    required_skills,
    matching_skills,
    missing_skills,
    match_percentage,
    esco_information
):
    buffer = BytesIO()
    pdf = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=0.6 * inch,
        leftMargin=0.6 * inch,
        topMargin=0.6 * inch,
        bottomMargin=0.6 * inch
    )

    styles = getSampleStyleSheet()
    content = []

    content.append(Paragraph("Resume Skill Gap Analysis Report", styles["Title"]))
    content.append(Spacer(1, 12))
    content.append(
        Paragraph(
            f"Overall job skill match: {match_percentage:.1f}%",
            styles["Heading1"]
        )
    )
    content.append(Spacer(1, 12))

    sections = [
        ("Skills Found in Resume", resume_skills),
        ("Skills Required by the Job", required_skills),
        ("Matching Skills", matching_skills),
        ("Missing Skills / Skill Gaps", missing_skills)
    ]

    for heading, skills in sections:
        content.append(Paragraph(escape(heading), styles["Heading2"]))
        content.append(
            Paragraph(
                escape(", ".join(skills) if skills else "None found"),
                styles["BodyText"]
            )
        )
        content.append(Spacer(1, 12))

    content.append(Paragraph("ESCO Skill Information", styles["Heading2"]))
    content.append(Spacer(1, 6))

    if missing_skills:
        for skill in missing_skills:
            content.append(Paragraph(escape(skill), styles["Heading3"]))
            result = esco_information.get(skill, [])

            if isinstance(result, dict) and "error" in result:
                content.append(
                    Paragraph(
                        "ESCO lookup failed: " + escape(result["error"]),
                        styles["BodyText"]
                    )
                )
            elif result:
                for item in result:
                    title = escape(item.get("title", ""))
                    uri = escape(item.get("uri", ""))
                    content.append(
                        Paragraph(title, styles["BodyText"])
                    )
                    if uri:
                        content.append(
                            Paragraph("ESCO URI: " + uri, styles["BodyText"])
                        )
                    content.append(Spacer(1, 5))
            else:
                content.append(
                    Paragraph("No matching ESCO results found.", styles["BodyText"])
                )

            content.append(Spacer(1, 8))
    else:
        content.append(
            Paragraph("No missing skills were identified.", styles["BodyText"])
        )

    content.append(Spacer(1, 12))
    content.append(
        Paragraph(
            "Note: Skill matching is based on the application's predefined "
            "keyword dictionary. A missing skill does not necessarily mean "
            "the candidate does not have that skill. ESCO results are external "
            "database search results.",
            styles["Italic"]
        )
    )

    pdf.build(content)
    buffer.seek(0)
    return buffer.getvalue()


# ---------------------------------------------------------
# 10. USER INPUT: RESUME AND JOB DESCRIPTION
# ---------------------------------------------------------
st.subheader("1. Upload Your Resume")

resume = st.file_uploader(
    "Choose a PDF or DOCX file",
    type=["pdf", "docx"]
)

st.subheader("2. Enter Job Description")

job_description = st.text_area(
    "Paste the job description here",
    height=200
)


# ---------------------------------------------------------
# 11. ANALYZE BUTTON: RUN THE COMPLETE WORKFLOW
# ---------------------------------------------------------
if st.button("Analyze Skills"):

    if resume is None:
        st.warning("Please upload your resume.")

    elif not job_description.strip():
        st.warning("Please enter a job description.")

    else:
        try:
            # Step 1: Extract resume text.
            resume_text = extract_resume_text(resume)

            # TEMPORARY DEBUG VIEW: inspect exactly what was extracted.
            # This does not change the resume text or the analysis results.
            with st.expander("🔍 View extracted resume text (debug)"):
                st.write(
                    "This is the raw text extracted from your uploaded file, "
                    "before semantic analysis. Check whether words or lines "
                    "look incomplete or incorrectly arranged."
                )
                st.text(resume_text)

            if not resume_text.strip():
                st.warning(
                    "No readable text found in the resume. "
                    "The PDF may be scanned or image-based."
                )
                st.stop()

            # Step 2: Detect the main sections present in the resume.
            detected_sections = detect_resume_sections(resume_text)
            section_coverage = calculate_section_coverage(detected_sections)

            # Step 3: Find skills in resume and job description.
            resume_skills = extract_skills(resume_text)
            required_skills = extract_skills(job_description)

            # Step 4: Compare skills.
            matching_skills = [
                skill for skill in required_skills
                if skill in resume_skills
            ]

            missing_skills = [
                skill for skill in required_skills
                if skill not in resume_skills
            ]

            # Step 5: Calculate the match percentage safely.
            if required_skills:
                match_percentage = (
                    len(matching_skills) / len(required_skills)
                ) * 100
            else:
                match_percentage = 0

            # Step 6: Run semantic analysis as supporting evidence.
            # The original keyword-based match percentage remains unchanged.
            semantic_results = []

            if required_skills:
                with st.spinner("AI model is comparing resume context..."):
                    semantic_model = load_semantic_model()
                    semantic_results = analyze_semantic_evidence(
                        resume_text,
                        required_skills,
                        semantic_model
                    )

            # Step 7: Display the dashboard.
            st.subheader("📊 Skill Analysis Dashboard")

            st.bar_chart({
                "Matching Skills": [len(matching_skills)],
                "Missing Skills": [len(missing_skills)]
            })

            if required_skills:
                st.subheader("🥧 Skill Match Distribution")
                labels = ["Matching Skills", "Missing Skills"]
                values = [len(matching_skills), len(missing_skills)]

                fig, ax = plt.subplots()
                ax.pie(values, labels=labels, autopct="%1.1f%%")
                ax.set_title("Resume Skill Analysis")
                st.pyplot(fig)
                plt.close(fig)
            else:
                st.info(
                    "No recognized job skills were found. Add technical "
                    "skills to the job description to generate the chart."
                )

            # Step 5: Display the analysis.
            st.success("Analysis completed!")

            st.subheader("Skills Found in Resume")
            st.write(", ".join(resume_skills) if resume_skills else "No known skills detected.")

            st.subheader("Skills Required by the Job")
            st.write(", ".join(required_skills) if required_skills else "No known skills detected.")

            st.subheader("Matching Skills")
            st.write(", ".join(matching_skills) if matching_skills else "No matching skills detected.")

            st.subheader("Potential Skill Gaps")
            st.write(", ".join(missing_skills) if missing_skills else "No skill gaps detected.")

            st.metric("Job Skill Match", f"{match_percentage:.1f}%")

            # Display resume section detection and section coverage.
            st.subheader("📄 Resume Strength: Section Coverage")
            st.write(
                "This checks whether common resume sections are present. "
                "It does not judge the quality of their content."
            )

            section_col1, section_col2 = st.columns(2)
            with section_col1:
                st.metric("Resume Section Coverage", f"{section_coverage:.1f}%")
            with section_col2:
                st.metric(
                    "Sections Detected",
                    f"{len(detected_sections)} / {len(RESUME_SECTION_KEYWORDS)}"
                )

            section_status = []
            for section in RESUME_SECTION_KEYWORDS:
                status = "Detected" if section in detected_sections else "Not detected"
                section_status.append({
                    "Resume section": section,
                    "Status": status
                })

            st.dataframe(section_status, use_container_width=True)

            if detected_sections:
                st.success(
                    "Sections found: " + ", ".join(detected_sections)
                )
            else:
                st.info(
                    "No recognized section headings were detected. "
                    "Try using standard headings such as Skills, Projects, "
                    "Education, Experience or Certifications."
                )

            st.caption(
                "Section coverage is calculated from five common section types. "
                "It measures heading presence only; it is not an overall resume "
                "quality score."
            )

            # Display AI semantic evidence separately from confirmed keyword matches.
            st.subheader("🤖 AI Semantic Analysis")
            st.write(
                "The Sentence Transformer model compares the meaning of each "
                "job requirement with text from your resume and shows the "
                "closest text it found."
            )

            if semantic_results:
                st.dataframe(semantic_results, use_container_width=True)

                st.markdown("**How to read the interpretation:**")
                st.write("- **Strong text similarity:** the requirement and resume text are closely related.")
                st.write("- **Moderate text similarity:** the texts are somewhat related and should be checked manually.")
                st.write("- **Low text similarity:** the model found little textual similarity.")

            else:
                st.info(
                    "Semantic analysis could not run because no recognized "
                    "job skills or readable resume text were available."
                )

            st.caption(
                "The interpretation uses experimental similarity thresholds: "
                "0.75 and above = strong, 0.50 to below 0.75 = moderate, and "
                "below 0.50 = low text similarity. These thresholds are not "
                "validated skill-detection boundaries. Cosine similarity is "
                "not a probability or proof that you possess a skill. Related "
                "skills can receive high scores. The keyword-based results "
                "above remain the basis of the match percentage and skill-gap list."
            )

            # Step 7: Send each missing skill to ESCO.
            st.subheader("ESCO Skill Information")
            esco_information = {}

            if missing_skills:
                for skill in missing_skills:
                    with st.expander(f"ESCO results for {skill}"):
                        with st.spinner(f"Searching ESCO for {skill}..."):
                            esco_results = search_esco_skill(skill)

                        esco_information[skill] = esco_results

                        if isinstance(esco_results, dict) and "error" in esco_results:
                            st.error(f"ESCO request failed: {esco_results['error']}")
                        elif esco_results:
                            for result in esco_results[:3]:
                                st.write("**Skill:**", result["title"])
                                if result.get("uri"):
                                    st.write("ESCO URI:", result["uri"])
                                if result.get("description"):
                                    st.write("Description:", result["description"])
                        else:
                            st.info("No matching ESCO results found for this skill.")
            else:
                st.success("No missing skills to search in ESCO.")

            # Step 7: Show a learning roadmap for missing skills.
            st.subheader("Your Personalized Learning Roadmap")

            if missing_skills:
                for skill in missing_skills:
                    st.markdown(f"### {skill}")

                    # Use the exact standard skill name as the dictionary key.
                    recommendation = LEARNING_ROADMAP.get(skill)

                    if recommendation:
                        st.write("Priority:", recommendation["priority"])
                        st.write("Topics to learn:", recommendation["topics"])
                        st.markdown(
                            f"[Start learning]({recommendation['resource']})"
                        )
                    else:
                        st.write(
                            "Start with the fundamentals and practise "
                            "a small project related to this skill."
                        )
            else:
                st.success("Great! No skill gaps were identified.")

            # Step 8: Save this analysis in session history.
            st.session_state.analysis_history.append({
                "resume_skills": resume_skills.copy(),
                "required_skills": required_skills.copy(),
                "matching_skills": matching_skills.copy(),
                "missing_skills": missing_skills.copy(),
                "match_percentage": round(match_percentage, 1),
                "detected_sections": detected_sections.copy(),
                "section_coverage": section_coverage
            })

            st.caption(
                "This is a keyword-based estimate. A missing skill does not "
                "necessarily mean you lack that skill. The application checks "
                "only the skills included in its current dictionary."
            )

            # Step 9: Generate and offer the PDF download at the end.
            pdf_report = create_pdf_report(
                resume_skills,
                required_skills,
                matching_skills,
                missing_skills,
                match_percentage,
                esco_information
            )

            st.subheader("Download Your Report")
            st.download_button(
                label="Download PDF Report",
                data=pdf_report,
                file_name="skill_analysis_report.pdf",
                mime="application/pdf"
            )

        except Exception as error:
            st.error(f"Could not analyze the resume: {error}")


# ---------------------------------------------------------
# 12. DISPLAY ANALYSIS HISTORY
# ---------------------------------------------------------
st.subheader("Analysis History")

if st.session_state.analysis_history:
    for index, analysis in enumerate(
        st.session_state.analysis_history,
        start=1
    ):
        with st.expander(f"Analysis {index}"):
            st.write(
                "Resume Skills:",
                ", ".join(analysis["resume_skills"]) or "None"
            )
            st.write(
                "Required Skills:",
                ", ".join(analysis["required_skills"]) or "None"
            )
            st.write(
                "Matching Skills:",
                ", ".join(analysis["matching_skills"]) or "None"
            )
            st.write(
                "Missing Skills:",
                ", ".join(analysis["missing_skills"]) or "None"
            )
            st.write(
                "Match Percentage:",
                f'{analysis["match_percentage"]}%'
            )
            st.write(
                "Detected Resume Sections:",
                ", ".join(analysis.get("detected_sections", [])) or "None"
            )
            st.write(
                "Resume Section Coverage:",
                f'{analysis.get("section_coverage", 0.0):.1f}%'
            )
else:
    st.info("No analysis history available yet.")
