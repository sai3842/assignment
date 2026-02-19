import faiss
import numpy as np

dimension=384
index=faiss.IndexFlatL2(dimension)

stored_chunks=[]

def add_vector(vector,text):
    index.add(np.array([vector]).astype('float32'))
    stored_chunks.append(text)

def search(query_vector, k=3):
    if index.ntotal == 0:
        return []

    D, I = index.search(np.array([query_vector]).astype('float32'), k)

    results = []
    for i in I[0]:
        if i < len(stored_chunks):
            results.append(stored_chunks[i])

    return results
