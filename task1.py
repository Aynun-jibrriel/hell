import streamlit as st
name = "mustakem"
profile = "https://avatars.githubusercontent.com/u/207688352?v=4"
description = "I am studying Gen AI fullstack developer"
skills = ["Demon Blood art = flying power and laser eyes"]
contact = [
    {"label": "Gmail", "link": "sivajanani07@gmail.com"},
    {"label": "LinkedIn", "link": "https://linkedin.com"},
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
    st.write("Education:", education)
with col2:
    st.image(profile, width=150)


