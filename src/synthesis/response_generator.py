import os
from dotenv import load_dotenv
from langchain_openai import AzureChatOpenAI

# Load environment variables
load_dotenv()


def generate_answer(question, context):

    llm = AzureChatOpenAI(
        azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
        api_key=os.getenv("AZURE_OPENAI_KEY"),
        azure_deployment=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
        openai_api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
        temperature=0
    )

    prompt = f"""
You are a construction safety assistant.

Use the provided context to answer the question.

Context:
{context}

Question:
{question}

Provide a clear and grounded answer.
"""

    response = llm.invoke(prompt)

    return response.content
