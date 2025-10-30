
import streamlit as st
from modules.youtube_scraper import search_youtube_videos

st.title("🌐 Financial Insights (YouTube)")

topic = st.text_input("Enter a topic (e.g., saving, investing):", "saving money")
type_filter = st.selectbox("Content Type", ["Short Videos (<1 min)", "Long Videos"])

if st.button("Search"):
    with st.spinner("Fetching content..."):
        short = True if "Short" in type_filter else False
        try:
            results = search_youtube_videos(topic, short=short, max_results=10)
        except Exception as e:
            st.error(f"Failed to fetch: {e}")
            results = []

        if not results:
            st.warning("No results found. Try a different topic.")
        else:
            for link in results:
                st.markdown(f"- [{link}]({link})")
