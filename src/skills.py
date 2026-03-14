import spacy

# load NLP model
nlp = spacy.load("en_core_web_sm")

# expanded skill list
SKILLS = {
    "python",
    "sql",
    "mysql",
    "docker",
    "kubernetes",
    "aws",
    "azure",
    "gcp",
    "linux",
    "git",
    "rest",
    "api",
    "crm",
    "dynamics",
    "machine learning",
    "data analysis",
    "pandas",
    "numpy",
    "tensorflow",
    "pytorch",
    "tableau",
    "power bi",
    "spark",
    "hadoop"
}


def extract_skills(text):

    doc = nlp(text.lower())

    found_skills = set()

    for token in doc:
        if token.text in SKILLS:
            found_skills.add(token.text)

    # detect multi-word skills
    for skill in SKILLS:
        if " " in skill and skill in text.lower():
            found_skills.add(skill)

    return list(found_skills)