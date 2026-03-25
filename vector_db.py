from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)
texts = []
index = None

def build_vector_db(file_path):

    global texts, index

    with open(file_path, "r") as f:
        texts = f.read().split("\n\n")

    embeddings = model.encode(texts)

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(np.array(embeddings))

def search_concept(query, k=1):

    query_embedding = model.encode([query])

    distances, indices = index.search(np.array(query_embedding), k)

    results = [texts[i] for i in indices[0]]

    return results