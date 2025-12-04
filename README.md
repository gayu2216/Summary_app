# Document Summary Generator

A web-based application built with Streamlit that generates AI-powered summaries of documents (PDF, PPT, TXT) using Google's Gemini API.

## Features

- 📄 Support for multiple file formats: PDF, PPT/PPTX, TXT
- 🤖 AI-powered summaries using Google Gemini API
- 📥 Download summaries as text files
- 🎨 Clean and intuitive user interface

## Installation

1. Clone or download this repository

2. Install the required dependencies:
pip install -r requirements.txt## Setup

1. Get your Gemini API key:
   - Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Sign in with your Google account
   - Create a new API key

2. Run the Streamlit app:
streamlit run app.py
3. The app will open in your default web browser

## Usage

1. Enter your Gemini API key in the sidebar
2. Upload a PDF, PPT, or TXT file
3. Click "Generate Summary" to get an AI-powered summary
4. Download the summary if needed

## Supported File Formats

- **PDF**: `.pdf` files
- **PowerPoint**: `.ppt` and `.pptx` files
- **Text**: `.txt` files

## Requirements

- Python 3.7+
- Streamlit
- Google Generative AI SDK
- PyPDF2 (for PDF processing)
- python-pptx (for PowerPoint processing)

## Notes

- The API key is stored only in the session and not saved
- Large files may take longer to process
- Make sure you have sufficient API quota for Gemini API