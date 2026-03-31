import pdfplumber
import pandas as pd
import json
from docx import Document

from backend.utils.text_cleaner import clean_text
from backend.utils.section_splitter import split_sections


def extract_text_from_pdf(file_bytes):
    with open("temp.pdf", "wb") as f:
        f.write(file_bytes)

    text = ""
    with pdfplumber.open("temp.pdf") as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""

    return text


def extract_text_from_docx(file_bytes):
    with open("temp.docx", "wb") as f:
        f.write(file_bytes)

    doc = Document("temp.docx")
    return "\n".join([para.text for para in doc.paragraphs])


def extract_text_from_txt(file_bytes):
    return file_bytes.decode("utf-8", errors="ignore")


def extract_text_from_json(file_bytes):
    data = json.loads(file_bytes.decode("utf-8"))
    return json.dumps(data)  # flatten to string


def extract_text_from_csv(file_bytes):
    with open("temp.csv", "wb") as f:
        f.write(file_bytes)

    df = pd.read_csv("temp.csv")
    return df.to_string()


def parse_resume(file_bytes, filename):

    try:
        filename = filename.lower()

        if filename.endswith(".pdf"):
            text = extract_text_from_pdf(file_bytes)

        elif filename.endswith(".docx"):
            text = extract_text_from_docx(file_bytes)

        elif filename.endswith(".txt"):
            text = extract_text_from_txt(file_bytes)

        elif filename.endswith(".json"):
            text = extract_text_from_json(file_bytes)

        elif filename.endswith(".csv"):
            text = extract_text_from_csv(file_bytes)

        else:
            raise Exception("Unsupported file format")

        if not text.strip():
            raise Exception("File is empty or unreadable")

        cleaned = clean_text(text)
        sections = split_sections(cleaned)

        return sections

    except Exception as e:
        raise Exception(f"Error processing file: {str(e)}")