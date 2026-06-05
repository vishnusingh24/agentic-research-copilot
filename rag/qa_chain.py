from langchain_ollama import ChatOllama

def create_qa_chain(vector_store):

    llm = ChatOllama(
        model="llama3.1:8b",
        temperature=0
    )

    retriever = vector_store.as_retriever(
        search_kwargs={"k": 8}
    )

    return llm, retriever