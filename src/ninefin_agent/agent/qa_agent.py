from src.ninefin_agent.agent.config import settings
from openai import *
from pathlib import Path
import json
import os

def run_agent(user_input):
    ROOT_DIR = Path(__file__).resolve().parents[3]
    DATA_PATH = ROOT_DIR / "data" / "financial_data.json"
    financial_tables = json.load(open(DATA_PATH))

    client = OpenAI(api_key=settings.openai_api_key)

    response = client.responses.create(
        model="gpt-4.1",
        input=f"Here is the financial data: {financial_tables}.\n Answer the following question: {user_input}"
    )


    return response.output_text

if __name__ == "__main__":
    # I got these questions from a 9fin analyst.
    test_questions_from_analyst = [
                                "What's the latest revenue for Tronox?",
                                "How can Chemco deleverage?",
                                "Give me a swot analysis for mineralsco?",
                                ]
    for test_question in test_questions_from_analyst:
        print(f"Question: {test_question}")
        print(f"Answer: {run_agent(test_question)}")
        print("-" * 50)