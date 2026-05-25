import streamlit as st

st.title("📰 Fake News Detector")

news = st.text_area("Enter News Here")

fake_words = [
    "fake",
    "rumour",
    "shocking",
    "viral",
    "clickbait",
    "scam",
    "aliens"
]

if st.button("Detect"):

    news_lower = news.lower()

    if any(word in news_lower for word in fake_words):
        st.error("🚨 FAKE NEWS DETECTED")
    else:
        st.success("✅ REAL NEWS")