def classify_query(question):

    q = question.lower()

    if "how many" in q or "score" in q or "value" in q:
        return "CSV"

    if "what does" in q or "explain" in q or "describe" in q:
        return "TXT"

    return "HYBRID"