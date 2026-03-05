import streamlit as st
import requests
import json

# Configuration
import streamlit as st
import requests
import json
import os

# Configuration
API_BASE_URL = "http://localhost:5000/api"

st.set_page_config(
    page_title="Note-Query RAG",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Note-Query: AI Study Assistant")
st.markdown("""
Ask questions about your uploaded study notes. 
This interface connects to the **Flask RAG Microservice**.
""")

# Initialize session state for document ID
if "document_id" not in st.session_state:
    st.session_state["document_id"] = None
if "document_name" not in st.session_state:
    st.session_state["document_name"] = None

# Sidebar for configuration or status
with st.sidebar:
    st.header("Settings")
    backend_url = st.text_input("Backend API Base URL", value=API_BASE_URL)
    st.info("Ensure the Flask backend is running before asking questions.")
    
    st.divider()
    
    st.header("Upload Document")
    uploaded_file = st.file_uploader("Upload a PDF note", type=["pdf"])
    if st.button("Upload"):
        if uploaded_file is not None:
            with st.spinner("Uploading and processing document..."):
                try:
                    files = {"file": (uploaded_file.name, uploaded_file.getvalue(), "application/pdf")}
                    response = requests.post(f"{backend_url}/upload", files=files, timeout=120)
                    if response.status_code == 200:
                        data = response.json()
                        st.session_state["document_id"] = data["document_id"]
                        st.session_state["document_name"] = data["document_name"]
                        st.success(f"Successfully uploaded {data['document_name']} ({data['pages']} pages)")
                    else:
                        st.error(f"Error uploading: {response.json().get('error', 'Unknown error')}")
                except Exception as e:
                    st.error(f"Connection error: {e}")
        else:
            st.warning("Please select a file first.")
            
    if st.session_state["document_id"]:
        st.success(f"Active Document: {st.session_state['document_name']}")
        if st.button("Get Summary"):
            with st.spinner("Generating summary..."):
                try:
                    response = requests.get(f"{backend_url}/summary?document_id={st.session_state['document_id']}", timeout=60)
                    if response.status_code == 200:
                        st.markdown("### Document Summary")
                        st.write(response.json().get("summary", "No summary available."))
                    else:
                        st.error("Failed to fetch summary.")
                except Exception as e:
                    st.error(f"Error fetching summary: {e}")

# Main Chat Interface
if st.session_state["document_id"]:
    st.header(f"Chat about: {st.session_state['document_name']}")
    # Question input
    question = st.text_input("Enter your question:", placeholder="e.g., Where does photosynthesis occur?")

    if st.button("Get Answer", type="primary"):
        if not question:
            st.warning("Please enter a question.")
        else:
            with st.spinner("Retrieving context and generating answer..."):
                try:
                    response = requests.post(
                        f"{backend_url}/ask",
                        json={
                            "question": question,
                            "document_id": st.session_state["document_id"]
                        },
                        timeout=60
                    )
                    
                    if response.status_code == 200:
                        data = response.json()

                        # Display Results
                        st.subheader("Answer")
                        st.write(data.get("answer", "No answer received."))

                        # Display Sources
                        source_page = data.get("source_page")
                        confidence = data.get("confidence")
                        
                        col1, col2 = st.columns(2)
                        with col1:
                            if source_page is not None:
                                st.info(f"Source Page: {source_page}")
                            else:
                                st.info("No specific source referenced.")
                        with col2:
                            if confidence is not None:
                                st.info(f"Confidence Score: {confidence:.2f}")
                    else:
                        st.error(f"Error asking question: {response.json().get('error', 'Unknown error')}")

                except requests.exceptions.ConnectionError:
                    st.error("Could not connect to the Flask backend. Is it running?")
                except Exception as e:
                    st.error(f"An error occurred: {str(e)}")
else:
    st.info("Please upload a document from the sidebar to start asking questions.")

# Footer
st.divider()
st.caption("Powered by pgvector, Sentence-Transformers, and LM Studio")

