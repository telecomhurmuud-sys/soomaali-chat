import streamlit as st

st.title("Soomaali Chat AI")
st.write("Ku soo dhawoow Soomaali Chat AI!")

user_input = st.text_input("Wax qor...")
if user_input:
    st.write(f"Waxaad tiri: {user_input}")
