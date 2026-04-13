import streamlit as st
import backend as middleware
st.title("🤖 SAP ABAP QnA Assistant")

question = st.text_input("I am an ABAP Assistant. Ask your question here!")

if question:
    response = middleware.ABAP_QnA(question)
    st.write(response)
else:
    st.warning("Please enter some other questions")
