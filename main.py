from utils.pdf_reader import read_pdf
from utils.skill_extractor import extract_skills
from utils.graph import create_graph
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def calculate_similarity(resume_text, job_text):

    documents = [resume_text, job_text]

    tfidf = TfidfVectorizer()

    tfidf_matrix = tfidf.fit_transform(documents)

    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])

    return float(similarity[0][0])


def run_screening():

    resume_text = read_pdf("resume.pdf")

    skills_found = extract_skills(resume_text)

    with open("job_description.txt") as f:
        job_text = f.read()

    job_skills = extract_skills(job_text)

    match_score = calculate_similarity(resume_text, job_text)

    create_graph(match_score)

    # Skill gap detection
    missing_skills = []

    for skill in job_skills:
        if skill not in skills_found:
            missing_skills.append(skill)

    ats_score = round(match_score * 100)

    if ats_score >= 60:
        decision = "Selected"
    else:
        decision = "Rejected"

    return skills_found, ats_score, decision, missing_skills