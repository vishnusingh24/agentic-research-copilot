import os
import streamlit as st

from dotenv import load_dotenv

from rag.loader import load_document
from rag.splitter import split_documents
from rag.vector_store import create_vector_store
from rag.qa_chain import create_qa_chain

from rag.agent import run_agent
from rag.tools import (
    tavily_tool,
    document_tool
)

load_dotenv()

st.set_page_config(
    page_title="Research Copilot",
    page_icon="🔍",
    layout="wide"
)

st.title("🔍 Agentic Research Copilot")

# ==========================
# Chat History
# ==========================
if "messages" not in st.session_state:
    st.session_state.messages = []

# ==========================
# Display Previous Messages
# ==========================
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ==========================
# File Upload
# ==========================
uploaded_files = st.file_uploader(
    "Upload PDF, CSV, TXT Files",
    type=["pdf", "csv", "txt"],
    accept_multiple_files=True
)

# ==========================
# Sidebar
# ==========================
st.sidebar.title("Uploaded Files")

if uploaded_files:

    for file in uploaded_files:
        st.sidebar.write(f"📄 {file.name}")

    # ==========================
    # Load Documents
    # ==========================
    all_docs = []

    for uploaded_file in uploaded_files:

        os.makedirs(
            "uploads",
            exist_ok=True
        )

        file_path = os.path.join(
            "uploads",
            uploaded_file.name
        )

        with open(file_path, "wb") as f:
            f.write(
                uploaded_file.getbuffer()
            )

        docs = load_document(
            file_path
        )

        # Add metadata
        for doc in docs:
            doc.metadata[
                "source_file"
            ] = uploaded_file.name

        all_docs.extend(docs)

    # ==========================
    # Chunk Documents
    # ==========================
    chunks = split_documents(
        all_docs
    )

    # ==========================
    # Detect File Changes
    # ==========================
    current_files = sorted(
        [
            file.name
            for file in uploaded_files
        ]
    )

    if (
        "loaded_files" not in st.session_state
        or st.session_state.loaded_files != current_files
    ):

        with st.spinner(
            "Creating Vector Store..."
        ):

            st.session_state.vector_store = (
                create_vector_store(
                    chunks
                )
            )

        st.session_state.loaded_files = (
            current_files
        )

    vector_store = (
        st.session_state.vector_store
    )

    # ==========================
    # LLM + Retriever
    # ==========================
    llm, retriever = create_qa_chain(
        vector_store
    )

    # ==========================
    # Chat Input
    # ==========================
    question = st.chat_input(
        "Ask a Question"
    )

    if question:

        # ==========================
        # User Message
        # ==========================
        st.session_state.messages.append(
            {
                "role": "user",
                "content": question
            }
        )

        with st.chat_message(
            "user"
        ):
            st.markdown(
                question
            )

        # ==========================
        # Agent Execution
        # ==========================
        with st.spinner(
            "Agent Thinking..."
        ):

            answer = run_agent(
                question=question,
                retriever=retriever,
                llm=llm,
                tavily_tool=tavily_tool,
                document_tool=document_tool
            )

        # ==========================
        # Retrieve Sources
        # ==========================
        try:

            retrieved_docs = (
                retriever.invoke(
                    question
                )
            )

        except Exception:

            retrieved_docs = []

        # ==========================
        # Assistant Message
        # ==========================
        with st.chat_message(
            "assistant"
        ):
            st.markdown(
                answer
            )

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer
            }
        )

        # ==========================
        # Source Documents
        # ==========================
        if retrieved_docs:

            with st.expander(
                "📚 View Retrieved Sources"
            ):

                for i, doc in enumerate(
                    retrieved_docs
                ):

                    st.markdown(
                        f"### Source Chunk {i+1}"
                    )

                    st.write(
                        f"📄 File: {doc.metadata.get('source_file', 'Unknown')}"
                    )

                    st.write(
                        doc.page_content[:500]
                    )