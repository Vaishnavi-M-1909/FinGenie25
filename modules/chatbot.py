
import streamlit as st
from transformers import pipeline

@st.cache_resource(show_spinner=False)
def get_qa_pipeline():
    return pipeline("question-answering", model="distilbert-base-cased-distilled-squad")

def basic_fin_faq():
    return {
        "what is sip": "A Systematic Investment Plan (SIP) is an automated, periodic investment in mutual funds, helping with rupee-cost averaging and discipline.",
        "how to start emergency fund": "Target 3–6 months of expenses. Keep it liquid (high-interest savings or liquid fund). Automate monthly transfers.",
        "how to reduce credit card interest": "Always pay in full before due date, consider balance transfer to lower APR, avoid cash advances, and negotiate interest with bank.",
        "how much should i save": "A simple rule is 50-30-20: 50% needs, 30% wants, 20% savings/investments. Adjust by goals and risk tolerance.",
    }

def fin_advisor(prompt, context_text=None):
    prompt_l = (prompt or "").lower().strip()
    if not prompt_l:
        return "Ask me about SIPs, budgeting, credit cards, or paste some text for context-aware answers."
    for k, v in basic_fin_faq().items():
        if k in prompt_l:
            return v
    if context_text and len(context_text) > 50:
        try:
            qa = get_qa_pipeline()
            out = qa(question=prompt, context=context_text[:4000])
            ans = out.get("answer")
            if ans and isinstance(ans, str) and ans.strip():
                return ans
        except Exception:
            pass
    return "I am a lightweight, free advisor. Try asking about SIPs, emergency funds, budgeting, or paste some text for context-aware Q&A."
