from sentence_transformers import SentenceTransformer

# Load a lightweight embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


def embed_text(text):
    """
    Convert text into an embedding vector using a local model.
    """
    embedding = model.encode(text)

    return embedding