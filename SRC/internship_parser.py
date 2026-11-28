from SRC.text_processing import clean_text
from SRC.skill_extractor import extract_skills


def parse_internship_description(description):

    # Step 1: Clean the description
    cleaned_description = clean_text(description)

    # Step 2: Extract required skills
    required_skills = extract_skills(cleaned_description)

    return required_skills


# Testing the function

internship_description = """
We are looking for an AI/ML intern.

Candidates should know Python, Machine Learning,
SQL, Pandas and NumPy.

Knowledge of Deep Learning is preferred.
"""

skills = parse_internship_description(internship_description)

print("Internship Requirements:")
print(skills)