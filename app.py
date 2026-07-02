import streamlit as st
import joblib
import re
import string
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from PyPDF2 import PdfReader

# Download NLTK resources
nltk.download("punkt")
nltk.download("stopwords")
nltk.download("wordnet")

# Load saved files
model = joblib.load("resume_screening_model.pkl")
tfidf = joblib.load("tfidf_vectorizer.pkl")
le = joblib.load("label_encoder.pkl")

stop_words = set(stopwords.words("english"))
lemmatizer = WordNetLemmatizer()

# -----------------------------
# Text Cleaning Function
# -----------------------------
def clean_text(text):
    text = text.lower()
    text = text.replace("â¢", " ")
    text = text.encode("ascii", "ignore").decode()
    text = re.sub(r"\d+", " ", text)

    words = word_tokenize(text)
    clean_words = []

    for word in words:
        if word.startswith("http") or word.startswith("www"):
            continue

        if "@" in word:
            continue

        if word.isdigit():
            continue

        if word in string.punctuation:
            continue

        if word in stop_words:
            continue

        clean_words.append(lemmatizer.lemmatize(word))

    return " ".join(clean_words)


# -----------------------------
# Streamlit UI
# -----------------------------
st.set_page_config(page_title="Resume Screening", page_icon="📄")

st.title("📄 Resume Screening System")
st.write("Upload a Resume (PDF/TXT) or Paste Resume Text.")

option = st.radio(
    "Choose Input Method",
    ["Upload Resume", "Paste Resume Text"]
)

resume_text = ""

# Upload Resume
if option == "Upload Resume":

    uploaded_file = st.file_uploader(
        "Upload Resume",
        type=["pdf", "txt"]
    )

    if uploaded_file is not None:

        if uploaded_file.type == "application/pdf":

            pdf = PdfReader(uploaded_file)

            for page in pdf.pages:
                resume_text += page.extract_text()

        else:
            resume_text = uploaded_file.read().decode("utf-8")

# Paste Resume
else:
    resume_text = st.text_area(
        "Paste Resume Here",
        height=300
    )

# Job Description
job_description = st.text_area(
    "Paste Job Description (Optional)",
    height=200
)

# Prediction
if st.button("Predict Category"):

    if resume_text.strip() == "":
        st.warning("Please upload or enter a resume.")

    else:
        # Clean Resume
        cleaned = clean_text(resume_text)

        # Predict Category
        vector = tfidf.transform([cleaned])
        prediction = model.predict(vector)
        category = le.inverse_transform(prediction)[0]

        st.success(f"🎯 Predicted Category: {category}")

        # Create Report
        report = f"""
Resume Screening Report
=======================

Predicted Category:
{category}

"""

        # -----------------------------
        # Missing Skills
        # -----------------------------
        if job_description.strip() != "":

            cleaned_job = clean_text(job_description)

            resume_words = set(cleaned.split())
            job_words = set(cleaned_job.split())

            missing_skills = sorted(job_words - resume_words)

            st.subheader("❌ Missing Skills")

            if len(missing_skills) > 0:

                for skill in missing_skills:
                    st.write("•", skill)

                report += "Missing Skills\n"
                report += "--------------\n"

                for skill in missing_skills:
                    report += f"- {skill}\n"

            else:
                st.success("No missing skills found.")
                report += "No missing skills found.\n"

        # -----------------------------
        # Download Report
        # -----------------------------
        st.download_button(
            label="📥 Download Resume Analysis Report",
            data=report,
            file_name="resume_analysis_report.txt",
            mime="text/plain"
        )