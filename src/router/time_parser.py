import re


def extract_month(question):

    match = re.search(r"\d{4}-\d{2}", question)

    if match:
        return match.group()

    return None