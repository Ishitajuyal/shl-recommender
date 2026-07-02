import json

def load_assessments():
    with open("data/assessments.json", "r") as file:
        return json.load(file)


def search_assessments(user_query):
    assessments = load_assessments()

    results = []

    query = user_query.lower()

    for assessment in assessments:

        skills = " ".join(assessment["skills"]).lower()

        if any(word in skills for word in query.split()):
            results.append(assessment)

    return results