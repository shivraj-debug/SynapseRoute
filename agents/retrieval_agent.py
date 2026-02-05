from tools.faiss_tool import search_faiss


def retrieval_agent(vectorstore, query: str):
    docs = search_faiss(vectorstore, query, k=4)
    return docs
