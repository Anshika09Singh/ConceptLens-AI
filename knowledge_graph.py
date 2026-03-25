import json

def load_graph():

    with open("data/knowledge_graph.json", "r") as f:
        graph = json.load(f)

    return graph


def get_related_concepts(concept):

    graph = load_graph()

    if concept in graph:
        return graph[concept]

    return None