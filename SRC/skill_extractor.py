import re

def extract_skills(text):

    text = text.lower()

    skills_list = [
        "python", "java", "c++", "c#",
        "machine learning", "deep learning",
        "data structures", "sql", "pandas", "numpy",
        "tensorflow", "pytorch", "html", "css", "javascript"
    ]

    extracted_skills = []

    for skill in skills_list:

        pattern = r"(?<![a-z0-9])" + re.escape(skill) + r"(?![a-z0-9])"

        if re.search(pattern, text):
            extracted_skills.append(skill)

    return extracted_skills

# Testing the skill extractor

text = """
I have experience in Python, JavaScript, C++,
Machine Learning, SQL and Pandas.
"""

result = extract_skills(text)

print("Extracted Skills:")
print(result)

if __name__ == "__main__":

    sample_text = """
    I know Python, Java, SQL, Machine Learning,
    Pandas, NumPy and Data Structures.
    """

    skills = extract_skills(sample_text)

    print("Extracted Skills:", skills)
    print("Total Skills Found:", len(skills))