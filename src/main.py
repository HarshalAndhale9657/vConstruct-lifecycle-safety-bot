from src.router.query_classifier import classify_query
from src.topic_matcher.topic_detector import detect_topic
from src.retrieval.rag_engine import retrieve_docs
from src.csv_engine.csv_handler import handle_csv_query
from src.data_loader.load_csv_data import load_csv_data
from src.synthesis.response_generator import generate_answer


def answer_question(question, baseline_df, monthly_df):

    query_type = classify_query(question)

    topics = baseline_df["topic_name"].unique()

    topic = detect_topic(question, topics)

    if query_type == "TXT":

        docs = retrieve_docs(question)

        context = "\n".join([d.page_content for d in docs])

        answer = generate_answer(question, context)

        final_answer = f"""
Query Type: TXT
Source Used: TXT Documents (RAG Retrieval)

Answer:
{answer}
"""

        return final_answer


    elif query_type == "CSV":

        result = handle_csv_query(
            question,
            baseline_df,
            monthly_df,
            topic
        )

        answer = generate_answer(question, str(result))

        final_answer = f"""
Query Type: CSV
Source Used: Structured CSV Data

Answer:
{answer}
"""

        return final_answer


    else:  # HYBRID

        docs = retrieve_docs(question)

        txt_context = "\n".join([d.page_content for d in docs])

        csv_result = handle_csv_query(
            question,
            baseline_df,
            monthly_df,
            topic
        )

        combined_context = txt_context + "\n\nCSV Result:\n" + str(csv_result)

        answer = generate_answer(question, combined_context)

        final_answer = f"""
Query Type: HYBRID
Source Used: TXT Documents + CSV Data

Answer:
{answer}
"""

        return final_answer


def main():

    baseline_df, monthly_df = load_csv_data()

    question = input("Ask question: ")

    result = answer_question(question, baseline_df, monthly_df)

    print(result)


if __name__ == "__main__":
    main()