import PyPDF2
import re

def extract_text_from_pdf(pdf_path):
    text = ""
    try:
        with open(pdf_path, "rb") as file:
            reader = PyPDF2.PdfReader(file)
            for page in reader.pages:
                text += page.extract_text() or ""
    except:
        pass
    return text.lower()

resume_text = extract_text_from_pdf("sample_resume.pdf")

# clean resume text (remove punctuation)
resume_text = re.sub(r'[^a-zA-Z0-9\s]', ' ', resume_text)

# read JD
with open("job_description.txt", "r") as file:
    job_text = file.read().lower()

keywords = [k.strip() for k in job_text.split("\n") if k.strip()]

found = []
missing = []

for key in keywords:
    if key in resume_text:
        found.append(key)
    else:
        missing.append(key)

total = len(keywords)
match = (len(found) / total * 100) if total > 0 else 0

print("\n----- FINAL ATS REPORT-----")
print(f" Match Score: {match:.2f}%\n")

print(" FOUND:")
for k in found:
    print(" ", k)

print("\n MISSING:")
if missing:
    for k in missing:
        print(" ", k)
else:
    print("  All covered! Great job!")


