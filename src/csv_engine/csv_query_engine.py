import pandas as pd


def query_baseline(df, topic):

    result = df[df["topic_name"].str.contains(topic, case=False)]

    return result


def query_monthly(df, topic, month):

    result = df[
        (df["topic_name"].str.contains(topic, case=False)) &
        (df["period_month"] == month)
    ]

    return result