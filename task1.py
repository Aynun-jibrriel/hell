import streamlit as st

<<<<<<< HEAD
<<<<<<< HEAD
name = "jak"
=======
<<<<<<< HEAD
<<<<<<< HEAD
<<<<<<< HEAD
=======
>>>>>>> 4610b49622d5a38275bd5b1bd71795f4cbf42e65

name = "Kingstonking"
profile = "https://avatars.githubusercontent.com/u/207688352?v=4"
description = "I am studying Gen AI fullstack developer"
skills = [""]
contact = [
    {"label": "Gmail", "link": "sivajanani07@gmail.com"},
    {"label": "LinkedIn", "no link": "https://linkedin.com"},
    {"label": "Github", "link": "https://github.com"},
]

st.write(skills)
st.image(profile, width=500)
st.title("Profile")

st.subheader("Basic Info")
col1, col2 = st.columns(2)

with col1:
    st.write("Name:", name)
    st.write("Description:", description)
with col2:
    st.image(profile, width=150)
    st.video("https://youtu.be/e0Eo0D038rQ?si=V-FBZEU7F2D1JwNZ")


