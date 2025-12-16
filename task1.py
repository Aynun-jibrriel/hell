import streamlit as st


name = "Kingstonking"
profile = "https://avatars.githubusercontent.com/u/207688352?v=4"
description = "I am studying Gen AI fullstack developer"
skills = ["Demon Blood art = flying power and laser eyes"]
contact = [
    {"label": "Gmail", "link": "sivajanani07@gmail.com"},
    {"label": "LinkedIn", "link": "https://linkedin.com"},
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
    st.write("Education:", education)
with col2:
    st.image(profile, width=150)


