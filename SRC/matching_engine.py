import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from SRC.text_processing import clean_text

def normalize_terms(text):

    replacements = {
        "ml": "machine learning",
        "ai": "artificial intelligence",
        "nlp": "natural language processing",
        "dl": "deep learning"
    }

    for short_form, full_form in replacements.items():

        pattern = r"\b" + re.escape(short_form) + r"\b"

        text = re.sub(pattern, full_form, text)

    return text


def calculate_match_score(resume_text, internship_description):

    # Step 1: Clean both texts
    resume = normalize_terms(clean_text(resume_text))
    internship = normalize_terms(clean_text(internship_description))

    # Step 2: Convert text into numerical form
    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2)
    )

    tfidf_matrix = vectorizer.fit_transform([
        resume,
        internship
    ])

    # Step 3: Calculate similarity
    similarity = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:2]
    )

    # Step 4: Convert into percentage
    match_percentage = similarity[0][0] * 100

    return round(match_percentage, 2)

def calculate_combined_score(skill_match, text_similarity):

    combined_score = (
        (skill_match * 0.70) +
        (text_similarity * 0.30)
    )

    return round(combined_score, 2)


resume = """
I have knowledge of ML, AI and NLP.
I also know Python and SQL.
"""

internship = """
We are looking for a Machine Learning intern.
Candidates should understand Artificial Intelligence,
Natural Language Processing, Python and SQL.
"""

score = calculate_match_score(resume, internship)

print("\nImproved Matching Score:", score, "%")