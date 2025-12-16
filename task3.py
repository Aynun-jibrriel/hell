import streamlit as st
st.title("Welcome to Gen AI Course")
col1,col2,col3=st.columns([1,1,1])
with col1:
    st.subheader("Key points about Gen AI")
    col1,col2,col3=st.columns([1,5,1])
    with col2:

        st.markdown(""" 
                      - Large Language Model
                      - Deep Learning
                      - Neural Networks
                      - Image generation
                      -  AI Automation""")