<<<<<<< HEAD
import streamlit as st

st.write("Name")
=======
from sentence_transformers import SentenceTransformer
import numpy as np


model = SentenceTransformer('all-MiniLM-L6-v2')

def embedding(text):
    result= model.encode(text)
    return result

def cosine(a,b):
    return np.dot(a,b) / (np.linalg.norm(a)*np.linalg.norm(b))

variablename=embedding("hello")
a=embedding("world")
print(cosine(variablename,a))
>>>>>>> 23da707a16770e82d23a7997866b4020f0272159
