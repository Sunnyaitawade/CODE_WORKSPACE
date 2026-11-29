import streamlit as st
from katraj_zoo_rag import ask_question

st.title("Katraj ZOO RAG Chatbot")

st.write("Ask questions about the Katraj ZOO.")

question = st.text_input("Enter your question:")

if st.button("Ask question"):
    if question:
        with st.spinner("🔍 Searching Katraj ZOO documents..."):
            answer = ask_question(question)

        st.subheader("Answer")
        st.write(answer)
    else:
        st.warning("Please enter a question")