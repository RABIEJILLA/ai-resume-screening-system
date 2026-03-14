import faiss
import numpy as np

class VectorStore:

    def __init__(self):

        self.dimension = 384

        self.index = faiss.IndexFlatL2(self.dimension)

        self.resume_names = []

    def add_vector(self, vector, name):

        vector = np.array(vector).astype("float32").reshape(1, -1)

        self.index.add(vector)

        self.resume_names.append(name)

    def search(self, vector, k=5):

        vector = np.array(vector).astype("float32").reshape(1, -1)

        distances, indices = self.index.search(vector, k)

        results = []

        for i, idx in enumerate(indices[0]):

            if idx < len(self.resume_names):

                results.append((self.resume_names[idx], float(distances[0][i])))

        return results