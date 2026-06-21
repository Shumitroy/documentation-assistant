"""
Streamlit web interface for the Documentation Assistant.
"""

import streamlit as st

from agent import DocumentationAssistant
from src.logger import setup_logger


logger = setup_logger()

st.set_page_config(
    page_title="Documentation Assistant",
    page_icon="📝",
    layout="wide"
)

st.title("📝 Generative AI Documentation Assistant")

st.caption(
    "Research prototype for generating documentation from code, meeting transcripts, and raw notes."
)

assistant = DocumentationAssistant()

use_case_label = st.selectbox(
    "Choose documentation task",
    [
        "Code to README/API documentation",
        "Meeting transcript to summary",
        "Raw notes to structured documentation"
    ]
)

use_case_map = {
    "Code to README/API documentation": "code",
    "Meeting transcript to summary": "meeting",
    "Raw notes to structured documentation": "notes"
}

uploaded_file = st.file_uploader(
    "Upload a file",
    type=["txt", "py", "md"]
)

manual_input = st.text_area(
    "Or paste your input here",
    height=250,
    placeholder="Paste code, transcript, or raw notes here..."
)

if uploaded_file is not None:
    input_text = uploaded_file.read().decode("utf-8")
    logger.info(f"Uploaded file received: {uploaded_file.name}")
else:
    input_text = manual_input

if st.button("Generate Documentation"):

    if not input_text.strip():
        st.warning("Please upload a file or paste input text.")

    else:
        with st.spinner("Generating documentation and quality evaluation..."):

            result = assistant.run(
                input_text=input_text,
                use_case=use_case_map[use_case_label]
            )

        if "error" in result:
            st.error(result["error"])
            logger.error(result["error"])

        else:
            st.success("Documentation generated successfully.")

            col1, col2 = st.columns(2)

            with col1:
                st.subheader("Generated Documentation")
                st.markdown(result["generated_documentation"])

                st.download_button(
                    label="Download Documentation",
                    data=result["generated_documentation"],
                    file_name="generated_documentation.md",
                    mime="text/markdown"
                )

            with col2:
                st.subheader("Quality Evaluation")
                st.markdown(result["evaluation"])

                st.download_button(
                    label="Download Evaluation",
                    data=result["evaluation"],
                    file_name="evaluation_report.md",
                    mime="text/markdown"
                )