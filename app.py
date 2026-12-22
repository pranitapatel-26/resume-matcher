import streamlit as st
from pypdf import PdfReader
from google import genai

st.title("AI Resume Matcher")

api_key = st.text_input("Gemini API key", type="password")
resume = st.file_uploader("Upload your resume (PDF)", type="pdf")
job = st.text_area("Paste the job description")

if st.button("Analyse"):
    if not (api_key and resume and job):
        st.warning("Please add the key, resume and job description.")
    else:
        reader = PdfReader(resume)
        text = "\n".join(page.extract_text() or "" for page in reader.pages)

        prompt = f"""Compare this resume with the job description.
Give: 1) matching skills 2) missing skills 3) three suggestions.
Do not invent skills that are not in the resume.

RESUME:
{text}

JOB DESCRIPTION:
{job}"""

        try:
            client = genai.Client(api_key=api_key)
            with st.spinner("Analysing..."):
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite", contents=prompt
                )
            st.write(response.text)
        except Exception as e:
            st.error(f"Something went wrong: {e}")
