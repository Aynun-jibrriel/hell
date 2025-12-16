import streamlit as st


name = "maha"

description = "I am studying Gen AI fullstack developer"
skills = [""]
contact = [
    {"label": "Gmail", "link": "stabifhjfhnbeno0@gmail.com"},
    {"label": "LinkhfhjfedIn", "noo link": "https://linkedin.com"},
    {"label": "Github", "link": "https://github.com"},
]

st.title("Profile")

with col1:
    st.write("Name:", name)
    st.write("Description:", description)
with col2:
    st.image(profile, width=150)
    st.video("https://youtu.be/e0Eo0D038rQ?si=V-FBZEU7F2D1JwNZ")


