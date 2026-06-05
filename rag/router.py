def route_query(question):

    question = question.lower()

    web_keywords = [
        "latest",
        "current",
        "today",
        "recent",
        "news",
        "update",
        "updates",
        "trend",
        "trends",
        "2026",
        "2027"
    ]

    for keyword in web_keywords:

        if keyword in question:
            return "web"

    return "document"