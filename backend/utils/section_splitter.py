def split_sections(text):

    sections = {
        "skills": "",
        "experience": "",
        "projects": "",
        "education": ""
    }

    text = text.lower()

    # smarter keyword mapping
    keywords = {
        "skills": ["skills", "technologies", "tools"],
        "experience": ["experience", "work", "internship"],
        "projects": ["projects", "project"],
        "education": ["education", "degree", "university"]
    }

    for section, keys in keywords.items():
        for key in keys:
            if key in text:
                sections[section] += text

    return sections