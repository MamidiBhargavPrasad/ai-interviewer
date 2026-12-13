# Utility helpers used by the interview app.

import os

from dotenv import load_dotenv
import streamlit as st
from pypdf import PdfReader

# Load .env once when this module starts.
load_dotenv()


def get_key(name):
    """Get an API key from the environment or Streamlit secrets."""
    value = os.getenv(name)
    if value:
        return value

    # Check deployment secrets only when environment values are missing.
    try:
        value = st.secrets[name]
    except Exception:
        value = None

    if not value:
        raise Exception(f"A required API key is missing. Open your .env file, add {name}, and restart the app.")

    return value


def read_resume(uploaded_file):
    """Read and clean text from an uploaded PDF."""
    # Check the file name again even though the uploader filters PDFs.
    file_name = getattr(uploaded_file, "name", "")
    if not file_name.lower().endswith(".pdf"):
        raise Exception("That file is not a PDF. Please upload your resume as a .pdf file.")

    try:
        reader = PdfReader(uploaded_file)
        if getattr(reader, "is_encrypted", False):
            raise Exception("encrypted")

        # Join text from every page, keeping a blank line between pages.
        parts = []
        for page in reader.pages:
            parts.append(page.extract_text() or "")
        text = "\n\n".join(parts).strip()
    except Exception:
        raise Exception("I couldn't open this PDF. It may be damaged or password-protected. Please try another file.")

    if len(text) < 100:
        raise Exception("I couldn't find any text in this PDF. It may be a scanned picture. Please upload a PDF where you can select and copy the text.")

    return text[:6000]


def clean_one_line(text, max_length):
    """Turn text into one clean line and limit its length."""
    # Replace all whitespace with single spaces so line breaks cannot sneak in.
    cleaned = " ".join(str(text).split())
    return cleaned[:max_length]
