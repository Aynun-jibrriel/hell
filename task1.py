import streamlit as st


name = "raja raja cholan"
profile = "https://avatars.githubusercontent.com/u/207688352?v=4"
description = "the kong"
skills = [" unlimited"]

contact = [
    {"label": "Gmail", "link": "stabifhjfhnbeno0@gmail.com"},
    {"label": "LinkhfhjfedIn", "noo link": "https://linkedin.com"},
    {"label": "Github", "link": "https://github.com"},
]

name = "Tiger"



name = "Moses the demon slayer"
profile = "https://avatars.githubusercontent.com/u/144410213?v=4"
description = "I am studying Gen AI fullstack developer"
skills = ["Water Breathing ","sun breathing","yorichi grand son"]
contact = [
    {"label": "Gmail", "link": "tanjiroMoses@gmail.com"},
    {"label": "LinkedIn", "link": "https://linkedin.com"},
    {"label": "Github", "link": "https://github.com"},
]


name = "Saran"
profile = "https://avatars.githubusercontent.com/u/144775786?v=4"






st.title("Profile")

with col1:
    st.write("Name:", name)
    st.write("Description:", description)
with col2:
    st.image(profile, width=150)
    st.video("https://youtu.be/e0Eo0D038rQ?si=V-FBZEU7F2D1JwNZ")


