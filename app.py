import streamlit as st
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(page_title="AI Study Assistant", page_icon="📚")

st.title("📚 AI Study Assistant")
st.write("Your personal study companion.")

uploaded_file = st.file_uploader("Upload your study PDF", type=["pdf"])

if uploaded_file:
    reader = PdfReader(uploaded_file)
    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    sentences = [s.strip() for s in text.split(".") if s.strip()]

    st.success("PDF uploaded successfully!")

    question = st.text_input("Ask a question from your PDF")

    if st.button("Find Answer"):
        if question and sentences:
            vectorizer = TfidfVectorizer()
            matrix = vectorizer.fit_transform(sentences + [question])
            scores = cosine_similarity(matrix[-1], matrix[:-1]).flatten()
            best_index = scores.argmax()

            st.subheader("Retrieved Answer")
            st.write(sentences[best_index])
        else:
            st.warning("Please upload a PDF with readable text and enter a question.")

    if st.button("Generate Summary"):
        st.subheader("Study Summary")
        st.write(" ".join(sentences[:5]))

st.header("Calculator")
a = st.number_input("First number")
b = st.number_input("Second number")

if st.button("Calculate"):
    st.write("Result:", a + b)

