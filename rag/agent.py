def run_agent(
    question,
    retriever,
    llm,
    tavily_tool,
    document_tool
):

    # ==========================
    # Planning Step
    # ==========================
    planner_prompt = f"""
You are a planning agent.

Decide which tool should answer the question.

Available tools:

1. document
   - Use for uploaded files
   - Resume questions
   - CSV questions
   - PDF questions

2. web
   - Use for latest news
   - Current events
   - Recent updates
   - Trends

3. both
   - Use when both uploaded documents
     and web information are needed

Question:

{question}

Respond with ONLY one word:

document

or

web

or

both
"""

    decision = llm.invoke(
        planner_prompt
    ).content.strip().lower()

    print(
        f"\nAgent Decision: {decision}"
    )

    # ==========================
    # Execute Tool
    # ==========================
    if decision == "web":

        context = tavily_tool(
            question
        )

    elif decision == "both":

        doc_context = document_tool(
            question,
            retriever
        )

        web_context = tavily_tool(
            question
        )

        context = f"""
DOCUMENTS:

{doc_context}

WEB:

{web_context}
"""

    else:

        context = document_tool(
            question,
            retriever
        )

    # ==========================
    # Final Answer
    # ==========================
    final_prompt = f"""
You are an intelligent research assistant.

Answer the question using
the provided context.

Context:

{context}

Question:

{question}
"""

    answer = llm.invoke(
        final_prompt
    )

    return answer.content