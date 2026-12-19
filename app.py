import streamlit as st
import numpy as np
import faiss

from pypdf import PdfReader
from sentence_transformers import SentenceTransformer

st.set_page_config(
    page_title="AI Study Assistant",
    page_icon="📚"
)

st.title("📚 AI Study Assistant")
st.write("Your personal AI-powered study companion.")

@st.cache_resource
def load_model():
    return SentenceTransformer("all-MiniLM-L6-v2")

with st.spinner("Loading study assistant..."):
    model = load_model()

st.header("1. Chat With Your PDF")

uploaded_file = st.file_uploader(
    "Upload your study PDF",
    type=["pdf"]
)

if uploaded_file:
    reader = PdfReader(uploaded_file)
    pdf_text = ""

    for page in reader.pages:
        pdf_text += page.extract_text() or ""

    chunks = [
        pdf_text[i:i + 500]
        for i in range(0, len(pdf_text), 500)
        if pdf_text[i:i + 500].strip()
    ]

    if chunks:
        with st.spinner("Processing PDF..."):
            embeddings = model.encode(chunks)
            vectors = np.array(embeddings).astype("float32")

            index = faiss.IndexFlatL2(vectors.shape[1])
            index.add(vectors)

        st.success("PDF processed successfully!")

        question = st.text_input(
            "Ask a question about your PDF"
        )

        if st.button("Find Answer"):
            if question.strip():
                query_vector = model.encode([question])
                query_vector = np.array(query_vector).astype("float32")

                distances, indices = index.search(
                    query_vector,
                    min(3, len(chunks))
                )

                st.subheader("Relevant PDF Content")

                for i in indices[0]:
                    if i < len(chunks):
                        st.write(chunks[i])
            else:
                st.warning("Please enter a question.")

        st.header("2. Study Summary")

        if st.button("Generate Summary"):
            summary = " ".join(pdf_text.split()[:150])
            st.write(summary)

    else:
        st.warning("No readable text found in the PDF.")

st.header("3. Study Calculator")

number1 = st.number_input("First number", value=0.0)
number2 = st.number_input("Second number", value=0.0)

operation = st.selectbox(
    "Choose operation",
    ["Addition", "Subtraction", "Multiplication", "Division"]
)

if st.button("Calculate"):
    if operation == "Addition":
        result = number1 + number2
    elif operation == "Subtraction":
        result = number1 - number2
    elif operation == "Multiplication":
        result = number1 * number2
    else:
        result = (
            number1 / number2
            if number2 != 0
            else "Cannot divide by zero"
        )

    st.success(f"Result: {result}")

st.divider()
st.write("Built as a Generative AI Capstone Project.")

