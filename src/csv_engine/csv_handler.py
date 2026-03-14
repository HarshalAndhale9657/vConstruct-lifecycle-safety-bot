from src.csv_engine.csv_query_engine import query_baseline, query_monthly
from src.router.time_parser import extract_month


def handle_csv_query(question, baseline_df, monthly_df, topic):

    month = extract_month(question)

    if month:
        result = query_monthly(monthly_df, topic, month)
    else:
        result = query_baseline(baseline_df, topic)

    return result