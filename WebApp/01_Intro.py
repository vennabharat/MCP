import streamlit as st

st.title("My First App")

name = st.text_input("Your name")

if st.button("Greet"):
    st.write(f"Hello, {name}")

# state that survives reruns
if "count" not in st.session_state:
    st.session_state["count"] = 0