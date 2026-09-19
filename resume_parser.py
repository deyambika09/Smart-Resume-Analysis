import re
from PyPDF2 import PdfReader


def extract_text_from_pdf(file_path):
    try:
        reader = PdfReader(file_path)

        text = ""

        for page in reader.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

        return text

    except Exception as e:
        print("PDF reading error:", e)
        return ""


def extract_email(text):
    pattern = r'[\w\.-]+@[\w\.-]+\.\w+'

    match = re.search(pattern, text)

    if match:
        return match.group(0)

    return "Not Found"


def extract_phone(text):
    patterns = [
        r'\+91[\s-]?\d{10}',
        r'\b\d{10}\b',
        r'\d{5}[\s-]\d{5}'
    ]

    for pattern in patterns:
        match = re.search(pattern, text)

        if match:
            return match.group(0)

    return "Not Found"


def extract_name(text):
    lines = [
        line.strip()
        for line in text.splitlines()
        if line.strip()
    ]

    if not lines:
        return "Not Found"

    email = extract_email(text)

    for line in lines[:10]:

        if "@" in line:
            continue

        if any(char.isdigit() for char in line):
            continue

        if len(line) > 50:
            continue

        words = line.split()

        if 2 <= len(words) <= 5:
            return line

    return "Not Found"


def extract_education(text):
    education_keywords = [
        "b.tech",
        "btech",
        "b.e",
        "be ",
        "bachelor",
        "m.tech",
        "mtech",
        "master",
        "b.sc",
        "bsc",
        "m.sc",
        "msc",
        "computer science",
        "engineering",
        "computer application",
        "diploma"
    ]

    text_lower = text.lower()

    found = []

    for keyword in education_keywords:
        if keyword in text_lower:
            found.append(keyword.upper())

    if found:
        return ", ".join(sorted(set(found)))

    return "Not Found"
