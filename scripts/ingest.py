from langchain_community.vectorstores import Qdrant
from langchain.embeddings.openai import OpenAIEmbeddings
from langchain_core.documents import Document
from langchain.text_splitter import RecursiveCharacterTextSplitter
from pathlib import Path
from dotenv import load_dotenv
import getpass
import json
import os

load_dotenv()

SOURCE = Path("../data/financial_data.json")
COLLECTION_NAME = "company_financials"


def load_rows():
    data = json.loads(SOURCE.read_text())
    docs = []
    for entry in data["company_financials"]:
        company_id = entry["company_id"]
        company = entry["company"]
        currency = entry["currency"]

        for table_key in ["key_financials", "cash_flow_and_leverage", "cap_table"]:
            table = entry.get(table_key)
            if not table:
                continue

            for row in table["rows"]:
                content = f"{row.get('metric') or row.get('name')} = {row.get('values') or row.get('amount_usdm')} ({currency})"
                doc = Document(
                    page_content=content,
                    metadata={
                        "company": company,
                        "company_id": company_id,
                        "source": table["url"],
                        "url": f"https://www.9fin.com{table['url']}"
                    }
                )
                docs.append(doc)
    return docs

def main():
    print("🔍 Loading and embedding...")
    raw_docs = load_rows()
    splitter = RecursiveCharacterTextSplitter(chunk_size=256, chunk_overlap=10)
    docs = splitter.split_documents(raw_docs)

    qdrant = Qdrant.from_documents(
        docs,
        embedding=OpenAIEmbeddings(),
        location="http://localhost:6333",
        collection_name=COLLECTION_NAME,
    )

    print(f"Ingested {len(docs)} documents into '{COLLECTION_NAME}'")

if __name__ == "__main__":
    main()
