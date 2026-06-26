SKILLS = [
    "python",
    "sql",
    "tensorflow",
    "machine learning",
    "deep learning",
    "pandas",
    "numpy",
    "git"
]

def extract_skills(text):

    text = text.lower()

    matched = []

    for skill in SKILLS:

        if skill in text:
            matched.append(skill)

    return matched