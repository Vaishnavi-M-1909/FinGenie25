
import streamlit as st
from modules.extract_statement import process_statement_pdf
from modules.notifier import notify_user

st.set_page_config(page_title="FinGenie", page_icon="💰", layout="wide")

with open("styles/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

st.sidebar.image("assets/fingenie_logo.png", width=140)
st.sidebar.title("FinGenie Menu")
menu = st.sidebar.radio("Go to", ["Dashboard", "AI Chatbot", "Financial Insights"])

st.markdown('<div class="fingenie-header"><h1>💰 FinGenie</h1><span class="fingenie-badge">MVP</span></div>', unsafe_allow_html=True)
st.caption("Helping students & young adults manage money smarter.")

uploaded_file = st.file_uploader("📂 Upload Your Bank Statement (PDF)", type=["pdf"])

if uploaded_file:
    with st.spinner("Processing your statement..."):
        df = process_statement_pdf(uploaded_file)
        if df.empty:
            st.warning("I couldn't extract transactions. Try another statement or a clearer PDF.")
        else:
            st.success("✅ Statement processed! See the Dashboard page.")
            st.session_state["data"] = df
else:
    notify_user("Upload a bank statement to unlock the dashboard.")
