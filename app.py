import sys
import os
import streamlit as st

# Allow imports from src
sys.path.append(os.path.abspath("."))

from src.main import answer_question
from src.data_loader.load_csv_data import load_csv_data


st.set_page_config(page_title="Lifecycle Safety Bot", layout="wide")

st.title("Lifecycle Safety Bot")
st.write("Ask questions")


# Load CSV data once
@st.cache_resource
def load_data():
    baseline_df, monthly_df = load_csv_data()
    return baseline_df, monthly_df


baseline_df, monthly_df = load_data()


question = st.text_input("Ask a safety question:")


if st.button("Get Answer"):

    if question:

        with st.spinner("Analyzing question..."):

            result = answer_question(
                question,
                baseline_df,
                monthly_df
            )

        st.subheader("Answer")
        st.write(result)

    else:
        st.warning("Please enter a question.")