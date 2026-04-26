import chromadb

client = chromadb.Client()

collection = client.get_or_create_collection(name="knowledge_base")

def seed_docs():
    collection.add(
        documents=[
            "Delivery may be delayed due to weather",
            "Refund takes 5-7 working days",
            "Payment failure happens due to bank issues"
        ],
        ids=["1", "2", "3"]
    )

def search_docs(query):
    result = collection.query(
        query_texts=[query],
        n_results=2
    )
    return result["documents"]