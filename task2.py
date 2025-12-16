from sentence_transformers import SentenceTransformer
import numpy as np


model = SentenceTransformer('all-MiniLM-L6-v2')

def embedding(text):
    result= model.encode(text)
    return result

def cosine(a,b):
    return np.dot(a,b) / (np.linalg.norm(a)*np.linalg.norm(b))

variablename=embedding("hello")
embed=embedding("world")
print(cosine(variablename,embed))