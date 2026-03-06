import re
import streamlit as st
from modules.document_loader import load_pdf
from modules.clause_analyzer import detect_clauses, keyword_summary

st.set_page_config(page_title="📄 Legal Contract Keyword Highlighter", layout="wide")
st.title("📄 Legal Contract Keyword Highlighter")

uploaded_file = st.file_uploader("Upload Contract PDF", type=["pdf"])

if uploaded_file:
    text = load_pdf(uploaded_file)
    st.success("Document Loaded!")

    st.subheader("⚡ Important Clauses Detected")
    for clause in detect_clauses(text):
        # Highlight keywords in bold
        highlighted = clause
        for k in detect_clauses.__globals__['KEYWORDS']:
            highlighted = re.sub(f"(?i)({k})", r"**\1**", highlighted)
        st.markdown(f"- {highlighted}")

    st.subheader("📝 Contract Summary (Top Sentences)")
    for s in keyword_summary(text, top_n=7):
        st.write("-", s)