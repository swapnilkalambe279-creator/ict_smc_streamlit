import streamlit as st

st.set_page_config(page_title="SMC ICT App", layout="centered")

st.title("📘 SMC ICT Application")
st.subheader("Simple Streamlit App")

st.markdown("---")

name = st.text_input("Enter your name")
school = st.text_input("Enter your school name")

if st.button("Submit"):
    if name and school:
        st.success(f"Hello {name} from {school} 👋")
    else:
        st.error("Please fill all fields")

st.markdown("---")
st.caption("Developed using Streamlit 🚀")
