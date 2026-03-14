🏗️ Project Lifecycle Safety Bot
Multi-Source RAG System for Construction Safety Intelligence
An AI-powered conversational assistant designed to answer construction questions across the construction project lifecycle using unstructured documents (TXT) and structured metrics (CSV).
The system uses Retrieval-Augmented Generation (RAG) to retrieve relevant safety documentation and combines it with structured analytics from numeric datasets to generate accurate, grounded responses.

Construction projects generate large volumes of safety data across the lifecycle stages such as preconstruction, construction, maintenance, and closeout. This information exists in both unstructured documents (TXT) and structured datasets (CSV).

My system builds a Lifecycle Safety Assistant that allows users to ask natural language questions and automatically retrieves the correct information from the appropriate source. It intelligently decides whether the answer should come from documentation, numeric metrics, or both, ensuring accurate and grounded responses.


🚀 Key Features

1️⃣ Intelligent Query Routing
Automatically classifies user queries into:
TXT Queries → retrieve information from documents
CSV Queries → perform numeric analysis
Hybrid Queries → combine both sources

2️⃣ Retrieval Augmented Generation (RAG)
Uses vector embeddings and semantic search to retrieve relevant safety documentation.
Technologies used:
FAISS vector database
Sentence Transformers embeddings
LangChain retrieval pipeline

3️⃣ Structured Data Analytics
Supports querying safety metrics such as:
risk scores
training hours
inspection counts
compliance scores

4️⃣ Hybrid Reasoning
The system can answer complex queries that require:
TXT Knowledge + CSV Metrics
Example:
For Permit to Work what are the primary owners and how many permits were issued in 2025-03?

5️⃣ Conversational Answer Generation
Uses Azure OpenAI GPT-4o to synthesize responses from retrieved evidence.
Ensures:
grounded answers
contextual explanations
traceable evidence


```text
System Architecture:

                    ┌────────────────────┐
                    │   User Question    │
                    └─────────┬──────────┘
                              │
                              ▼
                    ┌────────────────────┐
                    │  Query Classifier  │
                    └─────────┬──────────┘
                              │
                              ▼
                    ┌────────────────────┐
                    │   Topic Detection  │
                    └─────────┬──────────┘
                              │
          ┌───────────────────┴───────────────────┐
          │                                       │
          ▼                                       ▼
 ┌────────────────────┐                 ┌────────────────────┐
 │   TXT Retrieval    │                 │   CSV Query Engine │
 │       (RAG)        │                 └─────────┬──────────┘
 └─────────┬──────────┘                           │
           │                                      ▼
           ▼                              ┌────────────────────┐
 ┌────────────────────┐                   │   Data Filtering   │
 │   Vector Search    │                   └─────────┬──────────┘
 └─────────┬──────────┘                             │
           │                                        │
           └───────────────┬────────────────────────┘
                           ▼
                 ┌────────────────────┐
                 │ Response Synthesizer│
                 │      (GPT-4o)       │
                 └─────────┬──────────┘
                           │
                           ▼
                 ┌────────────────────┐
                 │     Final Answer   │
                 └────────────────────┘
```


📂 Project Structure

## 📂 Project Structure

```text
project-lifecycle-safety-bot
│
├── app.py                         # Streamlit UI
├── README.md
├── requirements.txt
├── .env.example
│
├── src
│   ├── main.py                    # Main query pipeline
│   │
│   ├── router
│   │   ├── query_classifier.py
│   │   └── time_parser.py
│   │
│   ├── retrieval
│   │   └── rag_engine.py
│   │
│   ├── embeddings
│   │   └── create_embeddings.py
│   │
│   ├── csv_engine
│   │   ├── csv_query_engine.py
│   │   └── csv_handler.py
│   │
│   ├── topic_matcher
│   │   └── topic_detector.py
│   │
│   ├── synthesis
│   │   └── response_generator.py
│   │
│   └── data_loader
│       ├── load_txt_data.py
│       └── load_csv_data.py
│
├── data
│   ├── txt
│   └── csv
│
├── notebooks
│   └── demo.ipynb
│
└── evaluation
    └── test_questions.txt
```



Tech Stack used:

| Category        | Tools                 |
| --------------- | --------------------- |
| LLM             | Azure OpenAI GPT-4o   |
| RAG             | LangChain             |
| Embeddings      | Sentence Transformers |
| Vector DB       | FAISS                 |
| Data Processing | Pandas                |
| UI              | Streamlit             |
| Language        | Python                |


🔮 Future Improvements

Potential extensions:

conversational memory
multi-turn reasoning
visual analytics dashboard
automatic topic extraction
document citation highlighting
advanced analytics using DuckDB


```text
👨‍💻 Author

Harshal Andhale, 
Computer Science Engineering, 
Dr. D. Y. Patil Institute of Technology
```

