from tools.faiss_tool import build_or_load_vectorstore
from agents.router_agent import router_agent
from agents.retrieval_agent import retrieval_agent
from agents.web_agent import web_agent
from agents.reasoning_agent import reasoning_agent
from core.logger import logger
from core.query_logger import log_query



def load_documents():
    with open("data/documents.txt", "r", encoding="utf-8") as f:
        docs = f.readlines()

    return [doc.strip() for doc in docs if doc.strip()]


docs = load_documents()
vectorstore = build_or_load_vectorstore(docs)

def run_synapseroute(query: str):
    route = router_agent(query)

    if route == "retrieval":
        context = retrieval_agent(vectorstore, query)
        answer = reasoning_agent(query, context)

    elif route == "web":
        context = web_agent(query)
        answer = reasoning_agent(query, context)

    else:
        answer = reasoning_agent(query)

    log_query(query, route, answer)

    return {
        "route": route,
        "answer": answer
    }

if __name__ == "__main__":
    logger.info("🚀 SynapseRoute started...")

    while True:
        q = input("\nAsk something (type exit to quit): ")
        if q.lower() == "exit":
            break

        result = run_synapseroute(q)

        print("\n===============================")
        print("Route:", result["route"])
        print("Answer:", result["answer"])
        print("===============================")
