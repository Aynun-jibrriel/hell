import streamlit as st

st.subheader("Profile")
name = "Janani"
profile = "https://avatars.githubusercontent.com/u/144775786?v=4"
description = "I am studying Gen AI fullstack developer"
skills = ["HTML", "CSS", "JS", "TS", "React"]
contact = [
    {"label": "Gmail", "link": "sivajanani07@gmail.com"},
    {"label": "LinkedIn", "link": "https://linkedin.com"},
    {"label": "Github", "link": "https://github.com"},
]

education = "BSc Computer Science"

st.title("Profile")

st.subheader("Basic Info")
col1, col2 = st.columns(2)

with col1:
    st.write("Name:", name)
    st.write("Description:", description)
    st.write("Education:", education)
with col2:
    st.image(profile, width=150)


st.subheader("Skills")
for skill in skills:
    st.write(f"- {skill}")

st.subheader("Contact")
for c in contact:
    st.markdown(f"- **{c['label']}**: [{c['link']}]({c['link']})")
