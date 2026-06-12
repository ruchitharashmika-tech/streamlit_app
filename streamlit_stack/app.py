import streamlit as st

st.title("Bioinformatics Tools")

seq=st.text_area("Enter DNA sequences here")

if seq:
    st.write("length",len(seq))