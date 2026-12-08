from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
SKILLS=[
    "python","java","c","c++",
    "django","flask","sql","mysql",
    "html", "css", "javascript",
    "machine learning", "deep learning",
    "artificial intelligence", "pandas",
    "numpy", "scikit-learn", "tensorflow",
    "pytorch", "data analysis",
    "power bi", "excel", "git", "github"
]
def analyze_resume(resume_text, job_description):

    documents = [resume_text, job_description]

    vectorizer = TfidfVectorizer(stop_words="english")

    tfidf_matrix = vectorizer.fit_transform(documents)

    similarity = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:2]
    )

    match_score = round(similarity[0][0] * 100, 2)

    resume_lower = resume_text.lower()
    job_lower = job_description.lower()

    resume_skills = [
        skill for skill in SKILLS
        if skill in resume_lower
    ]

    required_skills = [
        skill for skill in SKILLS
        if skill in job_lower
    ]

    missing_skills = [
        skill for skill in required_skills
        if skill not in resume_skills
    ]

    return match_score, resume_skills, missing_skills
def generate_suggestions(missing_skills):

    suggestions = []

    if missing_skills:
        for skill in missing_skills:
            suggestions.append(
                f"Consider learning {skill} to better match the job requirements."
            )
    else:
        suggestions.append(
            "Your resume contains all the detected required skills. "
            "Keep improving your project experience and practical knowledge."
        )

    return suggestions

def recommend_job_roles(resume_skills):

    recommendations = []

    if "python" in resume_skills and "sql" in resume_skills:
        recommendations.append("Python Developer")

    if "python" in resume_skills and "pandas" in resume_skills:
        recommendations.append("Data Analyst")

    if (
        "html" in resume_skills
        and "css" in resume_skills
        and "javascript" in resume_skills
    ):
        recommendations.append("Frontend Developer")

    if (
        "python" in resume_skills
        and "machine learning" in resume_skills
    ):
        recommendations.append("Machine Learning Engineer")

    if "django" in resume_skills and "python" in resume_skills:
        recommendations.append("Django Developer")

    if not recommendations:
        recommendations.append(
            "Build more technical skills to unlock job recommendations."
        )

    return recommendations
import re
def detect_experience_level(resume_text):

    text = resume_text.lower()
    fresher_keywords = [
        "fresher",
        "recent graduate",
        "fresh graduate",
        "entry level",
        "no experience",
        "seeking an opportunity",
        "seeking a job",
        "career objective"
    ]
    for keyword in fresher_keywords:
        if keyword in text:
            return "Fresher"

    # Check experience in years
    matches = re.findall(
        r'(\d+(?:\.\d+)?)\s*\+?\s*years?\s+(?:of\s+)?experience',
        text
    )

    if matches:
        years = max(float(value) for value in matches)

        if years >= 2:
            return "Experienced"

        elif years >= 1:
            return "Entry-Level"

        else:
            return "Fresher"

    # Check fresher keywords
    if "fresher" in text or "recent graduate" in text:
        return "Fresher"

    return "Likely Fresher (Not Confirmed)"