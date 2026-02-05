import os
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

VECTORSTORE_PATH = "vectorstore/faiss_index"


def build_or_load_vectorstore(docs):
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

    if os.path.exists(VECTORSTORE_PATH):
        return FAISS.load_local(
            VECTORSTORE_PATH,
            embeddings,
            allow_dangerous_deserialization=True
        )

    vectorstore = FAISS.from_texts(docs, embeddings)
    vectorstore.save_local(VECTORSTORE_PATH)
    return vectorstore


def search_faiss(vectorstore, query, k=3):
    results = vectorstore.similarity_search(query, k=k)
    return [doc.page_content for doc in results]
