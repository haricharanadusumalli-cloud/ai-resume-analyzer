def generate_feedback(resume, jd, scores):
    feedback = []

    # Example 1
    if scores.get("skills", 0) < 50:
        feedback.append("Add more relevant skills based on job description")

    # Example 2
    if scores.get("experience", 0) < 50:
        feedback.append("Your experience is not aligned with job role")

    if len(resume.get("projects", "")) < 50:
        feedback.append("Projects are too weak, add metrics and tools used")

    return feedback