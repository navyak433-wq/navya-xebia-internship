# Simple Resume Analyzer

required_skills = [
    "python",
    "java",
    "sql",
    "html",
    "css",
    "javascript"
]

resume_text = input("Paste resume text: ").lower()

found_skills = []
missing_skills = []

for skill in required_skills:
    if skill in resume_text:
        found_skills.append(skill)
    else:
        missing_skills.append(skill)

score = (len(found_skills) / len(required_skills)) * 100

print("\n----- Resume Analysis Report -----")
print("Skills Found:", ", ".join(found_skills))

print("Missing Skills:", ", ".join(missing_skills))

print("Resume Score:", round(score, 2), "%")

if score >= 80:
    print("Rating: Excellent")
elif score >= 50:
    print("Rating: Good")
else:
    print("Rating: Needs Improvement")
    # Suggestion based on score
if score < 50:
    print("Suggestion: Improve your technical skills and add more projects.")
elif score < 80:
    print("Suggestion: Add missing skills to improve your resume.")
else:
    print("Suggestion: Your resume looks strong.")

# Count total matched skills
print("Matched Skills:", len(found_skills), "/", len(required_skills))