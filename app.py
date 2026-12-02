
import streamlit as st
import io

from pdf_processor import extract_text_from_pdf, create_chunks

st.set_page_config(
    page_title="AI Research Paper Assistant",
    page_icon="📚",
    layout="wide"
)

st.title("📚 AI Research Paper Assistant")

st.write(
    "Upload research papers, generate AI summaries "
    "and ask questions about your research."
)

# PDF Upload
uploaded_files = st.file_uploader(
    "Upload Research Papers",
    type=["pdf"],
    accept_multiple_files=True
)

if uploaded_files:

    for file in uploaded_files:

        st.divider()
        st.header("📄 " + file.name)

        # Extract PDF text
        if st.button("Process PDF", key="process_" + file.name):

            with st.spinner("Reading PDF..."):

                pdf_bytes = io.BytesIO(file.getvalue())

                pages = extract_text_from_pdf(pdf_bytes)
                chunks = create_chunks(pages)

                st.session_state[file.name + "_pages"] = pages
                st.session_state[file.name + "_chunks"] = chunks

            st.success("PDF processed successfully!")

        # Display processed information
        if file.name + "_chunks" in st.session_state:

            chunks = st.session_state[file.name + "_chunks"]
            pages = st.session_state[file.name + "_pages"]

            st.success(f"Total Pages: {len(pages)}")
            st.info(f"Total Chunks: {len(chunks)}")

            # Display extracted text
            with st.expander("View Extracted Text"):

                for index, chunk in enumerate(chunks):

                    st.write(
                        f"Chunk {index + 1} | Page {chunk['page']}"
                    )

                    st.write(chunk["text"])
                    st.divider()

            # AI Summarization
            st.subheader("🤖 AI Research Paper Summary")

            if st.button("Generate AI Summary", key="summary_" + file.name):

                with st.spinner("Generating AI summary..."):

                    from summarizer import summarize_chunks

                    summaries = summarize_chunks(chunks)

                    final_summary = "\n\n".join(summaries)

                    st.session_state[file.name + "_summary"] = final_summary

                st.success("Summary generated successfully!")

            if file.name + "_summary" in st.session_state:

                st.write(st.session_state[file.name + "_summary"])

            # Question Answering
            st.subheader("💬 Ask Questions About Your Paper")

            question = st.text_input(
                "Enter your question:",
                key="question_" + file.name
            )

            if st.button("Get Answer", key="answer_" + file.name):

                if question.strip():

                    with st.spinner("Finding your answer..."):

                        from qa import answer_question

                        answer = answer_question(question, chunks)

                    st.success("AI Answer")
                    st.write(answer)

                else:

                    st.warning("Please enter a question.")

else:

    st.info("Please upload a research paper PDF to get started.")

st.divider()

st.caption("AI Research Paper Assistant | Built with Python and Streamlit")
