import os
import hashlib
import streamlit as st

from pdf_processor import extract_text_from_file
from text_splitter import split_text
from embeddings import get_embeddings
from vector_store import create_vector_store
from rag_pipeline import generate_answer


st.title("📄 Offline Document Research Assistant")


# Load embeddings only once
@st.cache_resource
def load_embeddings():
    return get_embeddings()


uploaded_file = st.file_uploader(
    "Upload a document",
    type=[
        "pdf", "doc", "docx", "txt", "md", "rtf",
        "ppt", "pptx", "xls", "xlsx", "csv"
    ]
)


if uploaded_file:

    # Calculate file hash
    file_hash = hashlib.md5(
        uploaded_file.getbuffer()
    ).hexdigest()[:12]

    # Process document only when a new file is uploaded
    if (
        "file_hash" not in st.session_state
        or st.session_state.file_hash != file_hash
    ):

        os.makedirs("data/pdfs", exist_ok=True)

        file_path = os.path.join(
            "data/pdfs",
            uploaded_file.name
        )

        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        try:

            # Extract text
            text = extract_text_from_file(file_path)

            if not text.strip():
                st.error(
                    "Could not extract text from this file."
                )
                st.stop()

            # Split text
            chunks = split_text(text)

            # Load embeddings
            embeddings = load_embeddings()

            # Separate collection for each document
            collection_name = "doc_" + file_hash

            # Create vector store
            vector_store = create_vector_store(
                chunks,
                embeddings,
                collection_name
            )

            # Store everything in session
            st.session_state.file_hash = file_hash
            st.session_state.vector_store = vector_store
            st.session_state.chunk_count = len(chunks)

        except Exception as e:

            st.error(
                f"Error processing file: {e}"
            )
            st.stop()


    # Use already processed vector store
    vector_store = st.session_state.vector_store

    st.success(
        "Document processed successfully! ✅"
    )

    st.write(
        f"Total chunks: {st.session_state.chunk_count}"
    )


    # Ask questions
    question = st.text_input(
        "Ask a question about your document:"
    )


    if question:

        # Retrieve relevant chunks
        results = vector_store.similarity_search(
            question,
            k=6
        )

        # Create context
        context = "\n\n".join(
            doc.page_content
            for doc in results
        )

        # Generate answer
        answer = generate_answer(
            question,
            context
        )

        st.subheader("Answer")

        st.write(answer)