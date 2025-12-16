import streamlit as st

<<<<<<< HEAD
name = "jak"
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
>>>>>>> 4d00028f8dcfc1fa79cf14ad4ab6573092f6d76e
profile = "https://avatars.githubusercontent.com/u/207688352?v=4"
description = "I am studying Gen AI fullstack developer"
skills = ["HTML", "CSS", "JS", "TS"]
contact = [
    {"label": "Gmail", "link": "praveen@gmail.com"},
    {"label": "LinkedIn", "link": "https://linkedin.com"},
    {"label": "Github", "link": "https://github.com"},
]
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
