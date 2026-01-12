import chromadb

# Persistent local storage
client = chromadb.Client(
    chromadb.config.Settings(
        persist_directory="memory/db",
        anonymized_telemetry=False
    )
)

collection = client.get_or_create_collection(name="jarvis_memory")


def save_memory(text: str):
    """Store a memory entry."""
    collection.add(
        documents=[text],
        ids=[str(collection.count() + 1)]
    )
    client.persist()


def get_memory(limit: int = 5):
    """Retrieve recent relevant memory."""
    if collection.count() == 0:
        return []

    results = collection.query(
        query_texts=["coding electronics embedded systems"],
        n_results=min(limit, collection.count())
    )
    return results.get("documents", [[]])[0]
