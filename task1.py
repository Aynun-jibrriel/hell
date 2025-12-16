import streamlit as st


name = "jasir Master Coder"
profile = "https://avatars.githubusercontent.com/u/207688352?v=4"

name = "Prjaseen"
profile = "https://avatars.githubusercontent.com/u/144775786?v=4"

name = "Saran"
profile = "https://avatars.githubusercontent.com/u/144775786?v=4"

name = "jasir"
name = "jasir ahamed"

profile = "https://avatars.githubusercontent.com/u/207688352?v=4"


description = "I am studying Gen AI fullstack developer"
skills = ["python", "CSS", "JS", "TS", "React"]
contact = [
    {"label": "Gmail", "link": "jasir@gmail.com"},
    {"label": "LinkedIn", "link": "https://linkedin.com"},
    {"label": "Github", "link": "https://github.com"},
]
education ="BE "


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
