import pymupdf

def extract_resume_text(pdf_path):

    document = pymupdf.open(pdf_path)

    text = ""

    for page in document:
        text = text + page.get_text()

    document.close()

    return text

def extract_uploaded_resume(uploaded_file):

    document = pymupdf.open(
        stream=uploaded_file,
        filetype="pdf"
    )

    text = ""

    for page in document:
        text = text + page.get_text()

    document.close()

    return text

if __name__ == "__main__":
    resume_text = extract_resume_text("DATA/resumes/sample_resume.pdf")
    print(resume_text)