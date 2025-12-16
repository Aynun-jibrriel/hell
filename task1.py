import streamlit as st

<<<<<<< HEAD
name = "Janani"
profile = "https://avatars.githubusercontent.com/u/144775786?v=4"
=======
<<<<<<< HEAD
<<<<<<< HEAD
<<<<<<< HEAD
name = "Tiger"

=======
name = "Saran"
>>>>>>> f752f6bc8a61c169ea49bc3c061e1810c9012ca8
profile = "https://avatars.githubusercontent.com/u/144775786?v=4"
=======
name = "jasir"
=======
name = "jasir ahamed"
>>>>>>> 23da707a16770e82d23a7997866b4020f0272159
profile = "https://avatars.githubusercontent.com/u/207688352?v=4"
>>>>>>> a1392650f28e2ce285809caf0033768a28467151
>>>>>>> 565651b6b708cb16a03fa651e4d9752ed6b4dd53
description = "I am studying Gen AI fullstack developer"
skills = ["python", "CSS", "JS", "TS", "React"]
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
