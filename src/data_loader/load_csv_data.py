import pandas as pd
import os


def load_csv_data():

    # get project root folder
    project_root = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "../../")
    )

    baseline_path = os.path.join(
        project_root,
        "data",
        "csv",
        "construction_topic_baselines_numeric.csv"
    )

    monthly_path = os.path.join(
        project_root,
        "data",
        "csv",
        "construction_monthly_metrics_numeric.csv"
    )

    baseline = pd.read_csv(baseline_path)
    monthly = pd.read_csv(monthly_path)

    return baseline, monthly