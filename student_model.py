import json
import os

FILE = "data/student_progress.json"

def load_progress():

    if not os.path.exists(FILE):
        return {}

    with open(FILE, "r") as f:
        return json.load(f)


def save_progress(data):

    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)


def update_progress(concept, correct):

    data = load_progress()

    if concept not in data:
        data[concept] = {"correct": 0, "wrong": 0}

    if correct:
        data[concept]["correct"] += 1
    else:
        data[concept]["wrong"] += 1

    save_progress(data)