from backend.utils.text_cleaner import clean_text
from backend.utils.section_splitter import split_sections

def parse_jd(text):
    cleaned = clean_text(text)
    return split_sections(cleaned)