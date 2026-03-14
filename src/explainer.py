def explain_match(jd_skills, resume_skills):

    matched = list(set(jd_skills) & set(resume_skills))

    missing = list(set(jd_skills) - set(resume_skills))

    text = ""

    if matched:

        text += "Matched skills: " + ", ".join(matched) + ". "

    if missing:

        text += "Missing skills: " + ", ".join(missing) + "."

    return text