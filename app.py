print("SKILLBRIDGE IS RUNNING!")

from SRC.resume_parser import extract_resume_text
from SRC.text_processing import clean_text
from SRC.skill_extractor import extract_skills


# Step 1: Extract text from PDF

resume_text = extract_resume_text("DATA/resumes/sample_resume.pdf")


# Step 2: Clean the extracted text

cleaned_text = clean_text(resume_text)


# Step 3: Extract skills

skills = extract_skills(cleaned_text)


# Step 4: Display results

print("\n========== SKILLBRIDGE 2.0 ==========")

print("\nExtracted Resume Text:")
print(resume_text)

print("\nCleaned Resume Text:")
print(cleaned_text)

print("\nIdentified Skills:")
print(skills)

print("\n=====================================")