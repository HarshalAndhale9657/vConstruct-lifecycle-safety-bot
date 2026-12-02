# vConstruct Lifecycle Safety Bot

A question-answering assistant for construction safety: it answers natural-language questions from a set of project safety documents (text) and a set of safety metrics (CSV), using retrieval and Azure OpenAI GPT-4o.

Built for the vConstruct hackathon (March 2026) as a prototype of "ask the lifecycle safety documentation instead of searching it".

## What it does

- Classifies each question as `TXT` (documents), `CSV` (numbers) or `HYBRID` (both) using simple keyword rules.
- Retrieves the 4 most similar document chunks from a FAISS index (`all-MiniLM-L6-v2` embeddings) over 94 safety documents covering Construction, Maintenance and Closeout stages.
- Looks up metrics in two CSVs: topic baselines (27 rows) and monthly metrics (252 rows, e.g. permits issued, compliance score, risk index, TRIR), optionally filtered by a `YYYY-MM` month in the question.
- Passes the retrieved text and/or table rows to GPT-4o (temperature 0) to write the answer, and labels which source was used.
- Streamlit UI (`app.py`) and a command-line entry point (`python -m src.main`).

## How it works

```mermaid
flowchart LR
  Q[Question] --> C[Keyword classifier]
  Q --> T[Topic match]
  C -->|TXT / HYBRID| R[FAISS retrieval]
  C -->|CSV / HYBRID| D[Pandas lookup]
  T --> D
  R --> G[GPT-4o on Azure OpenAI]
  D --> G
  G --> A[Answer + source label]
```

The classifier looks for phrases such as "how many", "score", "explain" and defaults to `HYBRID`. The topic is the first CSV topic name that appears verbatim in the question.

## Quickstart

Requires Python 3.12 and an Azure OpenAI GPT-4o deployment.

```bash
pip install -r requirements.txt
pip install langchain-community     # imported by src/retrieval/rag_engine.py but missing from requirements.txt
# create .env with the variables below
streamlit run app.py
```

| Variable | Meaning |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI resource endpoint |
| `AZURE_OPENAI_KEY` | API key |
| `AZURE_OPENAI_DEPLOYMENT` | GPT-4o deployment name |
| `AZURE_OPENAI_API_VERSION` | API version string |

The FAISS index is committed in `data/processed/vectorstore/`. To rebuild it, run `load_txt_documents()` and `create_vector_store()` as in `notebooks/demo.ipynb` (the loader assumes it is run from `notebooks/`).

Example question: *"For Permit to Work what are the primary owners and how many permits were issued in 2025-03?"*

## Tech stack

Python, LangChain, FAISS, sentence-transformers, Pandas, Streamlit, Azure OpenAI (GPT-4o).

## Results

No quantitative evaluation was run. `notebooks/demo.ipynb` contains a few sample questions and answers.

## Limitations

- Routing and topic detection are keyword/substring rules, not learned or LLM-based; paraphrased questions fall back to `HYBRID` or no topic.
- Answers are only as good as the retrieved context. In one notebook run the bot reported the *inherent risk score* for Confined Space as 10.0, which is the `severity_potential_score`; the CSV value is 9.4.
- No citations to source files, no conversation memory, no automated tests, and no `.env.example`.
- `requirements.txt` is incomplete (see above) and some embedding/vectorstore imports use deprecated LangChain paths; rebuilding the index may need dependency fixes.
- The vector store is loaded from disk on every query. `src/router/source_router.py` and `src/retrieval/vector_store.py` are empty placeholders, and `notebooks/data/` holds a second copy of the index.
- The documents and CSVs look synthetic (project ID `PJT-CON-001`); their provenance is not stated in the repo.

## Team

Harshal Andhale (application code, README) and Ishan Patle (repository initialisation; one commit).

## License

No licence is specified (all rights reserved by default).
