import streamlit as st
import os
from pathlib import Path
import google.generativeai as genai
from PyPDF2 import PdfReader
import pptx
from io import BytesIO

# Configure page
st.set_page_config(
    page_title="Document Summary Generator",
    page_icon="📄",
    layout="wide"
)

# Title
st.title("📄 Document Summary Generator")
st.markdown("Upload a PDF, PPT, or TXT file to get an AI-powered summary using Gemini API")

# Sidebar for API key
with st.sidebar:
    st.header("⚙️ Configuration")
    api_key = st.text_input("Enter your Gemini API Key", type="password", help="Get your API key from https://makersuite.google.com/app/apikey")
    
    if api_key:
        genai.configure(api_key=api_key)
        st.success("API Key configured!")
    else:
        st.warning("Please enter your Gemini API key to continue")

# File upload
uploaded_file = st.file_uploader(
    "Choose a file",
    type=['pdf', 'ppt', 'pptx', 'txt'],
    help="Supported formats: PDF, PPT/PPTX, TXT"
)

def extract_text_from_pdf(file):
    """Extract text from PDF file"""
    try:
        pdf_reader = PdfReader(file)
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text() + "\n"
        return text
    except Exception as e:
        st.error(f"Error reading PDF: {str(e)}")
        return None

def extract_text_from_ppt(file):
    """Extract text from PowerPoint file"""
    try:
        presentation = pptx.Presentation(file)
        text = ""
        for slide in presentation.slides:
            for shape in slide.shapes:
                if hasattr(shape, "text"):
                    text += shape.text + "\n"
        return text
    except Exception as e:
        st.error(f"Error reading PPT: {str(e)}")
        return None

def extract_text_from_txt(file):
    """Extract text from TXT file"""
    try:
        text = file.read().decode('utf-8')
        return text
    except Exception as e:
        st.error(f"Error reading TXT file: {str(e)}")
        return None

def get_summary(text, api_key):
    """Get summary from Gemini API"""
    try:
        model = genai.GenerativeModel('gemini-pro')
        
        prompt = f"""Please provide a comprehensive summary of the following document. 
        Include key points, main ideas, and important details.
        
        Document content:
        {text}
        
        Summary:"""
        
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        st.error(f"Error generating summary: {str(e)}")
        return None

# Main processing
if uploaded_file is not None:
    if not api_key:
        st.error("⚠️ Please enter your Gemini API key in the sidebar to generate summaries")
    else:
        # Display file info
        file_details = {
            "Filename": uploaded_file.name,
            "FileType": uploaded_file.type,
            "FileSize": f"{uploaded_file.size / 1024:.2f} KB"
        }
        
        col1, col2 = st.columns(2)
        with col1:
            st.subheader("📋 File Information")
            for key, value in file_details.items():
                st.write(f"**{key}:** {value}")
        
        # Extract text based on file type
        with st.spinner("Extracting text from file..."):
            file_extension = Path(uploaded_file.name).suffix.lower()
            
            if file_extension == '.pdf':
                extracted_text = extract_text_from_pdf(uploaded_file)
            elif file_extension in ['.ppt', '.pptx']:
                extracted_text = extract_text_from_ppt(uploaded_file)
            elif file_extension == '.txt':
                extracted_text = extract_text_from_txt(uploaded_file)
            else:
                st.error("Unsupported file format")
                extracted_text = None
        
        if extracted_text:
            # Display extracted text preview
            with col2:
                st.subheader("📝 Extracted Text Preview")
                st.text_area(
                    "Preview (first 500 characters)",
                    extracted_text[:500] + "..." if len(extracted_text) > 500 else extracted_text,
                    height=150,
                    disabled=True
                )
            
            # Generate summary
            if st.button("🚀 Generate Summary", type="primary"):
                with st.spinner("Generating summary using Gemini AI..."):
                    summary = get_summary(extracted_text, api_key)
                    
                    if summary:
                        st.success("Summary generated successfully!")
                        st.subheader("📊 Summary")
                        st.write(summary)
                        
                        # Download summary option
                        st.download_button(
                            label="📥 Download Summary",
                            data=summary,
                            file_name=f"summary_{uploaded_file.name}.txt",
                            mime="text/plain"
                        )
        else:
            st.error("Failed to extract text from the file. Please try another file.")

# Footer
st.markdown("---")
st.markdown("**Note:** This app uses Google's Gemini API to generate summaries. Make sure you have a valid API key.")