from sentence_transformers import SentenceTransformer

model = SentenceTransformer('all-MiniLM-L6-v2')

def embed_chunks(chunks):
    return model.encode(chunks)

import faiss
import numpy as np

def build_faiss_index(embeddings):
    index = faiss.IndexFlatL2(384)
    index.add(np.array(embeddings))
    return index
