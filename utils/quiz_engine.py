import json


def load_questions():

    with open("data/python_questions.json", "r") as file:
        questions = json.load(file)

    return questions