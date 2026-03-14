from src.retrieval.rag_engine import retrieve_docs


def handle_txt_query(question):

    docs = retrieve_docs(question)

    context = "\n".join([d.page_content for d in docs])

    return context