"""
Portfolio web application — Malak Israrullah Khan
Azure App Service Lab 01: Flask app deployed with a GitHub Actions CI/CD pipeline.

Local run:   python app.py              -> http://127.0.0.1:5000
On Azure:    gunicorn --bind=0.0.0.0 --timeout 600 app:app
"""

from datetime import datetime, timezone

from flask import Flask, jsonify, render_template

app = Flask(__name__)

# ---------------------------------------------------------------------------
# Portfolio content (kept in one place so the templates stay simple)
# ---------------------------------------------------------------------------
PROFILE = {
    "name": "Malak Israrullah Khan",
    "title": "AI Engineer · Final-Year Computer Science Student",
    "summary": (
        "Final-year Computer Science student (CGPA 3.72/4.00) and AI Intern at the "
        "National Centre of Artificial Intelligence (NCAI). I build intelligent systems "
        "using LLMs, Agentic AI, NLP and speech processing — from multilingual voice "
        "agents to RAG pipelines and FastAPI backends."
    ),
    "email": "israrmalak01@gmail.com",
    "linkedin": "https://linkedin.com/in/malak-israr-1103a7351",
    "github": "https://github.com/Malak-Israrullah-Khan",
}

SKILLS = {
    "Programming": ["Python", "SQL"],
    "Generative AI & LLMs": ["LLM fine-tuning", "Agentic AI", "RAG", "Prompt engineering"],
    "NLP": ["Text preprocessing", "Tokenization", "Embeddings", "Sentiment analysis", "Transformers"],
    "Machine Learning": ["PyTorch", "scikit-learn", "NumPy", "Pandas", "Model evaluation"],
    "Databases & Vector Stores": ["PostgreSQL", "pgvector", "ChromaDB", "SQLite", "SQLAlchemy"],
    "Backend & Tools": ["FastAPI", "WebSockets", "REST APIs", "Streamlit", "pytest", "Git", "GitHub Actions"],
}

EXPERIENCE = [
    {
        "role": "AI Intern",
        "org": "National Centre of Artificial Intelligence (NCAI), UET Peshawar",
        "period": "Sep 2026 – Present",
        "blurb": (
            "Team project: an offline platform that analyses long-form English and Urdu "
            "news and interview video — speech, speakers, faces, sentiment, topics and summaries."
        ),
        "points": [
            "Pipeline that transcribes code-switched English–Urdu speech with faster-whisper "
            "(Whisper large-v3-turbo), filtering hallucinated segments.",
            "Per-window NLP layer: XLM-RoBERTa sentiment, BERTopic topics, embedding-based "
            "chapter segmentation and local-LLM summaries (Ollama) that cite source lines.",
            "Calibrated sentiment against hand-labelled windows — agreement with human labels "
            "rose from 5/19 to 16/19.",
            "Fully offline: FastAPI, PostgreSQL + pgvector, resumable background stages and a "
            "pytest suite in GitHub Actions CI.",
        ],
    }
]

PROJECTS = [
    {
        "name": "Sehat Assistant",
        "tagline": "Urdu Voice AI Receptionist for Clinics",
        "description": (
            "A voice agent that lets patients book, cancel or reschedule appointments and ask "
            "about doctors, fees and lab tests by speaking Urdu."
        ),
        "points": [
            "Real-time voice loop over WebSockets: Whisper STT → LLM agent (Groq) → Azure neural Urdu TTS.",
            "LLM tool calling across six functions with explicit patient confirmation before any change.",
            "Multilingual RAG on ChromaDB so Urdu questions retrieve accurate clinic data.",
            "Rule-based safety layer escalating medical/emergency messages to a staff dashboard.",
        ],
        "tech": ["Python", "FastAPI", "WebSockets", "Whisper", "Azure AI Speech", "ChromaDB", "Streamlit"],
    }
]

EDUCATION = [
    {
        "school": "Institute of Management Sciences (IMSciences), Peshawar",
        "degree": "BS Computer Science — Final Year",
        "score": "CGPA 3.72 / 4.00",
    },
    {
        "school": "Jahanzeb College, Swat",
        "degree": "F.Sc.",
        "score": "92.6%",
    },
]

ACHIEVEMENTS = [
    {
        "title": "Advanced AI Bootcamp — GIKI × SkyLabs",
        "period": "Summer 2026",
        "detail": (
            "8-week program on building LLMs, systems and agents from first principles. "
            "Grade: A+ (highest available)."
        ),
    }
]


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------
@app.route("/")
def home():
    return render_template(
        "index.html",
        profile=PROFILE,
        skills=SKILLS,
        experience=EXPERIENCE,
        projects=PROJECTS,
        education=EDUCATION,
        achievements=ACHIEVEMENTS,
        year=datetime.now(timezone.utc).year,
    )


@app.route("/health")
def health():
    """Lightweight endpoint used to verify the deployment is alive."""
    return jsonify(status="ok", time=datetime.now(timezone.utc).isoformat())


@app.errorhandler(404)
def not_found(_error):
    return render_template("404.html", profile=PROFILE), 404


if __name__ == "__main__":
    # Development server only. Azure App Service runs the app with gunicorn instead.
    app.run(debug=True)
