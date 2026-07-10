import chromadb
from sentence_transformers import SentenceTransformer

CHROMA_PATH = "chroma_db"
COLLECTION_NAME = "policy_documents"


def retrieve_policy_context(query: str, top_k: int = 3) -> list[str]:
    embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

    client = chromadb.PersistentClient(path=CHROMA_PATH)

    collection = client.get_or_create_collection(
        name=COLLECTION_NAME
    )

    query_embedding = embedding_model.encode(query).tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k,
    )

    documents = results.get("documents", [[]])[0]

    return documents


if __name__ == "__main__":
    query = "Can I return electronics?"
    results = retrieve_policy_context(query)

    for index, result in enumerate(results, start=1):
        print(f"\nResult {index}:")
        print(result)