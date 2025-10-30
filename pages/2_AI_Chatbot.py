
import streamlit as st
from modules.chatbot import fin_advisor

st.title("🤖 FinGenie Chatbot (Free)")
st.write("Ask about budgeting, SIPs, emergency funds, or paste some text and ask a question about it.")

ctx = st.text_area("Optional: Paste finance text for context-aware answers (e.g., article excerpt, policy).")
user_input = st.text_input("Your question")

if st.button("Ask"):
    with st.spinner("Thinking..."):
        reply = fin_advisor(user_input, context_text=ctx)
    st.success(reply)
