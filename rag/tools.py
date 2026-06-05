from rag.web_search import search_web

# ==========================
# Tavily Web Tool
# ==========================

def tavily_tool(query):

    return search_web(query)


# ==========================
# Document Retrieval Tool
# ==========================

def document_tool(question, retriever):

    docs = retriever.invoke(question)

    context = "\n\n".join(
        [
            doc.page_content[:1000]
            for doc in docs
        ]
    )

    return context