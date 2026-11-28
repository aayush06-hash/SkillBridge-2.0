def analyze_skill_gap(resume_skills, required_skills):

    matched_skills = []
    missing_skills = []

    # Check every required skill
    for skill in required_skills:

        if skill.lower() in resume_skills:
            matched_skills.append(skill)

        else:
            missing_skills.append(skill)

    # Calculate match percentage
    if len(required_skills) > 0:

        match_percentage = (
            len(matched_skills) / len(required_skills)
        ) * 100

    else:
        match_percentage = 0

    return matched_skills, missing_skills, match_percentage


# Testing our function

resume_skills = [
    "python",
    "java",
    "sql",
    "pandas",
    "numpy"
]

required_skills = [
    "python",
    "machine learning",
    "sql",
    "deep learning",
    "numpy"
]

matched, missing, percentage = analyze_skill_gap(
    resume_skills, required_skills
)

print("========== SKILL GAP ANALYSIS ==========")

print("\nMatched Skills:")
print(matched)

print("\nMissing Skills:")
print(missing)

print("\nSkill Match Percentage:")
print(percentage, "%")

print("\n========================================")