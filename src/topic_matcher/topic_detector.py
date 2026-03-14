def detect_topic(question, topics):

    question = question.lower()

    for topic in topics:
        if topic.lower() in question:
            return topic

    return None