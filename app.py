import streamlit as st
from pypdf import PdfReader

st.set_page_config(
    page_title="AI Study Assistant",
    page_icon="📚"
)

st.title("📚 AI Study Assistant")
st.write("Your personal Generative AI learning companion.")

st.header("Ask a Study Question")

question = st.text_input("Enter your question:")

if st.button("Get Answer"):
    if question:
        st.info("Your question: " + question)
        st.write("Welcome! Your study assistant is ready.")

st.header("Upload Study PDF")

uploaded_file = st.file_uploader(
    "Upload your PDF",
    type=["pdf"]
)

if uploaded_file:
    reader = PdfReader(uploaded_file)
    pdf_text = ""

    for page in reader.pages:
        pdf_text += page.extract_text() or ""

    st.success("PDF uploaded successfully!")
    st.write(pdf_text[:2000])

st.header("Study Summary")

if uploaded_file:
    if st.button("Generate Summary"):
        summary = " ".join(pdf_text.split()[:100])
        st.write(summary)

st.header("Calculator")

number1 = st.number_input("First number")
number2 = st.number_input("Second number")

if st.button("Calculate"):
    st.write("Result:", number1 + number2)

st.success("AI Study Assistant is running!")
