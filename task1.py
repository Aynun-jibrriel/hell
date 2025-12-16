import streamlit as st


name = "Moses the demon slayer"
profile = "https://avatars.githubusercontent.com/u/144410213?v=4"
description = "I am studying Gen AI fullstack developer"
skills = ["Water Breathing ","sun breathing","yorichi grand son"]
contact = [
    {"label": "Gmail", "link": "tanjiroMoses@gmail.com"},
    {"label": "LinkedIn", "link": "https://linkedin.com"},
    {"label": "Github", "link": "https://github.com"},
]

description = "I am studying Gen AI fullstack developer"
education = "BSc Computer Science"

st.title("information")

st.subheader("Basic Info")
col1, col2 ,col3 = st.columns(3)

with col1:
    st.write("Name:", name)
    st.write("Description:", description)
    st.write("Education:", education)
with col2:
    st.image(profile, width=150)

with col3:
    st.title("about")
    
st.subheader("Skills")

for skill in skills:
    st.write(f"- {skill}")

st.subheader("Contact")
for c in contact:
    st.markdown(f"- **{c['label']}**: [{c['link']}]({c['link']})")
